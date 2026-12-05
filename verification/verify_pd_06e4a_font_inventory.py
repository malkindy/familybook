#!/usr/bin/env python3
"""PD-06E4-A: synthetic font inventory regression verification."""
import pikepdf
from pikepdf import Dictionary, Name, Array
from familybook.production.pdf_font_inventory import inspect_font_resources


def main():
    with pikepdf.Pdf.new() as pdf:
        descriptor = Dictionary(FontFile2=pdf.make_stream(b'test font program'))
        simple = Dictionary(Subtype=Name('/TrueType'), BaseFont=Name('/Embedded'), FontDescriptor=descriptor)
        missing = Dictionary(Subtype=Name('/Type1'), BaseFont=Name('/Missing'))
        composite = Dictionary(Subtype=Name('/Type0'), BaseFont=Name('/Composite'), DescendantFonts=Array([Dictionary(Subtype=Name('/CIDFontType2'), FontDescriptor=descriptor)]))
        def check(label, condition):
            if not condition:
                raise AssertionError(label)
            print('[PASS]', label)
        fonts, issues = inspect_font_resources(Dictionary(Font=Dictionary(F1=simple, F2=missing)))
        check('Embedded and unembedded fonts distinguished', len(fonts)==2 and {f.embedded for f in fonts}=={True, False} and not issues)
        fonts, issues = inspect_font_resources(Dictionary(Font=Dictionary(F1=composite)))
        check('Composite descendant font program detected', len(fonts)==1 and fonts[0].embedded and fonts[0].font_file_type=='FontFile2' and not issues)
        inner = pdf.make_stream(b'')
        inner.Subtype = Name('/Form')
        inner.Resources = Dictionary(Font=Dictionary(F1=missing))
        outer = pdf.make_stream(b'')
        outer.Subtype = Name('/Form')
        outer.Resources = Dictionary(XObject=Dictionary(Inner=inner))
        fonts, issues = inspect_font_resources(Dictionary(XObject=Dictionary(Outer=outer)))
        check('Nested form font detected', len(fonts)==1 and not fonts[0].embedded and not issues)
        fonts, issues = inspect_font_resources(Dictionary(Font=Dictionary(F1=Dictionary(Subtype=Name('/Type0')))))
        check('Malformed composite reported', bool(issues))
        fonts, issues = inspect_font_resources(Dictionary(Font=Dictionary(F1=Dictionary(Subtype=Name('/Type3')))))
        check('Unsupported Type3 coverage reported', bool(issues))
        inner.Resources = Dictionary(XObject=Dictionary(Self=inner))
        fonts, issues = inspect_font_resources(Dictionary(XObject=Dictionary(Inner=inner)))
        check('Cyclic form resources reported', any('Cyclic' in issue for issue in issues))
    print('[PASS] PD-06E4-A font inventory regression')


if __name__ == '__main__':
    main()
