#!/usr/bin/env python3

"""
Child Row Calculator Verification
"""

from familybook.layout.geometry.child_row_calculator import (
    ChildRowCalculator,
)


def separator():
    print("=" * 70)


separator()
print("CHILD ROW CALCULATOR VERIFICATION")
separator()

calculator = ChildRowCalculator()

box_width = 40
sibling_gap = 8

cases = [
    # available width, expected capacity
    (39, 0),
    (40, 1),
    (87, 1),
    (88, 2),
    (135, 2),
    (136, 3),
    (183, 3),
    (184, 4),
]

print()
print(f"Person Box Width : {box_width} mm")
print(f"Sibling Gap      : {sibling_gap} mm")

print()
separator()
print("CAPACITY CASES")
separator()
print()

for available_width, expected in cases:
    actual = calculator.capacity(
        available_width=available_width,
        box_width=box_width,
        sibling_gap=sibling_gap,
    )

    print(
        f"Available {available_width:>3} mm"
        f" -> Capacity {actual}"
    )

    assert actual == expected

print()
separator()
print(
    "[PASS] Child-row capacity respects fixed Person-box "
    "width and sibling gap."
)
separator()