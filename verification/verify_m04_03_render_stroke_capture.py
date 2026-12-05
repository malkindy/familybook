#!/usr/bin/env python3
"""M04-03B2A: Verify renderer-argument stroke capture boundary."""

import sys
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from familybook.production.render_stroke_capture import render_with_stroke_capture


def main():
    arguments = dict(
        parent_child_line_width=0.4,
        spouse_line_width=0.6,
        male_box_border_width=0.8,
        male_box_border_visible=True,
        female_box_border_width=0,
        female_box_border_visible=False,
    )
    renderer = Mock()
    renderer.render.return_value = "rendered"
    rendered, capture = render_with_stroke_capture(renderer, **arguments)
    assert rendered == "rendered"
    renderer.render.assert_called_once_with(**arguments)
    print("[PASS] Render invoked once with exact geometry arguments")

    by_kind = {m.kind: m for m in capture.measurements}
    assert len(by_kind) == 4
    assert by_kind["PARENT_CHILD"].width_pt == 0.4
    assert by_kind["SPOUSE"].width_pt == 0.6
    assert by_kind["MALE_BOX_BORDER"].present is True
    assert by_kind["FEMALE_BOX_BORDER"].present is False
    print("[PASS] All four stroke categories captured, including absent border")

    arguments["parent_child_line_width"] = 5.0
    assert by_kind["PARENT_CHILD"].width_pt == 0.4
    print("[PASS] Capture unaffected by later settings changes")

    for invalid in (0, -1, float("nan"), float("inf")):
        bad = dict(arguments, spouse_line_width=invalid)
        try:
            render_with_stroke_capture(renderer, **bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Invalid stroke accepted: {invalid}")
    assert renderer.render.call_count == 1
    print("[PASS] Invalid geometry rejected before rendering")

    failing = Mock()
    failing.render.side_effect = RuntimeError("render failed")
    try:
        render_with_stroke_capture(failing, **arguments)
    except RuntimeError:
        pass
    else:
        raise AssertionError("Renderer failure was swallowed")
    print("[PASS] Failed render produces no returned capture")
    print("M04-03B2A render stroke capture: PASS")


if __name__ == "__main__":
    main()
