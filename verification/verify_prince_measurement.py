#!/usr/bin/env python3

"""
Verify Prince renderer physical measurement.
"""

from familybook.renderer.measurement_request import (
    MeasurementRequest,
)
from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)


html = """
<!DOCTYPE html>
<html>
<head>
<style>
@page {
    size: 297mm 210mm;
    margin: 0;
}

#measurement-test {
    position: absolute;
    left: 31mm;
    top: 34mm;
    width: 100mm;
    height: 20mm;
}
</style>
</head>
<body>
<div id="measurement-test">
    Measurement Test
</div>
</body>
</html>
"""


request = MeasurementRequest(
    html=html,
    element_ids=(
        "measurement-test",
    ),
)


result = PrinceRendererAdapter().measure(
    request
)


assert result.success is True
assert result.exit_code == 0
assert len(result.boxes) == 1

box = result.boxes[0]

assert box.element_id == "measurement-test"
assert box.page_number == 1

print(
    "Element:",
    box.element_id,
)

print(
    "Page:",
    box.page_number,
)

print(
    "X:",
    box.x,
)

print(
    "Y:",
    box.y,
)

print(
    "Width:",
    box.width,
)

print(
    "Height:",
    box.height,
)

print(
    "[PASS] Prince renderer measurement"
)