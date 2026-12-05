#!/usr/bin/env python3

"""
============================================================
Layout Theme Access Verification

Verifies that the Layout application service can
access the current persistent Theme properties of
a Family Book project.

Verification only.
============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)


def main():

    service = LayoutService()

    properties = (
        service.load_current_theme_properties(
            "demo"
        )
    )

    print()
    print("=" * 70)
    print("LAYOUT THEME ACCESS VERIFICATION")
    print("=" * 70)

    print()
    print(
        "Theme properties loaded:",
        len(properties),
    )

    print()
    print("=" * 70)
    print("LAYOUT-RELEVANT THEME PROPERTIES")
    print("=" * 70)

    wanted_codes = {
        "PAGE.WIDTH",
        "PAGE.HEIGHT",
        "PAGE.MARGIN_TOP",
        "PAGE.MARGIN_BOTTOM",
        "PAGE.MARGIN_INSIDE",
        "PAGE.MARGIN_OUTSIDE",
        "PAGE.HEADER_HEIGHT",
        "PAGE.HEADER_PADDING",
        "PAGE.CONTENT_PADDING",
        "PAGE.FOOTER_HEIGHT",
        "PAGE.FOOTER_PADDING",
        "CHART.MARGIN_TOP",
        "CHART.MARGIN_BOTTOM",
        "CHART.MARGIN_LEFT",
        "CHART.MARGIN_RIGHT",
        "CHART.PADDING_TOP",
        "CHART.PADDING_BOTTOM",
        "CHART.PADDING_LEFT",
        "CHART.PADDING_RIGHT",
        "CHART.SIBLING_GAP",
        "CHART.GENERATION_GAP",
        "CHART.SPOUSE_GAP",
        "CHART.CHILD_ROW_GAP",
        "CHART.FAMILY_GAP",
    }

    found = 0

    for property_value in properties:

        if property_value.code not in wanted_codes:
            continue

        found += 1

        value = (
            property_value.value_decimal
            if property_value.value_decimal is not None
            else property_value.value_integer
            if property_value.value_integer is not None
            else property_value.value_boolean
            if property_value.value_boolean is not None
            else property_value.value_text
        )

        print()
        print(
            f"{property_value.code:<35}: "
            f"{value}"
        )

    print()
    print("=" * 70)

    if found != len(wanted_codes):

        print(
            f"[FAIL] Layout found {found} of "
            f"{len(wanted_codes)} requested "
            "Theme properties."
        )

    else:

        print(
            "[PASS] Layout can access all requested "
            "persistent Theme parameters."
        )

    print("=" * 70)
    print()


if __name__ == "__main__":
    main()