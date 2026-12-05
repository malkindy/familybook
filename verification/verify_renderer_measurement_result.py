#!/usr/bin/env python3

"""
Verify renderer measurement result models.
"""

from familybook.renderer.measurement_result import (
    MeasurementBox,
    MeasurementResult,
)


box = MeasurementBox(
    element_id="index-entry-0001",
    page_number=397,
    x=434.031496,
    y=498.897638,
    width=334.157480,
    height=20.395508,
)

result = MeasurementResult(
    success=True,
    boxes=(box,),
    exit_code=0,
    stdout="",
    stderr="",
)


assert result.success is True
assert result.exit_code == 0
assert len(result.boxes) == 1

measured = result.boxes[0]

assert measured.element_id == "index-entry-0001"
assert measured.page_number == 397
assert measured.x == 434.031496
assert measured.y == 498.897638
assert measured.width == 334.157480
assert measured.height == 20.395508

print("[PASS] Renderer measurement result")