"""Verify artifact-bound inventory evidence without changing compliance."""
import hashlib
import tempfile
from pathlib import Path

import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.white_overprint_safety import evaluate_white_overprint_safety
from verify_pd_06c2_white_overprint_integration import main as verify_candidates


def main():
    verify_candidates()
    with tempfile.TemporaryDirectory() as directory:
        for expected, settings in (
            ('ABSENT', {}),
            ('PRESENT', {'OP': True}),
            ('UNKNOWN', {'OP': 1}),
        ):
            path = Path(directory) / f'{expected}.pdf'
            with pikepdf.Pdf.new() as pdf:
                page = pdf.add_blank_page()
                # Unused resource: inventory is independent of painting.
                page.obj.Resources = pikepdf.Dictionary(
                    ExtGState=pikepdf.Dictionary(GS=pikepdf.Dictionary(**settings)))
                pdf.save(path)
            evidence = PdfArtifactInspector().inspect(path).white_overprint_evidence
            assert evidence.artifact_sha256 == hashlib.sha256(path.read_bytes()).hexdigest()
            assert evidence.overprint_absence_outcome == expected
            assert bool(evidence.overprint_absence_issues) == (expected == 'UNKNOWN')
            assert not evidence.artifact_coverage_complete
            assert evaluate_white_overprint_safety(
                evidence.observations, artifact_bound=True,
                artifact_coverage_complete=evidence.artifact_coverage_complete,
            )[0] == 'NOT_EVALUATED'
            print(f'[PASS] {expected}: bound inventory; decision unchanged')
    print('PD-06E3C2 overprint absence evidence verification: PASS')


if __name__ == '__main__':
    main()
