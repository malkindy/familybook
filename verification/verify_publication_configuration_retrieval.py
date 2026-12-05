#!/usr/bin/env python3

"""
Publication Configuration Retrieval Verification.

Verifies retrieval of persistent Publication
configuration through Operations and Persistence.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.db.contracts import (
    GetPublicationConfigurationRequest,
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
        "PUBLICATION CONFIGURATION RETRIEVAL VERIFICATION"
    )

    separator()

    print()

    with TemporaryDirectory() as temp_directory:

        database_path = (
            Path(temp_directory)
            / "publication-configuration-test.fbk"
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
        # Create Production Profile
        # ==================================================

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

        # ==================================================
        # Create Publication
        # ==================================================

        cursor = persistence._connection.execute(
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
                "2026-09-05T09:00:00+00:00",
                "2026-09-05T10:00:00+00:00",
            ),
        )

        publication_id = cursor.lastrowid

        persistence._connection.commit()

        pass_check(
            "Publication configuration created"
        )

        # ==================================================
        # Retrieve Publication Configuration
        # ==================================================

        result = operations.execute(
            GetPublicationConfigurationRequest(
                publication_id=publication_id,
            )
        )

        assert result.success is True

        assert (
            result.publication_id
            == publication_id
        )

        assert (
            result.production_profile_id
            == production_profile_id
        )

        assert result.created_at == (
            "2026-09-05T09:00:00+00:00"
        )

        assert result.updated_at == (
            "2026-09-05T10:00:00+00:00"
        )

        pass_check(
            "Publication configuration retrieved"
        )

        pass_check(
            "Production Profile association preserved"
        )

        pass_check(
            "Publication timestamps preserved"
        )

        # ==================================================
        # Missing Publication
        # ==================================================

        try:

            operations.execute(
                GetPublicationConfigurationRequest(
                    publication_id=999999,
                )
            )

        except ValueError:

            pass_check(
                "Missing Publication configuration rejected"
            )

        else:

            raise AssertionError(
                "Missing Publication configuration "
                "was not rejected"
            )

        operations.disconnect()

    print()

    separator()

    print(
        "[PASS] Publication Configuration "
        "retrieval verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()