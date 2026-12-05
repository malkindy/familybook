#!/usr/bin/env python3

"""
Production Retrieval Contract Verification.

Verifies the request and result contracts used to
retrieve one installed Production Profile.
"""

from datetime import datetime, timezone

from familybook.db.contracts import (
    GetProductionProfileRequest,
    ProductionProfileResult,
    ProductionProfileValue,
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
        "PRODUCTION RETRIEVAL CONTRACT VERIFICATION"
    )

    separator()

    print()

    # ======================================================
    # Retrieval Request
    # ======================================================

    request = GetProductionProfileRequest(
        name="Verification Profile",
    )

    assert request.name == (
        "Verification Profile"
    )

    pass_check(
        "GetProductionProfileRequest"
    )

    # ======================================================
    # Result Values
    # ======================================================

    timestamp = datetime.now(
        timezone.utc
    )

    pdf_standard = ProductionProfileValue(
        code="PDF_STANDARD",
        property_group="PDF",
        data_type="ENUM",
        unit=None,
        value_text="PDF/X-4",
        updated_at=timestamp,
    )

    bleed_top = ProductionProfileValue(
        code="BLEED_TOP",
        property_group="BLEED",
        data_type="DECIMAL",
        unit="mm",
        value_decimal=3.0,
        updated_at=timestamp,
    )

    # ======================================================
    # Retrieval Result
    # ======================================================

    result = ProductionProfileResult(
        production_profile_id=7,
        name="Verification Profile",
        description="Retrieval contract verification",
        printer_name="Verification Printer",
        created_at=timestamp,
        updated_at=timestamp,
        values=(
            pdf_standard,
            bleed_top,
        ),
    )

    assert result.success is True

    assert result.production_profile_id == 7

    assert result.name == (
        "Verification Profile"
    )

    assert result.description == (
        "Retrieval contract verification"
    )

    assert result.printer_name == (
        "Verification Printer"
    )

    assert result.created_at == timestamp
    assert result.updated_at == timestamp

    assert result.values == (
        pdf_standard,
        bleed_top,
    )

    pass_check(
        "ProductionProfileResult"
    )

    # ======================================================
    # Complete Value Set Preserved
    # ======================================================

    assert tuple(
        value.code
        for value in result.values
    ) == (
        "PDF_STANDARD",
        "BLEED_TOP",
    )

    pass_check(
        "Retrieved value set preserved"
    )

    # ======================================================
    # Typed Values Preserved
    # ======================================================

    assert (
        result.values[0].value_text
        == "PDF/X-4"
    )

    assert (
        result.values[1].value_decimal
        == 3.0
    )

    pass_check(
        "Retrieved typed values preserved"
    )

    # ======================================================
    # Result
    # ======================================================

    print()

    separator()

    print(
        "[PASS] Production retrieval contract "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()