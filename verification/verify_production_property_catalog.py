#!/usr/bin/env python3

"""
Production Property Catalog Verification.

Verifies the approved Version 1 Production Property Catalog.
"""

from familybook.production.property_catalog import (
    PRODUCTION_PROPERTY_CATALOG,
    resolve_production_property,
)


def separator():

    print("=" * 70)


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


def main():

    separator()

    print(
        "PRODUCTION PROPERTY CATALOG VERIFICATION"
    )

    separator()

    print()

    # ======================================================
    # Catalog Size
    # ======================================================

    expected_count = 19

    actual_count = len(
        PRODUCTION_PROPERTY_CATALOG
    )

    assert actual_count == expected_count

    pass_check(
        f"Catalog contains {expected_count} properties"
    )

    # ======================================================
    # PDF
    # ======================================================

    pdf_standard = (
        resolve_production_property(
            "PDF_STANDARD"
        )
    )

    assert pdf_standard.property_group == "PDF"
    assert pdf_standard.data_type == "ENUM"
    assert pdf_standard.unit is None

    pass_check(
        "PDF_STANDARD definition"
    )

    # ======================================================
    # Page
    # ======================================================

    finished_width = (
        resolve_production_property(
            "FINISHED_WIDTH"
        )
    )

    assert finished_width.property_group == "PAGE"
    assert finished_width.data_type == "DECIMAL"
    assert finished_width.unit == "mm"

    mixed_orientation = (
        resolve_production_property(
            "MIXED_ORIENTATION_ALLOWED"
        )
    )

    assert mixed_orientation.property_group == "PAGE"
    assert mixed_orientation.data_type == "BOOLEAN"
    assert mixed_orientation.unit is None

    pass_check(
        "PAGE property definitions"
    )

    # ======================================================
    # Bleed
    # ======================================================

    for code in (
        "BLEED_TOP",
        "BLEED_RIGHT",
        "BLEED_BOTTOM",
        "BLEED_LEFT",
    ):

        definition = (
            resolve_production_property(
                code
            )
        )

        assert definition.property_group == "BLEED"
        assert definition.data_type == "DECIMAL"
        assert definition.unit == "mm"

    pass_check(
        "BLEED property definitions"
    )

    # ======================================================
    # Color
    # ======================================================

    ink_coverage = (
        resolve_production_property(
            "MAXIMUM_TOTAL_INK_COVERAGE"
        )
    )

    assert ink_coverage.property_group == "COLOR"
    assert ink_coverage.data_type == "DECIMAL"
    assert ink_coverage.unit == "percent"

    pass_check(
        "COLOR property definitions"
    )

    # ======================================================
    # Image
    # ======================================================

    minimum_image_dpi = (
        resolve_production_property(
            "MINIMUM_IMAGE_DPI"
        )
    )

    assert minimum_image_dpi.property_group == "IMAGE"
    assert minimum_image_dpi.data_type == "INTEGER"
    assert minimum_image_dpi.unit == "dpi"

    pass_check(
        "IMAGE property definitions"
    )

    # ======================================================
    # Line
    # ======================================================

    minimum_line_width = (
        resolve_production_property(
            "MINIMUM_LINE_WIDTH"
        )
    )

    assert minimum_line_width.property_group == "LINE"
    assert minimum_line_width.data_type == "DECIMAL"
    assert minimum_line_width.unit == "pt"

    pass_check(
        "LINE property definitions"
    )

    # ======================================================
    # Approval
    # ======================================================

    approval = (
        resolve_production_property(
            "HUMAN_APPROVAL_REQUIRED"
        )
    )

    assert approval.property_group == "APPROVAL"
    assert approval.data_type == "BOOLEAN"
    assert approval.unit is None

    pass_check(
        "APPROVAL property definition"
    )

    # ======================================================
    # Catalog Key Integrity
    # ======================================================

    for code, definition in (
        PRODUCTION_PROPERTY_CATALOG.items()
    ):

        assert code == definition.code

    pass_check(
        "Catalog keys match property codes"
    )

    # ======================================================
    # Unknown Code Rejection
    # ======================================================

    try:

        resolve_production_property(
            "UNKNOWN_PROPERTY"
        )

    except KeyError:

        pass_check(
            "Unknown property code rejected"
        )

    else:

        raise AssertionError(
            "Unknown Production property code "
            "was not rejected"
        )

    # ======================================================
    # Result
    # ======================================================

    print()

    separator()

    print(
        "[PASS] Production Property Catalog "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()