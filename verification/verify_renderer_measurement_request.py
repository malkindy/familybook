#!/usr/bin/env python3

"""
Verify renderer measurement request model.
"""

from familybook.renderer.measurement_request import (
    MeasurementRequest,
)


request = MeasurementRequest(
    html="<html><body></body></html>",
    element_ids=(
        "index-entry-0001",
        "index-entry-0002",
    ),
    base_url="/tmp/publication",
)


assert request.html == "<html><body></body></html>"
assert request.element_ids == (
    "index-entry-0001",
    "index-entry-0002",
)
assert request.base_url == "/tmp/publication"

print("[PASS] Renderer measurement request")