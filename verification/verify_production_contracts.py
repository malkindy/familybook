#!/usr/bin/env python3

"""
Production Persistence Contract Verification.

Verifies the database contracts used to persist one
complete Production Profile and its controlled values.
"""

from datetime import datetime, timezone

from familybook.db.contracts import (
    ProductionProfileValue,
    ReplaceProductionProfileRequest,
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
        "PRODUCTION PERSISTENCE CONTRACT VERIFICATION"
    )

    separator()

    print()

    timestamp = datetime.now(
        timezone.utc
    )

    # ======================================================
    # ENUM / TEXT Value
    # ======================================================

    pdf_standard = ProductionProfileValue(
        code="PDF_STANDARD",
        property_group="PDF",
        data_type="ENUM",
        unit=None,
        value_text="PDF/X-4",
        updated_at=timestamp,
    )

    assert pdf_standard.code == "PDF_STANDARD"
    assert pdf_standard.property_group == "PDF"
    assert pdf_standard.data_type == "ENUM"
    assert pdf_standard.unit is None

    assert pdf_standard.value_boolean is None
    assert pdf_standard.value_integer is None
    assert pdf_standard.value_decimal is None
    assert pdf_standard.value_text == "PDF/X-4"

    assert pdf_standard.updated_at == timestamp

    pass_check(
        "ENUM ProductionProfileValue"
    )

    # ======================================================
    # DECIMAL Value
    # ======================================================

    bleed_top = ProductionProfileValue(
        code="BLEED_TOP",
        property_group="BLEED",
        data_type="DECIMAL",
        unit="mm",
        value_decimal=3.0,
        updated_at=timestamp,
    )

    assert bleed_top.value_decimal == 3.0
    assert bleed_top.value_boolean is None
    assert bleed_top.value_integer is None
    assert bleed_top.value_text is None

    pass_check(
        "DECIMAL ProductionProfileValue"
    )

    # ======================================================
    # INTEGER Value
    # ======================================================

    minimum_image_dpi = ProductionProfileValue(
        code="MINIMUM_IMAGE_DPI",
        property_group="IMAGE",
        data_type="INTEGER",
        unit="dpi",
        value_integer=300,
        updated_at=timestamp,
    )

    assert minimum_image_dpi.value_integer == 300

    pass_check(
        "INTEGER ProductionProfileValue"
    )

    # ======================================================
    # BOOLEAN Value
    # ======================================================

    human_approval = ProductionProfileValue(
        code="HUMAN_APPROVAL_REQUIRED",
        property_group="APPROVAL",
        data_type="BOOLEAN",
        unit=None,
        value_boolean=True,
        updated_at=timestamp,
    )

    assert human_approval.value_boolean is True

    pass_check(
        "BOOLEAN ProductionProfileValue"
    )

    # ======================================================
    # Replace Request
    # ======================================================

    request = ReplaceProductionProfileRequest(
        name="Verification Profile",
        description=(
            "Persistence contract verification"
        ),
        printer_name="Verification Printer",
        values=(
            pdf_standard,
            bleed_top,
            minimum_image_dpi,
            human_approval,
        ),
        updated_at=timestamp,
    )

    assert request.name == (
        "Verification Profile"
    )

    assert request.description == (
        "Persistence contract verification"
    )

    assert request.printer_name == (
        "Verification Printer"
    )

    assert request.updated_at == timestamp

    assert request.values == (
        pdf_standard,
        bleed_top,
        minimum_image_dpi,
        human_approval,
    )

    pass_check(
        "ReplaceProductionProfileRequest"
    )

    # ======================================================
    # Complete Value Set Preserved
    # ======================================================

    assert tuple(
        value.code
        for value in request.values
    ) == (
        "PDF_STANDARD",
        "BLEED_TOP",
        "MINIMUM_IMAGE_DPI",
        "HUMAN_APPROVAL_REQUIRED",
    )

    pass_check(
        "Complete Production value set preserved"
    )

    # ======================================================
    # Result
    # ======================================================

    print()

    separator()

    print(
        "[PASS] Production persistence contract "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()