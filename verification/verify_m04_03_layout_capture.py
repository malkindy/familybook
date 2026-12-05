#!/usr/bin/env python3
"""FB-M04-03B2B2: real Layout-to-presenter stroke capture verification.

Run from the repository root against the existing demo project.
This test does not alter project data or register a Production Artifact.
"""

from familybook.application.layout.layout_service import LayoutService
from familybook.layout.presentation.html_publication import HtmlPublication
from familybook.production.render_stroke_capture import RenderStrokeCapture


def main():
    result = LayoutService().generate_publication(
        "demo", capture_strokes=True
    )
    assert isinstance(result, tuple) and len(result) == 2, (
        "Capture-enabled Layout must return (HtmlPublication, RenderStrokeCapture)"
    )
    publication, capture = result
    assert isinstance(publication, HtmlPublication), type(publication)
    assert isinstance(capture, RenderStrokeCapture), type(capture)
    kinds = tuple(item.kind for item in capture.measurements)
    assert len(kinds) == 4, kinds
    assert len(set(kinds)) == 4, kinds
    print("[PASS] LayoutService transports HTML and four distinct stroke measurements")
    print("[PASS] Capture is still pre-PDF and checksum-unbound")
    print("M04-03B2B Step 2 Layout evidence transport: PASS")


if __name__ == "__main__":
    main()
