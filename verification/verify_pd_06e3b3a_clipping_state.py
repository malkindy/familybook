#!/usr/bin/env python3
from verify_pd_06c1_white_paint import e, run, check

rect = e('re', (0, 0, 10, 10))
def geometry(*events):
    return [c.paintable_geometry for c in run(*events).candidates]

for op in ('W', 'W*'):
    check(op + ' applies after path painting', geometry(rect, e(op), e('f'), rect, e('f')) == [True, None])
    check(op + ' applies on n', geometry(rect, e(op), e('n'), rect, e('f')) == [None])
check('Graphics restore removes local clipping', geometry(e('q'), rect, e('W'), e('n'), rect, e('f'), e('Q'), rect, e('f')) == [None, True])
check('Graphics restore retains inherited clipping', geometry(rect, e('W'), e('n'), e('q'), e('Q'), rect, e('f')) == [None])
check('Form clipping does not escape', geometry(e(kind='enter_form', xobject={}), rect, e('W'), e('n'), rect, e('f'), e(kind='leave_form'), rect, e('f')) == [None, True])
for mode in (4, 5, 6, 7):
    check(f'Text clipping mode {mode}', geometry(e('BT'), e('Tr', (mode,)), e('Tj', ('x',)), e('ET'), rect, e('f'))[-1] is None)
check('Empty clipping text does not alter clip', geometry(e('BT'), e('Tr', (7,)), e('Tj', ('',)), e('ET'), rect, e('f')) == [True])
check('Text clipping restored by Q', geometry(e('q'), e('BT'), e('Tr', (7,)), e('Tj', ('x',)), e('ET'), e('Q'), rect, e('f')) == [True])
check('Unterminated clipping diagnostic', any('Unterminated clipping' in x for x in run(rect, e('W')).issues))
check('No artifact coverage claim', not run(rect, e('f')).artifact_coverage_complete)
print('PD-06E3B3A clipping state verification: PASS')
