#!/usr/bin/env python3
"""Saved PDF to transparency policy acceptance; publication is read-only."""
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import hashlib
import sys
import pikepdf
from pikepdf import Dictionary, Name
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker


def main():
    inspector = PdfArtifactInspector()
    checker = ProductionComplianceChecker()
    profile = SimpleNamespace(properties=(SimpleNamespace(
        code='TRANSPARENCY_POLICY', value='PROHIBIT'),))

    def check(label, inspection, digest, expected):
        result = checker.check(profile, inspection, artifact_sha256=digest)
        finding = next(f for f in result.findings
                       if f.requirement_code == 'TRANSPARENCY_POLICY')
        assert finding.status == expected, (label, finding.status, finding.message)
        assert finding.blocks_approval == (expected != 'PASS'), label
        print(f'[PASS] {label}: {expected}')

    with TemporaryDirectory() as directory:
        path = Path(directory) / 'transparency.pdf'
        for label, transparent, incomplete, expected in (
            ('Opaque resources', False, False, 'PASS'),
            ('Nested form opacity', True, False, 'FAIL'),
            ('Incomplete coverage', False, True, 'NOT_EVALUATED'),
            ('Failure precedence', True, True, 'FAIL'),
        ):
            with pikepdf.Pdf.new() as pdf:
                page = pdf.add_blank_page()
                resources = Dictionary()
                if transparent:
                    form = pdf.make_stream(b'/GS gs 0 0 10 10 re f')
                    form.Type = Name('/XObject')
                    form.Subtype = Name('/Form')
                    form.BBox = pikepdf.Array([0, 0, 10, 10])
                    form.Resources = Dictionary(ExtGState=Dictionary(GS=Dictionary(ca=0.5)))
                    resources.XObject = Dictionary(Fm=form)
                    page.obj.Contents = pdf.make_stream(b'/Fm Do')
                if incomplete:
                    resources.Font = Dictionary(F1=Dictionary(Type=Name('/Font'), Subtype=Name('/Type3')))
                page.obj.Resources = resources
                pdf.save(path)
            inspection = inspector.inspect(path)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            assert (inspection.live_transparency_count > 0) == transparent, label
            assert bool(inspection.transparency_inspection_issues) == incomplete, label
            check(label, inspection, digest, expected)
        check('Missing inspection count', replace(inspection, live_transparency_count=None),
              digest, 'NOT_EVALUATED')

    root = Path(__file__).resolve().parents[1]
    publication = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'projects/output/demo/publication-1.pdf'
    digest = hashlib.sha256(publication.read_bytes()).hexdigest()
    inspection = inspector.inspect(publication)
    assert hashlib.sha256(publication.read_bytes()).hexdigest() == digest
    print('Publication transparency count:', inspection.live_transparency_count)
    print('Publication coverage issues:', inspection.transparency_inspection_issues)
    expected = ('FAIL' if inspection.live_transparency_count > 0 else
                'NOT_EVALUATED' if inspection.transparency_inspection_issues else 'PASS')
    check('Actual publication policy consistency', inspection, digest, expected)
    print('[PASS] PD-06E5-B2 PDF-to-transparency-policy acceptance')


if __name__ == '__main__':
    main()
