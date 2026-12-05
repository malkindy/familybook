"""Return captured render geometry only for successful Publisher renders.

This stage transports unbound geometry. PDF checksum binding is separate.
"""

from familybook.production.render_stroke_capture import RenderStrokeCapture
from familybook.renderer.rendering_result import RenderingResult


def publisher_render_capture_result(
    result: RenderingResult,
    *,
    capture_strokes: bool,
    stroke_capture: RenderStrokeCapture | None,
) -> RenderingResult | tuple[RenderingResult, RenderStrokeCapture | None]:
    """Keep legacy return type; suppress evidence on failed render outcomes."""
    if not capture_strokes:
        return result
    if not result.success:
        return result, None
    if not isinstance(stroke_capture, RenderStrokeCapture):
        raise ValueError("Successful captured render requires stroke geometry")
    return result, stroke_capture
