"""Verify bounded page image coverage decisions."""
import pikepdf
from familybook.production.pdf_image_resolution import inspect_page_images


def main():
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page(page_size=(300, 300))
        def inspect():
            return inspect_page_images(page, 1)
        assert inspect().page_coverage_complete
        assert not inspect().placements
        print('[PASS] Blank page coverage')
        page.obj['/Contents'] = pdf.make_stream(
            b'q 72 0 0 72 0 0 cm\nBI\n/W 2 /H 2 /BPC 8 /CS /G\n'
            b'ID\n\x00\x40\x80\xff\nEI\nQ\n'
        )
        result = inspect()
        assert result.page_coverage_complete
        assert len(result.placements) == 1
        assert result.placements[0].dpi_x == 2
        print('[PASS] Ordinary inline image coverage')
        page.obj['/Resources']['/Pattern'] = pikepdf.Dictionary(
            P1=pikepdf.Dictionary(PatternType=1))
        result = inspect()
        assert not result.page_coverage_complete
        assert len(result.placements) == 1
        print('[PASS] Unsupported context retains measured evidence')
        del page.obj['/Resources']['/Pattern']
        page.obj['/Contents'] = pdf.make_stream(b'/Missing Do')
        assert not inspect().page_coverage_complete
        print('[PASS] Unresolved XObject blocks coverage')
        page.obj['/Contents'] = pdf.make_stream(b'Q')
        assert not inspect().page_coverage_complete
        print('[PASS] Invalid graphics stack blocks coverage')
        page.obj['/Contents'] = pdf.make_stream(b'')
        page.obj['/UserUnit'] = 0
        assert not inspect().page_coverage_complete
        print('[PASS] Invalid UserUnit blocks blank page coverage')
    print('PD-06E2D3 page image coverage verification: PASS')


if __name__ == '__main__':
    main()
