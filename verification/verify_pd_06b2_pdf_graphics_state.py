#!/usr/bin/env python3
"""Verify state tracking using synthetic traversal events."""
from pathlib import Path
from types import SimpleNamespace as NS
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))
from familybook.production.pdf_graphics_state import track_graphics_state


def event(op='', args=(), kind='instruction', resources=None, xobject=None):
    return NS(kind=kind, path=('page',), instruction=NS(operator=op, operands=args),
              resources=resources, xobject=xobject)


def run(*events):
    return track_graphics_state(NS(events=events, issues=()))


def check(label, condition):
    assert condition, label
    print('[PASS]', label)


image = event(kind='image')
r = run(event('cm', (2,0,0,3,10,20)), event('cm', (1,0,0,1,4,5)), image)
check('Matrix composition', not r.issues and r.events[-1].state.ctm == (2,0,0,3,18,35))
r = run(event('q'), event('g', (1,)), image, event('Q'), image)
check('Save and restore', not r.issues and r.events[2].state.fill == ('DeviceGray',1) and r.events[-1].state.fill == ('DeviceGray',0))
r = run(event('cm', (2,0,0,2,0,0)), event(kind='enter_form', xobject={'/Matrix': (3,0,0,4,5,6)}), image, event(kind='leave_form'), image)
check('Form matrix and restoration', not r.issues and r.events[2].state.ctm == (6,0,0,8,10,12) and r.events[-1].state.ctm == (2,0,0,2,0,0))
r = run(event('gs', ('/A',), resources={'/ExtGState': {'/A': {'/OP': True, '/OPM': 1}}}), image)
check('Overprint inheritance', not r.issues and r.events[-1].state.fill_overprint and r.events[-1].state.stroke_overprint and r.events[-1].state.overprint_mode == 1)
r = run(event('gs', ('/A',), resources={'/ExtGState': {'/A': {'/OP': True, '/op': False}}}), image)
check('Separate overprint flags', not r.issues and not r.events[-1].state.fill_overprint and r.events[-1].state.stroke_overprint)
check('Unknown colour', bool(run(event('cs', ('/Unknown',)), image).issues))
check('Stack underflow', bool(run(event('Q')).issues))
check('Missing resource', bool(run(event('gs', ('/Missing',), resources={})).issues))
check('Invalid matrix', bool(run(event('cm', (1,2))).issues))
check('Unsupported painting', bool(run(event('sh')).issues))
print('PD-06B2 graphics state verification: PASS')
