#!/usr/bin/env python3
from verify_pd_06c1_white_paint import e, run, check

rect = e('re', (0, 0, 10, 10))
line = (e('m', (0, 0)), e('l', (10, 0)))
check('Empty path', not run(e('f')).candidates)
check('Discarded path', not run(rect, e('n'), e('f')).candidates)
check('Filled rectangle', run(rect, e('f')).candidates[0].paintable_geometry is True)
check('Zero area fill', run(e('re', (0, 0, 0, 10)), e('f')).candidates[0].paintable_geometry is False)
check('Stroked line', run(*line, e('S')).candidates[0].paintable_geometry is True)
check('Filled line', run(*line, e('f')).candidates[0].paintable_geometry is False)
check('Complex path uncertain', run(rect, rect, e('f')).candidates[0].paintable_geometry is None)
check('Clipping uncertain', run(rect, e('W'), e('n'), rect, e('f')).candidates[0].paintable_geometry is None)
check('Singular CTM uncertain', run(e('cm', (0, 0, 0, 0, 0, 0)), rect, e('f')).candidates[0].paintable_geometry is None)
check('Form clipping uncertain', run(e(kind='enter_form', xobject={}), rect, e('f'), e(kind='leave_form')).candidates[0].paintable_geometry is None)
check('No artifact coverage claim', not run(rect, e('f')).artifact_coverage_complete)
print('PD-06E3B1 vector geometry verification: PASS')
