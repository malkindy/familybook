"""Verify conservative detection of unsupported image contexts."""
import pikepdf
from familybook.production.pdf_content_traversal import traverse_page
from familybook.production.pdf_image_coverage import assess_image_contexts


def main():
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page(page_size=(300, 300))
        resources = page.obj['/Resources']

        def assess():
            return assess_image_contexts(page, traverse_page(page))

        assert not assess()
        print('[PASS] Ordinary blank page')
        resources['/Pattern'] = pikepdf.Dictionary(P1=pikepdf.Dictionary(PatternType=1))
        assert any('pattern resources' in issue for issue in assess())
        del resources['/Pattern']
        print('[PASS] Pattern context detected')
        resources['/Font'] = pikepdf.Dictionary(F1=pikepdf.Dictionary(Subtype=pikepdf.Name('/Type3')))
        assert any('Type 3 glyphs' in issue for issue in assess())
        del resources['/Font']
        print('[PASS] Type 3 context detected')
        resources['/ExtGState'] = pikepdf.Dictionary(G1=pikepdf.Dictionary(SMask=pikepdf.Dictionary()))
        assert any('soft mask group' in issue for issue in assess())
        resources['/ExtGState']['/G1']['/SMask'] = pikepdf.Name('/None')
        assert not assess()
        print('[PASS] Soft mask detected; None accepted')
        page.obj['/Annots'] = pikepdf.Array([pikepdf.Dictionary(Subtype=pikepdf.Name('/Widget'))])
        assert any('annotation contexts' in issue for issue in assess())
        del page.obj['/Annots']
        print('[PASS] Annotation context detected')
        form = pdf.make_stream(b'q Q')
        form['/Subtype'] = pikepdf.Name('/Form')
        form['/BBox'] = pikepdf.Array([0, 0, 10, 10])
        form['/Resources'] = pikepdf.Dictionary(Font=pikepdf.Dictionary(F1=pikepdf.Dictionary(Subtype=pikepdf.Name('/Type3'))))
        resources['/XObject'] = pikepdf.Dictionary(Fm=form)
        page.obj['/Contents'] = pdf.make_stream(b'/Fm Do')
        assert any('Type 3 glyphs' in issue for issue in assess())
        print('[PASS] Invoked Form resource context detected')
    print('PD-06E2D2 image context verification: PASS')


if __name__ == '__main__':
    main()
