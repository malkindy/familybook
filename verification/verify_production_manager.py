#!/usr/bin/env python3

"""
Production Manager Verification.

Verifies conversion from the Production domain model
into the persistence request without using SQLite.
"""

from familybook.db.contracts import (
    ReplaceProductionProfileRequest,
)

from familybook.production.manager import (
    ProductionManager,
)

from familybook.production.model import (
    ProductionProfileDefinition,
    ProductionPropertyRecord,
)


def separator():

    print("=" * 70)


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


class FakeOperations:
    """
    Minimal Operations substitute used to capture
    the request produced by ProductionManager.
    """

    def __init__(
        self,
    ) -> None:

        self.request = None

    def execute(
        self,
        request,
    ):

        self.request = request


def main():

    separator()

    print(
        "PRODUCTION MANAGER VERIFICATION"
    )

    separator()

    print()

    operations = FakeOperations()

    manager = ProductionManager(
        operations=operations,
    )

    profile = ProductionProfileDefinition(
        name="Verification Profile",
        description="Manager verification profile",
        printer_name="Verification Printer",
        properties=(
            ProductionPropertyRecord(
                code="PDF_STANDARD",
                property_group="PDF",
                data_type="ENUM",
                unit=None,
                value="PDF/X-4",
            ),
            ProductionPropertyRecord(
                code="BLEED_TOP",
                property_group="BLEED",
                data_type="DECIMAL",
                unit="mm",
                value=3.0,
            ),
            ProductionPropertyRecord(
                code="MINIMUM_IMAGE_DPI",
                property_group="IMAGE",
                data_type="INTEGER",
                unit="dpi",
                value=300,
            ),
            ProductionPropertyRecord(
                code="HUMAN_APPROVAL_REQUIRED",
                property_group="APPROVAL",
                data_type="BOOLEAN",
                unit=None,
                value=True,
            ),
        ),
    )

    # ======================================================
    # Install Profile
    # ======================================================

    manager.install_profile(
        profile
    )

    request = operations.request

    assert isinstance(
        request,
        ReplaceProductionProfileRequest,
    )

    pass_check(
        "ReplaceProductionProfileRequest emitted"
    )

    # ======================================================
    # Profile Metadata
    # ======================================================

    assert request.name == (
        "Verification Profile"
    )

    assert request.description == (
        "Manager verification profile"
    )

    assert request.printer_name == (
        "Verification Printer"
    )

    assert request.updated_at is not None

    pass_check(
        "Profile metadata preserved"
    )

    # ======================================================
    # Complete Value Set
    # ======================================================

    assert len(
        request.values
    ) == 4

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
        "Complete value set preserved"
    )

    # ======================================================
    # ENUM Conversion
    # ======================================================

    pdf_standard = request.values[0]

    assert pdf_standard.value_text == "PDF/X-4"
    assert pdf_standard.value_boolean is None
    assert pdf_standard.value_integer is None
    assert pdf_standard.value_decimal is None

    pass_check(
        "ENUM value converted to value_text"
    )

    # ======================================================
    # DECIMAL Conversion
    # ======================================================

    bleed_top = request.values[1]

    assert bleed_top.value_decimal == 3.0
    assert bleed_top.value_boolean is None
    assert bleed_top.value_integer is None
    assert bleed_top.value_text is None

    pass_check(
        "DECIMAL value converted to value_decimal"
    )

    # ======================================================
    # INTEGER Conversion
    # ======================================================

    minimum_image_dpi = request.values[2]

    assert minimum_image_dpi.value_integer == 300
    assert minimum_image_dpi.value_boolean is None
    assert minimum_image_dpi.value_decimal is None
    assert minimum_image_dpi.value_text is None

    pass_check(
        "INTEGER value converted to value_integer"
    )

    # ======================================================
    # BOOLEAN Conversion
    # ======================================================

    approval = request.values[3]

    assert approval.value_boolean is True
    assert approval.value_integer is None
    assert approval.value_decimal is None
    assert approval.value_text is None

    pass_check(
        "BOOLEAN value converted to value_boolean"
    )

    # ======================================================
    # Common Timestamp
    # ======================================================

    for value in request.values:

        assert (
            value.updated_at
            == request.updated_at
        )

    pass_check(
        "Common profile update timestamp preserved"
    )

    # ======================================================
    # Result
    # ======================================================

    print()

    separator()

    print(
        "[PASS] Production Manager "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()