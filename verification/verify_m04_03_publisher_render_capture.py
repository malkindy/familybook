#!/usr/bin/env python3
"""FB-M04-03B2B3B1 — Publisher render capture outcome contract."""

from familybook.production.publisher_render_capture import publisher_render_capture_result
from familybook.production.render_stroke_capture import RenderStrokeCapture
from familybook.production.stroke_geometry_evidence import StrokeMeasurement
from familybook.renderer.rendering_result import RenderingResult


def main():
    measurements = (
        StrokeMeasurement("PARENT_CHILD", 0.5, True),
        StrokeMeasurement("SPOUSE", 0.5, True),
        StrokeMeasurement("MALE_BOX_BORDER", 0.5, True),
        StrokeMeasurement("FEMALE_BOX_BORDER", 0.5, True),
    )
    capture = RenderStrokeCapture(measurements)
    for success in (True, False):
        result = RenderingResult(success, "/tmp/example.pdf", 0 if success else 1, "", "")
        assert publisher_render_capture_result(
            result, capture_strokes=False, stroke_capture=capture,
        ) is result
        print(f"[PASS] Legacy render contract (success={success})")
        returned_result, returned_capture = publisher_render_capture_result(
            result, capture_strokes=True, stroke_capture=capture,
        )
        assert returned_result is result
        assert returned_capture is (capture if success else None)
        print(f"[PASS] Captured render outcome (success={success})")
    try:
        publisher_render_capture_result(
            RenderingResult(True, "/tmp/example.pdf", 0, "", ""),
            capture_strokes=True, stroke_capture=None,
        )
    except ValueError:
        print("[PASS] Missing successful-render evidence rejected")
    else:
        raise AssertionError("Missing evidence was accepted")


if __name__ == "__main__":
    main()
