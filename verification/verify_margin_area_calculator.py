#!/usr/bin/env python3

"""
============================================================
Margin Area Calculator Verification

Verifies the page-margin rectangle for left-hand
and right-hand landscape pages.

Verification only.
============================================================
"""

from familybook.layout.geometry.chart_area_calculator import (
    ChartAreaCalculator,
)


def main():

    calculator = ChartAreaCalculator()

    left_area = calculator.calculate_margin_area(
        page_width=210.0,
        page_height=297.0,
        orientation="LANDSCAPE",
        page_side="LEFT",
        margin_top=15.0,
        margin_bottom=15.0,
        margin_inside=20.0,
        margin_outside=15.0,
    )

    right_area = calculator.calculate_margin_area(
        page_width=210.0,
        page_height=297.0,
        orientation="LANDSCAPE",
        page_side="RIGHT",
        margin_top=15.0,
        margin_bottom=15.0,
        margin_inside=20.0,
        margin_outside=15.0,
    )

    print()
    print("=" * 70)
    print("MARGIN AREA CALCULATOR VERIFICATION")
    print("=" * 70)

    print()
    print("LANDSCAPE LEFT PAGE")
    print("-" * 70)
    print(f"x      : {left_area.x} mm")
    print(f"y      : {left_area.y} mm")
    print(f"width  : {left_area.width} mm")
    print(f"height : {left_area.height} mm")

    print()
    print("LANDSCAPE RIGHT PAGE")
    print("-" * 70)
    print(f"x      : {right_area.x} mm")
    print(f"y      : {right_area.y} mm")
    print(f"width  : {right_area.width} mm")
    print(f"height : {right_area.height} mm")

    print()
    print("=" * 70)

    assert left_area.x == 15.0
    assert left_area.y == 15.0
    assert left_area.width == 262.0
    assert left_area.height == 180.0

    assert right_area.x == 20.0
    assert right_area.y == 15.0
    assert right_area.width == 262.0
    assert right_area.height == 180.0

    print(
        "[PASS] Left and right MarginArea "
        "calculations are correct."
    )

    print("=" * 70)
    print()


if __name__ == "__main__":
    main()