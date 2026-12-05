#!/usr/bin/env python3
"""Synthetic placement and traversal-event verification."""
from pathlib import Path
from types import SimpleNamespace as N
from math import isclose
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))
from familybook.production.pdf_image_resolution import measure_image, inspect_image_placements


def check(label, condition):
    assert condition, label
    print('[PASS]', label)


def measure(ctm, unit=1):
    return measure_image(1, ('page',), 1200, 600, ctm, unit)


p = measure((288,0,0,144,0,0))
check('Physical dimensions and DPI', p.dpi_x == p.dpi_y == 300)
p = measure((0,288,-144,0,50,60))
check('Rotation and translation', p.dpi_x == p.dpi_y == 300)
check('UserUnit', measure((288,0,0,144,0,0), 2).dpi_x == 150)
check('Sheared axis length', isclose(measure((288,0,144,144,0,0)).dpi_y, 300/2**.5))
try:
    measure((0,0,0,144,0,0))
except ValueError:
    check('Degenerate matrix rejected', True)
else:
    raise AssertionError('Degenerate matrix accepted')


def event(kind, op=None, args=(), obj=None):
    return N(kind=kind, path=('page','/Im'), resources={},
             instruction=N(operator=op, operands=args), xobject=obj)


image = event('image', obj={'/Width':1200,'/Height':600})
result = inspect_image_placements(N(issues=(), events=(
    event('instruction','cm',(288,0,0,144,0,0)), image,
    event('enter_form',obj={'/Matrix':(2,0,0,2,0,0)}), image,
    event('leave_form'), image)), 7)
check('Nested and repeated placements', [p.dpi_x for p in result.placements] == [300,150,300])
check('Page identification', all(p.page_number == 7 for p in result.placements))
check('No artifact coverage claim', not result.artifact_coverage_complete)
result = inspect_image_placements(N(issues=('missing resource',), events=()), 1)
check('Traversal issues retained', 'missing resource' in result.issues)
print('PD-06D1 image resolution verification: PASS')
