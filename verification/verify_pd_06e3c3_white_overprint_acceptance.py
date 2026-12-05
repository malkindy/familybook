"""Verify absence-based decisions through the actual compliance checker."""
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import hashlib

import pikepdf
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector


def main():
    checker = ProductionComplianceChecker()
    profile = SimpleNamespace(properties=())

    def check(inspection, digest, expected, label):
        result = checker.check(profile, inspection, artifact_sha256=digest)
        finding = next(f for f in result.findings
                       if f.requirement_code == 'WHITE_OVERPRINT_SAFETY')
        assert finding.status == expected, (label, finding.status, finding.message)
        assert finding.blocks_approval == (expected != 'PASS'), label
        print(f'[PASS] {label}: {expected}')

    with TemporaryDirectory() as directory:
        path = Path(directory) / 'test.pdf'
        for label, settings, content, expected in (
            ('Blank', {}, b'', 'PASS'),
            ('White paint without overprint', {}, b'0 0 0 0 k 10 10 20 20 re f', 'PASS'),
            ('Unused enabled setting', {'OP': True}, b'', 'NOT_EVALUATED'),
            ('Invalid setting', {'OP': 1}, b'', 'NOT_EVALUATED'),
        ):
            with pikepdf.Pdf.new() as pdf:
                page = pdf.add_blank_page()
                page.obj.Resources = pikepdf.Dictionary(
                    ExtGState=pikepdf.Dictionary(GS=pikepdf.Dictionary(**settings)))
                page.obj.Contents = pdf.make_stream(content)
                pdf.save(path)
            inspection = PdfArtifactInspector().inspect(path)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            check(inspection, digest, expected, label)
            check(inspection, None, 'NOT_EVALUATED', 'Missing digest')
            check(inspection, '0' * 64, 'NOT_EVALUATED', 'Wrong digest')
            if label == 'White paint without overprint':
                evidence = inspection.white_overprint_evidence
                def altered(**changes):
                    return replace(inspection, white_overprint_evidence=replace(evidence, **changes))
                check(altered(overprint_absence_issues=('Incomplete',)), digest,
                      'NOT_EVALUATED', 'Inventory issues')
                check(altered(overprint_absence_outcome=None), digest,
                      'NOT_EVALUATED', 'Missing absence evidence')
                item = replace(evidence.observations[0], overprint=True)
                check(altered(observations=(item,)), digest,
                      'NOT_EVALUATED', 'Contradictory evidence')
                unsafe = replace(item, paints=True, white_ink=True,
                                 color_interpretation_supported=True, exception_verified=False)
                check(altered(observations=(unsafe,)), digest, 'FAIL', 'Proven failure precedence')
    print('PD-06E3C3 white overprint acceptance: PASS')


if __name__ == '__main__':
    main()
