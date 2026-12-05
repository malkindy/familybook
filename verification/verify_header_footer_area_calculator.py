#!/usr/bin/env python3

"""
============================================================
Header / Footer Area Calculator Verification

Verifies header and footer regions inside the
page MarginArea.

Verification only.
============================================================
"""

from familybook.layout.geometry.chart_area import (
    MarginArea,
)

from familybook.layout.geometry.chart_area_calculator import (
    ChartAreaCalculator,
)


def main():

    calculator = ChartAreaCalculator()

    margin_area = MarginArea(
        x=20.0,
        y=15.0,
        width=262.0,
        height=180.0,
    )

    header_area = calculator.calculate_header_area(
        margin_area,
        header_height=10.0,
    )

    footer_area = calculator.calculate_footer_area(
        margin_area,
        footer_height=10.0,
    )

    print()
    print("=" * 70)
    print("HEADER / FOOTER AREA VERIFICATION")
    print("=" * 70)

    print()
    print("HEADER")
    print("-" * 70)
    print(f"x      : {header_area.x} mm")
    print(f"y      : {header_area.y} mm")
    print(f"width  : {header_area.width} mm")
    print(f"height : {header_area.height} mm")

    print()
    print("FOOTER")
    print("-" * 70)
    print(f"x      : {footer_area.x} mm")
    print(f"y      : {footer_area.y} mm")
    print(f"width  : {footer_area.width} mm")
    print(f"height : {footer_area.height} mm")

    print()
    print("=" * 70)

    assert header_area.x == 20.0
    assert header_area.y == 15.0
    assert header_area.width == 262.0
    assert header_area.height == 10.0

    assert footer_area.x == 20.0
    assert footer_area.y == 185.0
    assert footer_area.width == 262.0
    assert footer_area.height == 10.0

    print(
        "[PASS] Header and Footer area "
        "calculations are correct."
    )

    print("=" * 70)
    print()


if __name__ == "__main__":
    main()