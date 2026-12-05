"""Verify aggregation of page image coverage in saved PDF artifacts."""
import hashlib
import tempfile
from pathlib import Path

import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector


def main():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'coverage.pdf'
        with pikepdf.Pdf.new() as pdf:
            first = pdf.add_blank_page()
            second = pdf.add_blank_page()

            def inspect():
                pdf.save(path)
                result = PdfArtifactInspector().inspect(path)
                assert result.image_artifact_sha256 == hashlib.sha256(path.read_bytes()).hexdigest()
                return result

            result = inspect()
            assert result.image_coverage_complete and not result.images
            assert not result.image_inspection_issues
            print('[PASS] Complete coverage of two blank pages')

            first.obj['/Contents'] = pdf.make_stream(
                b'q 72 0 0 72 0 0 cm\nBI\n/W 2 /H 2 /BPC 8 /CS /G\n'
                b'ID\n\x00\x40\x80\xff\nEI\nQ\n'
            )
            result = inspect()
            assert result.image_coverage_complete and len(result.images) == 1
            assert result.images[0].effective_dpi_x == 2
            assert not result.image_inspection_issues
            print('[PASS] Inline image evidence and complete artifact coverage')

            second.obj['/Contents'] = pdf.make_stream(b'Q')
            result = inspect()
            assert not result.image_coverage_complete
            assert len(result.images) == 1
            assert any('Page 2:' in issue for issue in result.image_inspection_issues)
            print('[PASS] Incomplete second page retains first page evidence')
            assert not result.white_overprint_evidence.artifact_coverage_complete
            print('[PASS] White overprint coverage remains conservative')
    print('PD-06E2D4 artifact image coverage verification: PASS')


if __name__ == '__main__':
    main()
