#!/usr/bin/env python3

"""
Production Profile Retrieval Verification.

Verifies retrieval of one installed Production Profile
through the Operations/Persistence boundary.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.db.operations import (
    Operations,
)

from familybook.db.persistence import (
    Persistence,
)

from familybook.db.project_schema import (
    install_project_schema,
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


def main():

    separator()

    print(
        "PRODUCTION PROFILE RETRIEVAL VERIFICATION"
    )

    separator()

    print()

    with TemporaryDirectory() as temp_directory:

        database_path = (
            Path(temp_directory) /
            "production-retrieval-test.fbk"
        )

        persistence = Persistence()

        operations = Operations(
            persistence
        )

        operations.connect(
            database_path
        )

        install_project_schema(
            persistence._connection
        )

        pass_check(
            "Temporary project database created"
        )

        # ==================================================
        # Install Profile
        # ==================================================

        manager = ProductionManager(
            operations=operations,
        )

        profile = ProductionProfileDefinition(
            name="Retrieval Profile",
            description="Retrieval verification profile",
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

        manager.install_profile(
            profile
        )

        pass_check(
            "Production Profile installed"
        )

        # ==================================================
        # Retrieve Profile
        # ==================================================

        result = manager.get_profile(
            "Retrieval Profile"
        )

        assert result.success is True

        assert (
            result.production_profile_id
            is not None
        )

        assert result.name == (
            "Retrieval Profile"
        )

        assert result.description == (
            "Retrieval verification profile"
        )

        assert result.printer_name == (
            "Verification Printer"
        )

        assert result.created_at is not None
        assert result.updated_at is not None

        pass_check(
            "Production Profile metadata retrieved"
        )

        # ==================================================
        # Retrieved Value Set
        # ==================================================

        assert len(
            result.values
        ) == 4

        assert tuple(
            value.code
            for value in result.values
        ) == (
            "PDF_STANDARD",
            "BLEED_TOP",
            "MINIMUM_IMAGE_DPI",
            "HUMAN_APPROVAL_REQUIRED",
        )

        pass_check(
            "Complete Production value set retrieved"
        )

        # ==================================================
        # Typed Values
        # ==================================================

        pdf_standard = result.values[0]

        assert pdf_standard.value_text == (
            "PDF/X-4"
        )

        assert pdf_standard.value_boolean is None
        assert pdf_standard.value_integer is None
        assert pdf_standard.value_decimal is None

        bleed_top = result.values[1]

        assert bleed_top.value_decimal == 3.0
        assert bleed_top.value_boolean is None
        assert bleed_top.value_integer is None
        assert bleed_top.value_text is None

        minimum_image_dpi = result.values[2]

        assert minimum_image_dpi.value_integer == 300

        approval = result.values[3]

        assert approval.value_boolean is True

        pass_check(
            "Retrieved typed values preserved"
        )

        # ==================================================
        # Domain Reconstruction
        # ==================================================

        reconstructed_profile = (
            manager.to_definition(
                result
            )
        )

        assert reconstructed_profile.name == profile.name

        assert (
            reconstructed_profile.description
            == profile.description
        )

        assert (
            reconstructed_profile.printer_name
            == profile.printer_name
        )

        assert (
            reconstructed_profile.properties
            == profile.properties
        )

        pass_check(
            "Production Profile domain representation reconstructed"
        )

        # ==================================================
        # Timestamps
        # ==================================================

        for value in result.values:

            assert (
                value.updated_at
                == result.updated_at
            )

        pass_check(
            "Profile and value timestamps preserved"
        )

        # ==================================================
        # Missing Profile
        # ==================================================

        try:

            manager.get_profile(
                "Missing Profile"
            )

        except ValueError:

            pass_check(
                "Missing Production Profile rejected"
            )

        else:

            raise AssertionError(
                "Missing Production Profile "
                "was not rejected"
            )

        operations.disconnect()

    print()

    separator()

    print(
        "[PASS] Production Profile Retrieval "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()