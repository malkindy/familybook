#!/usr/bin/env python3

"""
Production Profile Persistence Verification.

Verifies installation and replacement of Production
Profiles through the approved Operations/Persistence
boundary using a temporary Family Book database.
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


def profile_value(
    operations: Operations,
    profile_name: str,
    code: str,
):

    cursor = operations._persistence._connection.execute(
        """
        SELECT
            ppv.value_boolean,
            ppv.value_integer,
            ppv.value_decimal,
            ppv.value_text
        FROM production_profile_value ppv
        JOIN production_profile pp
            ON pp.production_profile_id
             = ppv.production_profile_id
        WHERE pp.name = ?
          AND ppv.code = ?
        """,
        (
            profile_name,
            code,
        ),
    )

    return cursor.fetchone()


def profile_value_count(
    operations: Operations,
    profile_name: str,
) -> int:

    cursor = operations._persistence._connection.execute(
        """
        SELECT COUNT(*)
        FROM production_profile_value ppv
        JOIN production_profile pp
            ON pp.production_profile_id
             = ppv.production_profile_id
        WHERE pp.name = ?
        """,
        (
            profile_name,
        ),
    )

    return cursor.fetchone()[0]


def profile_count(
    operations: Operations,
) -> int:

    cursor = operations._persistence._connection.execute(
        """
        SELECT COUNT(*)
        FROM production_profile
        """
    )

    return cursor.fetchone()[0]


def main():

    separator()

    print(
        "PRODUCTION PROFILE PERSISTENCE VERIFICATION"
    )

    separator()

    print()

    with TemporaryDirectory() as temp_directory:

        database_path = (
            Path(temp_directory) /
            "production-profile-test.fbk"
        )

        # ==================================================
        # Database Setup
        # ==================================================

        persistence = Persistence()

        operations = Operations(
            persistence
        )

        operations.connect(
            database_path
        )

        install_project_schema(
            operations._persistence._connection
        )

        pass_check(
            "Temporary project database created"
        )

        manager = ProductionManager(
            operations=operations,
        )

        # ==================================================
        # Install First Profile
        # ==================================================

        profile_a = ProductionProfileDefinition(
            name="Verification Printer",
            description="Initial profile",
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
            ),
        )

        manager.install_profile(
            profile_a
        )

        assert profile_count(
            operations
        ) == 1

        assert profile_value_count(
            operations,
            "Verification Printer",
        ) == 3

        pass_check(
            "New Production Profile installed"
        )

        # ==================================================
        # Verify Initial Values
        # ==================================================

        pdf_standard = profile_value(
            operations,
            "Verification Printer",
            "PDF_STANDARD",
        )

        assert pdf_standard == (
            None,
            None,
            None,
            "PDF/X-4",
        )

        minimum_image_dpi = profile_value(
            operations,
            "Verification Printer",
            "MINIMUM_IMAGE_DPI",
        )

        assert minimum_image_dpi == (
            None,
            300,
            None,
            None,
        )

        pass_check(
            "Initial Production Profile values persisted"
        )

        # ==================================================
        # Install Unrelated Profile
        # ==================================================

        profile_b = ProductionProfileDefinition(
            name="Development",
            description="Development profile",
            printer_name=None,
            properties=(
                ProductionPropertyRecord(
                    code="HUMAN_APPROVAL_REQUIRED",
                    property_group="APPROVAL",
                    data_type="BOOLEAN",
                    unit=None,
                    value=False,
                ),
            ),
        )

        manager.install_profile(
            profile_b
        )

        assert profile_count(
            operations
        ) == 2

        assert profile_value_count(
            operations,
            "Development",
        ) == 1

        pass_check(
            "Second Production Profile installed"
        )

        # ==================================================
        # Replace First Profile
        # ==================================================

        revised_profile_a = ProductionProfileDefinition(
            name="Verification Printer",
            description="Revised profile",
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
                    value=5.0,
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
            revised_profile_a
        )

        assert profile_count(
            operations
        ) == 2

        pass_check(
            "Existing Production Profile replaced without duplication"
        )

        # ==================================================
        # Verify Replacement
        # ==================================================

        assert profile_value_count(
            operations,
            "Verification Printer",
        ) == 3

        bleed_top = profile_value(
            operations,
            "Verification Printer",
            "BLEED_TOP",
        )

        assert bleed_top == (
            None,
            None,
            5.0,
            None,
        )

        removed_value = profile_value(
            operations,
            "Verification Printer",
            "MINIMUM_IMAGE_DPI",
        )

        assert removed_value is None

        human_approval = profile_value(
            operations,
            "Verification Printer",
            "HUMAN_APPROVAL_REQUIRED",
        )

        assert human_approval == (
            1,
            None,
            None,
            None,
        )

        pass_check(
            "Revised value set completely replaced old values"
        )

        # ==================================================
        # Verify Unrelated Profile
        # ==================================================

        assert profile_value_count(
            operations,
            "Development",
        ) == 1

        development_approval = profile_value(
            operations,
            "Development",
            "HUMAN_APPROVAL_REQUIRED",
        )

        assert development_approval == (
            0,
            None,
            None,
            None,
        )

        pass_check(
            "Unrelated Production Profile unchanged"
        )

        # ==================================================
        # Cleanup
        # ==================================================

        operations.disconnect()

    print()

    separator()

    print(
        "[PASS] Production Profile Persistence "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()