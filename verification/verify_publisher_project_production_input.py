#!/usr/bin/env python3

"""
Publisher Project Production Input Verification.

Verifies that Project exposes the selected
Production Profile through the Production
boundary using its persistent database ID.
"""

from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime, timezone

from familybook.db.contracts import (
    ProductionProfileValue,
    ReplaceProductionProfileRequest,
)

from familybook.db.project import (
    Project,
)

from familybook.db.project_schema import (
    install_project_schema,
)


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


with TemporaryDirectory() as temp_directory:

    database_path = (
        Path(temp_directory)
        / "publisher-project-production-test.fbk"
    )

    project = Project()

    project._operations.connect(
        database_path
    )

    install_project_schema(
        project._operations._persistence._connection
    )

    timestamp = datetime(
        2026,
        9,
        5,
        8,
        0,
        tzinfo=timezone.utc,
    )

    project._operations.execute(
        ReplaceProductionProfileRequest(
            name="Publisher Verification Profile",
            description="Publisher verification",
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
            ),
        )
    )

    row = (
        project._operations
        ._persistence
        ._connection
        .execute(
            """
            SELECT production_profile_id
            FROM production_profile
            WHERE name = ?
            """,
            (
                "Publisher Verification Profile",
            ),
        )
        .fetchone()
    )

    production_profile_id = row[0]

    result = project.get_production_profile_by_id(
        production_profile_id
    )

    assert (
        result.production_profile_id
        == production_profile_id
    )

    assert result.name == (
        "Publisher Verification Profile"
    )

    assert len(result.values) == 1

    assert (
        result.values[0].code
        == "PDF_STANDARD"
    )

    assert (
        result.values[0].value_text
        == "PDF/X-4"
    )

    pass_check(
        "Project exposes Production Profile by persistent ID"
    )

    pass_check(
        "Production Profile values preserved"
    )

    project._operations.disconnect()