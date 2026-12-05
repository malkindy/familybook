#!/usr/bin/env python3
"""Resource inventory regression using actual pikepdf objects."""
import pikepdf
from pikepdf import Dictionary, Name
from familybook.production.pdf_transparency import inspect_transparency


def main():
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page().obj
        res = Dictionary()
        assert inspect_transparency(page, res) == (0, ())
        res.ExtGState = Dictionary(GS=Dictionary(ca=0.5))
        assert inspect_transparency(page, res) == (1, ())
        page.Group = Dictionary(S=Name('/Transparency'))
        assert inspect_transparency(page, res) == (2, ())
        del page['/Group']
        form = pdf.make_stream(b'')
        form.Subtype = Name('/Form')
        form.Resources = Dictionary(ExtGState=Dictionary(GS=Dictionary(CA=0.5)))
        res.XObject = Dictionary(F=form)
        assert inspect_transparency(page, res) == (2, ())
        res.Pattern = Dictionary(P=Dictionary())
        count, issues = inspect_transparency(page, res)
        assert count == 2 and issues
        del res['/Pattern']
        form.Resources = pdf.make_indirect(res)
        count, issues = inspect_transparency(page, form.Resources)
        assert count > 0 and any('Cyclic' in i for i in issues)
    print('[PASS] PD-06E5-B1 transparency resource inventory')


if __name__ == '__main__':
    main()
