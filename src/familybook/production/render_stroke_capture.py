"""Capture stroke geometry from the exact arguments supplied to an HTML renderer.

This is pre-PDF, unbound evidence. Artifact checksum binding is a separate step.
"""

from dataclasses import dataclass

from familybook.production.stroke_geometry_evidence import StrokeMeasurement


@dataclass(frozen=True)
class RenderStrokeCapture:
    """The four Family Book stroke categories used in one successful render call."""

    measurements: tuple[StrokeMeasurement, ...]


def render_with_stroke_capture(renderer, **render_kwargs):
    """Render once and return (rendered_html_publication, captured_strokes).

    Capture the arguments handed to the renderer, not subsequently changed
    Theme settings. Failed renders return no evidence.
    """
    specifications = (
        ("PARENT_CHILD", "parent_child_line_width", None),
        ("SPOUSE", "spouse_line_width", None),
        ("MALE_BOX_BORDER", "male_box_border_width", "male_box_border_visible"),
        ("FEMALE_BOX_BORDER", "female_box_border_width", "female_box_border_visible"),
    )
    measurements = []
    for kind, width_key, visible_key in specifications:
        width = render_kwargs[width_key]
        present = True if visible_key is None else render_kwargs[visible_key]
        measurements.append(StrokeMeasurement(kind, width, present))
    capture = RenderStrokeCapture(tuple(measurements))
    rendered = renderer.render(**render_kwargs)
    return rendered, capture
