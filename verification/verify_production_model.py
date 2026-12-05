#!/usr/bin/env python3

"""
Production Model Verification.

Verifies the application-level Production Profile
definition model independently of persistence.
"""

from dataclasses import FrozenInstanceError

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


def main():

    separator()

    print(
        "PRODUCTION MODEL VERIFICATION"
    )

    separator()

    print()

    # ======================================================
    # Production Property Record
    # ======================================================

    pdf_standard = ProductionPropertyRecord(
        code="PDF_STANDARD",
        property_group="PDF",
        data_type="ENUM",
        unit=None,
        value="PDF/X-4",
    )

    assert pdf_standard.code == "PDF_STANDARD"
    assert pdf_standard.property_group == "PDF"
    assert pdf_standard.data_type == "ENUM"
    assert pdf_standard.unit is None
    assert pdf_standard.value == "PDF/X-4"

    pass_check(
        "ProductionPropertyRecord created"
    )

    # ======================================================
    # Different Value Types
    # ======================================================

    bleed_top = ProductionPropertyRecord(
        code="BLEED_TOP",
        property_group="BLEED",
        data_type="DECIMAL",
        unit="mm",
        value=3.0,
    )

    minimum_image_dpi = ProductionPropertyRecord(
        code="MINIMUM_IMAGE_DPI",
        property_group="IMAGE",
        data_type="INTEGER",
        unit="dpi",
        value=300,
    )

    approval = ProductionPropertyRecord(
        code="HUMAN_APPROVAL_REQUIRED",
        property_group="APPROVAL",
        data_type="BOOLEAN",
        unit=None,
        value=True,
    )

    assert isinstance(
        bleed_top.value,
        float,
    )

    assert isinstance(
        minimum_image_dpi.value,
        int,
    )

    assert isinstance(
        approval.value,
        bool,
    )

    pass_check(
        "Production property value types represented"
    )

    # ======================================================
    # Production Profile Definition
    # ======================================================

    profile = ProductionProfileDefinition(
        name="Verification Profile",
        description=(
            "Production model verification profile"
        ),
        printer_name="Verification Printer",
        properties=(
            pdf_standard,
            bleed_top,
            minimum_image_dpi,
            approval,
        ),
    )

    assert profile.name == "Verification Profile"

    assert profile.description == (
        "Production model verification profile"
    )

    assert profile.printer_name == (
        "Verification Printer"
    )

    assert len(
        profile.properties
    ) == 4

    pass_check(
        "ProductionProfileDefinition created"
    )

    # ======================================================
    # Property Order
    # ======================================================

    assert tuple(
        property_record.code
        for property_record in profile.properties
    ) == (
        "PDF_STANDARD",
        "BLEED_TOP",
        "MINIMUM_IMAGE_DPI",
        "HUMAN_APPROVAL_REQUIRED",
    )

    pass_check(
        "Property order preserved"
    )

    # ======================================================
    # Optional Metadata
    # ======================================================

    minimal_profile = ProductionProfileDefinition(
        name="Minimal Profile",
        description=None,
        printer_name=None,
        properties=(),
    )

    assert minimal_profile.description is None
    assert minimal_profile.printer_name is None
    assert minimal_profile.properties == ()

    pass_check(
        "Optional profile metadata supported"
    )

    # ======================================================
    # Immutability
    # ======================================================

    try:

        profile.name = "Changed Profile"

    except FrozenInstanceError:

        pass_check(
            "ProductionProfileDefinition immutable"
        )

    else:

        raise AssertionError(
            "ProductionProfileDefinition was mutable"
        )

    try:

        pdf_standard.value = "Changed"

    except FrozenInstanceError:

        pass_check(
            "ProductionPropertyRecord immutable"
        )

    else:

        raise AssertionError(
            "ProductionPropertyRecord was mutable"
        )

    # ======================================================
    # Result
    # ======================================================

    print()

    separator()

    print(
        "[PASS] Production Model verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()