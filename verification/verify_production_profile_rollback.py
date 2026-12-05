#!/usr/bin/env python3

"""
Production Profile Rollback Verification.

Verifies that a failed Production Profile replacement
does not leave partially modified persistent state.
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

from familybook.db.contracts import (
    ProductionProfileValue,
    ReplaceProductionProfileRequest,
)

from datetime import datetime, timezone


def separator():

    print("=" * 70)


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


def profile_snapshot(
    operations: Operations,
    profile_name: str,
):

    connection = (
        operations._persistence._connection
    )

    profile_row = connection.execute(
        """
        SELECT
            production_profile_id,
            name,
            description,
            printer_name,
            created_at,
            updated_at
        FROM production_profile
        WHERE name = ?
        """,
        (
            profile_name,
        ),
    ).fetchone()

    assert profile_row is not None

    production_profile_id = (
        profile_row[0]
    )

    values = connection.execute(
        """
        SELECT
            code,
            property_group,
            data_type,
            unit,
            value_boolean,
            value_integer,
            value_decimal,
            value_text,
            updated_at
        FROM production_profile_value
        WHERE production_profile_id = ?
        ORDER BY code
        """,
        (
            production_profile_id,
        ),
    ).fetchall()

    return (
        profile_row,
        tuple(
            values
        ),
    )


def main():

    separator()

    print(
        "PRODUCTION PROFILE ROLLBACK VERIFICATION"
    )

    separator()

    print()

    with TemporaryDirectory() as temp_directory:

        database_path = (
            Path(temp_directory) /
            "production-rollback-test.fbk"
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
        # Install Valid Initial Profile
        # ==================================================

        timestamp = datetime.now(
            timezone.utc
        )

        initial_request = (
            ReplaceProductionProfileRequest(
                name="Rollback Profile",
                description="Initial valid profile",
                printer_name="Verification Printer",
                values=(
                    ProductionProfileValue(
                        code="PDF_STANDARD",
                        property_group="PDF",
                        data_type="ENUM",
                        unit=None,
                        value_text="PDF/X-4",
                        updated_at=timestamp,
                    ),
                    ProductionProfileValue(
                        code="BLEED_TOP",
                        property_group="BLEED",
                        data_type="DECIMAL",
                        unit="mm",
                        value_decimal=3.0,
                        updated_at=timestamp,
                    ),
                ),
                updated_at=timestamp,
            )
        )

        operations.execute(
            initial_request
        )

        original_snapshot = (
            profile_snapshot(
                operations,
                "Rollback Profile",
            )
        )

        pass_check(
            "Initial valid Production Profile installed"
        )

        # ==================================================
        # Prepare Invalid Replacement
        # ==================================================

        replacement_timestamp = datetime.now(
            timezone.utc
        )

        invalid_request = (
            ReplaceProductionProfileRequest(
                name="Rollback Profile",
                description="Invalid replacement",
                printer_name="Changed Printer",
                values=(
                    ProductionProfileValue(
                        code="BLEED_TOP",
                        property_group="BLEED",
                        data_type="DECIMAL",
                        unit="mm",
                        value_decimal=5.0,
                        updated_at=(
                            replacement_timestamp
                        ),
                    ),

                    # Deliberately invalid:
                    #
                    # BOOLEAN domain permits only 0 or 1.
                    #
                    ProductionProfileValue(
                        code="HUMAN_APPROVAL_REQUIRED",
                        property_group="APPROVAL",
                        data_type="BOOLEAN",
                        unit=None,
                        value_boolean=2,
                        updated_at=(
                            replacement_timestamp
                        ),
                    ),
                ),
                updated_at=(
                    replacement_timestamp
                ),
            )
        )

        # ==================================================
        # Replacement Must Fail
        # ==================================================

        try:

            operations.execute(
                invalid_request
            )

        except Exception:

            pass_check(
                "Invalid replacement failed"
            )

        else:

            raise AssertionError(
                "Invalid Production Profile "
                "replacement unexpectedly succeeded"
            )

        # ==================================================
        # Original State Must Survive
        # ==================================================

        surviving_snapshot = (
            profile_snapshot(
                operations,
                "Rollback Profile",
            )
        )

        assert (
            surviving_snapshot
            == original_snapshot
        )

        pass_check(
            "Original Production Profile preserved after rollback"
        )

        # ==================================================
        # Verify No Partial New Values
        # ==================================================

        connection = (
            operations._persistence._connection
        )

        invalid_value = connection.execute(
            """
            SELECT COUNT(*)
            FROM production_profile_value ppv
            JOIN production_profile pp
                ON pp.production_profile_id
                 = ppv.production_profile_id
            WHERE pp.name = ?
              AND ppv.code = ?
            """,
            (
                "Rollback Profile",
                "HUMAN_APPROVAL_REQUIRED",
            ),
        ).fetchone()[0]

        assert invalid_value == 0

        pass_check(
            "No partial replacement values persisted"
        )

        operations.disconnect()

    print()

    separator()

    print(
        "[PASS] Production Profile rollback "
        "verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()