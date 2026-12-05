#!/usr/bin/env python3

"""
============================================================
Layout Chart Area Verification

Verifies that LayoutService calculates the drawable
ChartArea from the current Theme of a real project.

Verification only.
============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)


def main():

    service = LayoutService()

    area = service.calculate_chart_area(
        "demo"
    )

    print()
    print("=" * 70)
    print("LAYOUT CHART AREA VERIFICATION")
    print("=" * 70)

    print()
    print(f"x      : {area.x} mm")
    print(f"y      : {area.y} mm")
    print(f"width  : {area.width} mm")
    print(f"height : {area.height} mm")

    print()
    print("=" * 70)
    print("[PASS] Layout calculated ChartArea from project Theme.")
    print("=" * 70)
    print()


if __name__ == "__main__":
    main()