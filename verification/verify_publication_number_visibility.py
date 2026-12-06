#!/usr/bin/env python3
"""Verify person-box number visibility through presenter and renderer."""
import ast
import inspect
import sys
import textwrap
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from familybook.layout.presentation.html_publication_presenter import HtmlPublicationPresenter
from familybook.layout.publication.model import Person


def person(sex, identifier):
    p = Person()
    p.sex = sex
    p.publication_id = identifier
    p.display_name = 'Test ' + identifier
    return NS(person=p, destination_id='dest-' + identifier,
              x=1, y=2, width=34, height=21)


husband, wife, child = person('M', 'P1'), person('F', 'P2'), person('F', 'P3')
family = NS(family=NS(publication_id='F1'), husband=husband, wife=wife,
            children=[child], x=1, y=2, width=100, height=50)
placement = NS(branches=[NS(chunks=[NS(rows=[NS(families=[family])])])],
               family_ids=('F1',), family_count=1, chunk_count=1)
routing = NS(family_ids=('F1',), families=[NS(family_id='F1', paths=[])])
area = NS(x=1, y=2, width=100, height=100)
# Supply neutral values for unrelated required presentation properties.
root = ast.parse(textwrap.dedent(inspect.getsource(HtmlPublicationPresenter.present)))
codes = {n.slice.value for n in ast.walk(root) if isinstance(n, ast.Subscript)
         and isinstance(n.value, ast.Name) and n.value.id == 'values'
         and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str)}
base = [NS(code=c, value_decimal=1.0, value_integer=None,
           value_boolean=None, value_text=None) for c in codes]
for settings, expected in [({}, ('P1','P2','P3')),
                           ({'DEFAULT': False}, ()),
                           ({'MALE': False, 'FEMALE': True}, ('P2','P3')),
                           ({'MALE': True, 'FEMALE': False}, ('P1',)),
                           ({'DEFAULT': False, 'MALE': True}, ('P1',)),
                           ({'MALE': False, 'FEMALE': False}, ()),
                           ({'MALE': True, 'FEMALE': True}, ('P1','P2','P3'))]:
    props = base + [NS(code=f'PERSON_BOX.{k}.PUBLICATION_NUMBER_VISIBLE',
                       value_decimal=None, value_integer=None, value_boolean=v,
                       value_text=None) for k,v in settings.items()]
    result = HtmlPublicationPresenter().present(placement, routing, 297, 210,
                                                area, area, props)
    for identifier in ('P1','P2','P3'):
        assert (f'<div class="person-id">{identifier}</div>' in result.body_html) == (identifier in expected)
        assert f'id="dest-{identifier}"' in result.body_html
        assert f'data-person-id="{identifier}"' in result.body_html
    assert len(result.person_occurrences) == 3
    assert result.family_ids == ('F1',)
    print(f'[PASS] {settings}: visible {expected}; identifiers preserved')
print('[PASS] Publication number visibility')
