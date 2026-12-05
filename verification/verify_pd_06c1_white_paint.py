#!/usr/bin/env python3
from pathlib import Path
from types import SimpleNamespace as NS
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))
from familybook.production.pdf_white_overprint_inspection import inspect_white_paint


def e(op='', args=(), kind='instruction', xobject=None):
    return NS(kind=kind, path=('page',), instruction=NS(operator=op, operands=args),
              resources={'/ExtGState': {'/A': {'/OP': True, '/op': False}}}, xobject=xobject)


def run(*events):
    return inspect_white_paint(NS(events=events, issues=()))


def check(label, condition):
    assert condition, label
    print('[PASS]', label)


white = e('g', (1,))
rect = e('re', (0, 0, 10, 10))
check('Colour alone is not painting', not run(white).candidates)
check('Empty path', not run(white, e('f')).candidates)
r = run(white, e('G', (1,)), e('gs', ('/A',)), rect, e('B'))
check('Separate fill and stroke', len(r.candidates) == 2 and all(c.white_ink for c in r.candidates) and not r.candidates[0].overprint and r.candidates[1].overprint)
check('Invisible text', not run(white, e('Tr', (3,)), e('Tj', ('x',))).candidates)
r = run(white, e('Tr', (1,)), e(kind='enter_form', xobject={}), e('Tr', (0,)), e('Tj', ('x',)), e(kind='leave_form'), e('Tj', ('x',)))
check('Form text mode restoration', [c.channel for c in r.candidates] == ['fill', 'stroke'])
r = run(e('Tr', (1,)), e('q'), e('Tr', (0,)), e('Q'), e('Tj', ('x',)))
check('Text mode save and restore', r.candidates[0].channel == 'stroke')
check('Image limitation', bool(run(e(kind='image')).issues))
check('No artifact coverage claim', not run(white, rect, e('f')).artifact_coverage_complete)
print('PD-06C1 candidate inspection verification: PASS')
