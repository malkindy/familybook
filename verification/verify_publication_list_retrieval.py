#!/usr/bin/env python3

"""
Publication List Retrieval Verification.

Verifies retrieval of all persistent Publications
through Operations and Persistence.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.db.contracts import (
    ListPublicationsRequest,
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
        "PUBLICATION LIST RETRIEVAL VERIFICATION"
    )

    separator()

    print()

    with TemporaryDirectory() as temp_directory:

        database_path = (
            Path(temp_directory)
            / "publication-list-test.fbk"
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

        cursor = persistence._connection.execute(
            """
            INSERT INTO production_profile (
                name,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?)
            """,
            (
                "Verification Production Profile",
                "2026-09-05T08:00:00+00:00",
                "2026-09-05T08:00:00+00:00",
            ),
        )

        production_profile_id = cursor.lastrowid

        for created_at in (
            "2026-09-05T09:00:00+00:00",
            "2026-09-05T10:00:00+00:00",
        ):

            persistence._connection.execute(
                """
                INSERT INTO publication (
                    production_profile_id,
                    created_at,
                    updated_at
                )
                VALUES (?, ?, ?)
                """,
                (
                    production_profile_id,
                    created_at,
                    created_at,
                ),
            )

        persistence._connection.commit()

        pass_check(
            "Publications created"
        )

        result = operations.execute(
            ListPublicationsRequest()
        )

        assert result.success is True
        assert len(result.publications) == 2

        assert (
            result.publications[0].publication_id
            < result.publications[1].publication_id
        )

        assert all(
            item.production_profile_id
            == production_profile_id
            for item in result.publications
        )

        pass_check(
            "All Publications retrieved"
        )

        pass_check(
            "Publication order preserved"
        )

        pass_check(
            "Production Profile associations preserved"
        )

        operations.disconnect()

    print()

    separator()

    print(
        "[PASS] Publication List retrieval verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()