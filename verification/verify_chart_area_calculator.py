#!/usr/bin/env python3

"""
============================================================
Chart Area Calculator Verification

Verifies V1 drawable chart-area calculations for
left-hand and right-hand landscape pages.

Verification only.
============================================================
"""

from familybook.layout.geometry.chart_area_calculator import (
    ChartAreaCalculator,
)


def calculate(
    orientation,
    page_side,
):

    calculator = ChartAreaCalculator()

    return calculator.calculate(
        page_width=210.0,
        page_height=297.0,
        orientation=orientation,
        page_side=page_side,
        margin_top=20.0,
        margin_bottom=20.0,
        margin_inside=25.0,
        margin_outside=20.0,
        header_height=12.0,
        footer_height=12.0,
        content_padding=5.0,
        chart_margin_top=5.0,
        chart_margin_bottom=5.0,
        chart_margin_left=5.0,
        chart_margin_right=5.0,
        chart_padding_top=8.0,
        chart_padding_bottom=8.0,
        chart_padding_left=8.0,
        chart_padding_right=8.0,
    )


def show(
    label,
    area,
):

    print()
    print(label)
    print("-" * 70)

    print(f"x      : {area.x} mm")
    print(f"y      : {area.y} mm")
    print(f"width  : {area.width} mm")
    print(f"height : {area.height} mm")


def main():

    left_page = calculate(
        "LANDSCAPE",
        "LEFT",
    )

    right_page = calculate(
        "LANDSCAPE",
        "RIGHT",
    )

    print()
    print("=" * 70)
    print("CHART AREA CALCULATOR VERIFICATION")
    print("=" * 70)

    show(
        "LANDSCAPE LEFT PAGE",
        left_page,
    )

    show(
        "LANDSCAPE RIGHT PAGE",
        right_page,
    )

    print()
    print("=" * 70)

    assert left_page.x == 38.0
    assert left_page.y == 50.0
    assert left_page.width == 216.0
    assert left_page.height == 110.0

    assert right_page.x == 43.0
    assert right_page.y == 50.0
    assert right_page.width == 216.0
    assert right_page.height == 110.0

    print(
        "[PASS] Left and right page "
        "ChartArea calculations are correct."
    )

    print("=" * 70)
    print()


if __name__ == "__main__":
    main()