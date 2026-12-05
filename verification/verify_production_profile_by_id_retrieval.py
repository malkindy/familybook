#!/usr/bin/env python3

"""
Production Profile By ID Retrieval Verification.

Verifies complete Production Profile retrieval
through Operations and Persistence using the
persistent Production Profile ID.
"""

from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime, timezone

from familybook.db.contracts import (
    GetProductionProfileByIdRequest,
    ProductionProfileValue,
    ReplaceProductionProfileRequest,
)

from familybook.db.operations import (
    Operations,
)

from familybook.db.persistence import (
    Persistence,
)

from familybook.db.project_schema import (
    install_project_schema,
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
        "PRODUCTION PROFILE BY ID RETRIEVAL VERIFICATION"
    )

    separator()

    print()

    with TemporaryDirectory() as temp_directory:

        database_path = (
            Path(temp_directory)
            / "production-profile-by-id-test.fbk"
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

        timestamp = datetime(
            2026,
            9,
            5,
            8,
            0,
            tzinfo=timezone.utc,
        )

        request = ReplaceProductionProfileRequest(
            name="Verification Profile",
            description="Verification description",
            printer_name="Verification Printer",
            updated_at=timestamp,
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
                    code="MINIMUM_IMAGE_DPI",
                    property_group="IMAGE",
                    data_type="INTEGER",
                    unit="dpi",
                    value_integer=300,
                    updated_at=timestamp,
                ),
            ),
        )

        operations.execute(
            request
        )

        row = persistence._connection.execute(
            """
            SELECT production_profile_id
            FROM production_profile
            WHERE name = ?
            """,
            (
                "Verification Profile",
            ),
        ).fetchone()

        production_profile_id = row[0]

        pass_check(
            "Production Profile installed"
        )

        result = operations.execute(
            GetProductionProfileByIdRequest(
                production_profile_id=production_profile_id,
            )
        )

        assert (
            result.production_profile_id
            == production_profile_id
        )

        assert result.name == (
            "Verification Profile"
        )

        assert result.description == (
            "Verification description"
        )

        assert result.printer_name == (
            "Verification Printer"
        )

        assert len(result.values) == 2

        assert (
            result.values[0].code
            == "PDF_STANDARD"
        )

        assert (
            result.values[0].value_text
            == "PDF/X-4"
        )

        assert (
            result.values[1].code
            == "MINIMUM_IMAGE_DPI"
        )

        assert (
            result.values[1].value_integer
            == 300
        )

        pass_check(
            "Production Profile retrieved by ID"
        )

        pass_check(
            "Production Profile metadata preserved"
        )

        pass_check(
            "Complete Production value set preserved"
        )

        try:

            operations.execute(
                GetProductionProfileByIdRequest(
                    production_profile_id=999999,
                )
            )

        except ValueError:

            pass_check(
                "Missing Production Profile ID rejected"
            )

        else:

            raise AssertionError(
                "Missing Production Profile ID "
                "was not rejected"
            )

        operations.disconnect()

    print()

    separator()

    print(
        "[PASS] Production Profile By ID "
        "retrieval verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()