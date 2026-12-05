"""Verify the independent overprint inventory, not compliance decisions."""
import pikepdf

from familybook.production.pdf_overprint_absence import inspect_overprint_absence


def main():
    cases = (
        ('No settings', {}, 'ABSENT'),
        ('Stroke disabled', {'OP': False}, 'ABSENT'),
        ('Fill disabled', {'op': False}, 'ABSENT'),
        ('Mode alone', {'OPM': 1}, 'ABSENT'),
        ('Stroke enabled', {'OP': True}, 'PRESENT'),
        ('Fill enabled', {'op': True}, 'PRESENT'),
        ('Invalid setting', {'OP': 1}, 'UNKNOWN'),
    )
    for label, settings, expected in cases:
        with pikepdf.Pdf.new() as pdf:
            page = pdf.add_blank_page()
            page.obj.Resources = pikepdf.Dictionary(
                ExtGState=pikepdf.Dictionary(GS=pikepdf.Dictionary(**settings)))
            assert inspect_overprint_absence(pdf).outcome == expected, label
        print(f'[PASS] {label}')
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page()
        form = pdf.make_stream(b'')
        form.Subtype = pikepdf.Name('/Form')
        form.Resources = pikepdf.Dictionary(ExtGState=pikepdf.Dictionary(
            GS=pikepdf.Dictionary(op=True)))
        page.obj.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(F=form))
        assert inspect_overprint_absence(pdf).outcome == 'PRESENT'
        print('[PASS] Nested Form resources')
    with pikepdf.Pdf.new() as pdf:
        pdf.add_blank_page()
        obj = pdf.make_indirect(pikepdf.Dictionary())
        obj.Loop = pikepdf.Array([obj])
        pdf.Root.Test = obj
        assert inspect_overprint_absence(pdf).outcome == 'ABSENT'
        obj.Loop.append(pikepdf.Dictionary(OP=True))
        assert inspect_overprint_absence(pdf).outcome == 'PRESENT'
        print('[PASS] Circular references and nested arrays')

    class BrokenPdf:
        @property
        def objects(self):
            raise RuntimeError('fixture failure')

    result = inspect_overprint_absence(BrokenPdf())
    assert result.outcome == 'UNKNOWN' and result.issues
    print('[PASS] Inspection failure')
    print('PD-06E3C1 overprint absence verification: PASS')


if __name__ == '__main__':
    main()
