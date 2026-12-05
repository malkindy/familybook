#!/usr/bin/env python3
from verify_pd_06c1_white_paint import e, run, check
from familybook.production.pdf_text_geometry import text_has_codes

for op, args in [('Tj', ('',)), ("'", (b'',)), ('"', (0, 0, '')),
                 ('TJ', ([],)), ('TJ', ([b'', 20, -10, ''],))]:
    check(f'Empty show {op} {args!r}', text_has_codes(op, args) is False
          and not run(e(op, args)).candidates)
for mode in range(8):
    result = run(e('Tr', (mode,)), e('TJ', ([b'', 20, b'x'],)))
    expected = (['fill'] if mode in (0, 2, 4, 6) else []) + (['stroke'] if mode in (1, 2, 5, 6) else [])
    check(f'Rendering mode {mode}', [c.channel for c in result.candidates] == expected
          and all(c.paintable_geometry is None for c in result.candidates))
for op, args in [('Tj', (1,)), ('TJ', ([b'x', None],)), ('"', ('bad', 0, ''))]:
    result = run(e(op, args))
    check(f'Malformed show {op}', text_has_codes(op, args) is None and bool(result.issues)
          and bool(result.candidates))
check('Space is not proven empty glyph', text_has_codes('Tj', (' ',)) is True
      and run(e('Tj', (' ',))).candidates[0].paintable_geometry is None)
check('No artifact coverage claim', not run(e('Tj', ('',))).artifact_coverage_complete)
try:
    import pikepdf
except ImportError:
    print('[SKIP] Native pikepdf operands unavailable')
else:
    check('Native PDF empty string', text_has_codes('Tj', (pikepdf.String(b''),)) is False)
    check('Native PDF positioning array', text_has_codes('TJ', (pikepdf.Array([pikepdf.String(b''), 20]),)) is False)
    check('Native PDF character codes', text_has_codes('TJ', (pikepdf.Array([pikepdf.String(b'\x00'), 20]),)) is True)
print('PD-06E3B2 text geometry verification: PASS')
