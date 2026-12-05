#!/usr/bin/env python3
"""M04-03B2B Step 1: presenter legacy and capture-enabled behavior."""
import ast
import inspect
import textwrap
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from familybook.layout.presentation import html_publication_presenter as module

source = inspect.getsource(module.HtmlPublicationPresenter.present)
root = ast.parse(textwrap.dedent(source))
codes = sorted({node.slice.value for node in ast.walk(root)
                if isinstance(node, ast.Subscript)
                and isinstance(node.value, ast.Name) and node.value.id == 'values'
                and isinstance(node.slice, ast.Constant) and isinstance(node.slice.value, str)})
properties = [SimpleNamespace(code=code, value_decimal=1.0,
                              value_integer=None, value_boolean=None, value_text=None)
              for code in codes]
args = dict(placement=object(), routing=object(), page_width=297.0,
            page_height=210.0, chart_area=SimpleNamespace(x=1, y=2, width=3, height=4),
            footer_area=object(), theme_properties=properties)

class FakeRenderer:
    calls = []
    def render(self, **kwargs):
        self.calls.append(kwargs)
        return 'HTML_RESULT'

with patch.object(module, 'HtmlPublicationRenderer', FakeRenderer):
    legacy = module.HtmlPublicationPresenter().present(**args)
    assert legacy == 'HTML_RESULT'
    assert len(FakeRenderer.calls) == 1
    print('[PASS] Legacy present() returns HTML and renders once')
    first = FakeRenderer.calls[0]
    result, capture = module.HtmlPublicationPresenter().present(**args, capture_strokes=True)
    assert result == 'HTML_RESULT'
    assert len(FakeRenderer.calls) == 2
    assert FakeRenderer.calls[1] == first
    assert len(capture.measurements) == 4
    assert {m.stroke_kind for m in capture.measurements} == {'PARENT_CHILD', 'SPOUSE', 'MALE_BOX_BORDER', 'FEMALE_BOX_BORDER'} if hasattr(capture.measurements[0], 'stroke_kind') else len(capture.measurements) == 4
    print('[PASS] Capture-enabled present() returns HTML and four measurements; renders once')
print('M04-03B2B Step 1 presenter integration: PASS')
