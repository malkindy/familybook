"""Verify resource-context diagnostics reach artifact white-overprint evidence."""
import tempfile
from pathlib import Path

import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from verify_pd_06e2d2_image_contexts import main as verify_shared_contexts


def main():
    verify_shared_contexts()
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'contexts.pdf'
        with pikepdf.Pdf.new() as pdf:
            page = pdf.add_blank_page()
            page.obj['/Resources']['/Pattern'] = pikepdf.Dictionary(
                P1=pikepdf.Dictionary(PatternType=1))
            page.obj['/Contents'] = pdf.make_stream(b'0 0 0 0 k 10 10 20 20 re f')
            pdf.save(path)
        result = PdfArtifactInspector().inspect(path)
        evidence = result.white_overprint_evidence
        assert any('Page 1:' in issue and 'pattern resources' in issue
                   for issue in evidence.unsupported_features)
        print('[PASS] Resource context reaches white overprint evidence')
        assert len(evidence.observations) == 1
        assert evidence.observations[0].white_ink is True
        print('[PASS] Existing paint candidate retained')
        assert not evidence.artifact_coverage_complete
        print('[PASS] Artifact coverage remains conservative')
    print('PD-06E3B3B painting context verification: PASS')


if __name__ == '__main__':
    main()
