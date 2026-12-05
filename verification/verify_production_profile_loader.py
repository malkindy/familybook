#!/usr/bin/env python3

"""
Production Profile Loader Verification.

Verifies YAML loading, controlled property resolution,
typed value conversion, and rejection of invalid
Production Profile Definitions.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.production.loader import (
    ProductionProfileLoader,
)


def separator():

    print("=" * 70)


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


def write_file(
    path: Path,
    content: str,
) -> None:

    path.write_text(
        content,
        encoding="utf-8",
    )


def main():

    separator()

    print(
        "PRODUCTION PROFILE LOADER VERIFICATION"
    )

    separator()

    print()

    loader = ProductionProfileLoader()

    with TemporaryDirectory() as temp_directory:

        temp_path = Path(
            temp_directory
        )

        # ==================================================
        # Valid Profile
        # ==================================================

        valid_path = (
            temp_path /
            "valid-profile.yaml"
        )

        write_file(
            valid_path,
            """
profile:
  name: Verification Profile
  description: Loader verification profile
  printer_name: Verification Printer

properties:
  PDF_STANDARD: PDF/X-4
  FINISHED_WIDTH: 297
  FINISHED_HEIGHT: 210
  MIXED_ORIENTATION_ALLOWED: true
  BLEED_TOP: 3
  BLEED_RIGHT: 3.0
  BLEED_BOTTOM: 3
  BLEED_LEFT: 3
  MINIMUM_IMAGE_DPI: 300
  HUMAN_APPROVAL_REQUIRED: false
""".strip(),
        )

        profile = (
            loader.load_definition(
                valid_path
            )
        )

        assert profile.name == (
            "Verification Profile"
        )

        assert profile.description == (
            "Loader verification profile"
        )

        assert profile.printer_name == (
            "Verification Printer"
        )

        assert len(
            profile.properties
        ) == 10

        pass_check(
            "Valid YAML profile loaded"
        )

        # ==================================================
        # Property Resolution
        # ==================================================

        properties = {
            property_record.code:
                property_record
            for property_record
            in profile.properties
        }

        pdf_standard = (
            properties[
                "PDF_STANDARD"
            ]
        )

        assert (
            pdf_standard.property_group
            == "PDF"
        )

        assert (
            pdf_standard.data_type
            == "ENUM"
        )

        assert (
            pdf_standard.unit
            is None
        )

        assert (
            pdf_standard.value
            == "PDF/X-4"
        )

        pass_check(
            "Property catalog resolution"
        )

        # ==================================================
        # Typed Values
        # ==================================================

        assert (
            properties[
                "FINISHED_WIDTH"
            ].value
            == 297.0
        )

        assert isinstance(
            properties[
                "FINISHED_WIDTH"
            ].value,
            float,
        )

        assert (
            properties[
                "MINIMUM_IMAGE_DPI"
            ].value
            == 300
        )

        assert isinstance(
            properties[
                "MINIMUM_IMAGE_DPI"
            ].value,
            int,
        )

        assert (
            properties[
                "MIXED_ORIENTATION_ALLOWED"
            ].value
            is True
        )

        assert (
            properties[
                "HUMAN_APPROVAL_REQUIRED"
            ].value
            is False
        )

        pass_check(
            "Controlled value types converted"
        )

        # ==================================================
        # Property Order
        # ==================================================

        assert tuple(
            property_record.code
            for property_record
            in profile.properties
        ) == (
            "PDF_STANDARD",
            "FINISHED_WIDTH",
            "FINISHED_HEIGHT",
            "MIXED_ORIENTATION_ALLOWED",
            "BLEED_TOP",
            "BLEED_RIGHT",
            "BLEED_BOTTOM",
            "BLEED_LEFT",
            "MINIMUM_IMAGE_DPI",
            "HUMAN_APPROVAL_REQUIRED",
        )

        pass_check(
            "YAML property order preserved"
        )

        # ==================================================
        # Unknown Property
        # ==================================================

        unknown_path = (
            temp_path /
            "unknown-property.yaml"
        )

        write_file(
            unknown_path,
            """
profile:
  name: Invalid Profile

properties:
  UNKNOWN_PROPERTY: 123
""".strip(),
        )

        try:

            loader.load_definition(
                unknown_path
            )

        except KeyError:

            pass_check(
                "Unknown property rejected"
            )

        else:

            raise AssertionError(
                "Unknown Production property "
                "was not rejected"
            )

        # ==================================================
        # Wrong Value Type
        # ==================================================

        invalid_type_path = (
            temp_path /
            "invalid-type.yaml"
        )

        write_file(
            invalid_type_path,
            """
profile:
  name: Invalid Type Profile

properties:
  MINIMUM_IMAGE_DPI: "three hundred"
""".strip(),
        )

        try:

            loader.load_definition(
                invalid_type_path
            )

        except ValueError:

            pass_check(
                "Invalid property type rejected"
            )

        else:

            raise AssertionError(
                "Invalid Production property "
                "value type was not rejected"
            )

        # ==================================================
        # Missing Profile Name
        # ==================================================

        missing_name_path = (
            temp_path /
            "missing-name.yaml"
        )

        write_file(
            missing_name_path,
            """
profile:
  description: Missing name

properties:
  PDF_STANDARD: PDF/X-4
""".strip(),
        )

        try:

            loader.load_definition(
                missing_name_path
            )

        except ValueError:

            pass_check(
                "Missing profile name rejected"
            )

        else:

            raise AssertionError(
                "Profile without name "
                "was not rejected"
            )

    # ======================================================
    # Result
    # ======================================================

    print()

    separator()

    print(
        "[PASS] Production Profile Loader "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()