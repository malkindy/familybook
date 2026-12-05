#!/usr/bin/env python3
"""Verify inherited page font resources and malformed parent protection."""
import pikepdf
from pikepdf import Dictionary, Name
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.pdf_font_inventory import inspect_font_resources


def main():
    inspector = PdfArtifactInspector()
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page()
        parent = page.obj['/Parent']
        parent.Resources = Dictionary(Font=Dictionary(F1=Dictionary(
            Subtype=Name('/TrueType'), BaseFont=Name('/Inherited'),
            FontDescriptor=Dictionary(FontFile2=pdf.make_stream(b'test')))))
        del page.obj['/Resources']
        fonts, issues = inspect_font_resources(inspector._inherited_page_value(page.obj, '/Resources'))
        assert len(fonts) == 1 and fonts[0].embedded and not issues
        print('[PASS] Inherited page font resources')
        page.obj.Resources = Dictionary()
        fonts, issues = inspect_font_resources(inspector._inherited_page_value(page.obj, '/Resources'))
        assert not fonts and not issues
        print('[PASS] Local resources override inherited resources')
        cycle = pdf.make_indirect(Dictionary())
        cycle.Parent = cycle
        try:
            inspector._inherited_page_value(cycle, '/Resources')
        except ValueError:
            print('[PASS] Cyclic parent reference rejected')
        else:
            raise AssertionError('Cyclic parent reference accepted')
    print('[PASS] PD-06E4-A inherited resource verification')


if __name__ == '__main__':
    main()
