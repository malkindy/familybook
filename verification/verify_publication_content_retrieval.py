#!/usr/bin/env python3

"""
Publication Content Retrieval Verification.

Verifies retrieval of persistent Publication
Content through Operations and Persistence.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.db.contracts import (
    GetPublicationContentRequest,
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
        "PUBLICATION CONTENT RETRIEVAL VERIFICATION"
    )

    separator()

    print()

    with TemporaryDirectory() as temp_directory:

        database_path = (
            Path(temp_directory)
            / "publication-content-test.fbk"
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
                "2026-09-05T09:00:00+00:00",
            ),
        )

        publication_id = cursor.lastrowid

        # ==================================================
        # Create Publication Content
        # ==================================================

        persistence._connection.execute(
            """
            INSERT INTO publication_content (
                publication_id,
                content_type,
                content_text,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                publication_id,
                "TITLE",
                "Family Book",
                "2026-09-05T10:00:00+00:00",
                "2026-09-05T10:00:00+00:00",
            ),
        )

        persistence._connection.execute(
            """
            INSERT INTO publication_content (
                publication_id,
                content_type,
                content_text,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                publication_id,
                "INTRODUCTION",
                "Verification introduction.",
                "2026-09-05T10:01:00+00:00",
                "2026-09-05T10:01:00+00:00",
            ),
        )

        persistence._connection.commit()

        pass_check(
            "Publication Content created"
        )

        # ==================================================
        # Retrieve Publication Content
        # ==================================================

        result = operations.execute(
            GetPublicationContentRequest(
                publication_id=publication_id,
            )
        )

        assert result.success is True

        assert (
            result.publication_id
            == publication_id
        )

        assert len(result.contents) == 2

        assert (
            result.contents[0].content_type
            == "TITLE"
        )

        assert (
            result.contents[0].content_text
            == "Family Book"
        )

        assert (
            result.contents[1].content_type
            == "INTRODUCTION"
        )

        assert (
            result.contents[1].content_text
            == "Verification introduction."
        )

        pass_check(
            "Complete Publication Content set retrieved"
        )

        pass_check(
            "Publication Content types preserved"
        )

        pass_check(
            "Publication Content text preserved"
        )

        # ==================================================
        # Publication With No Content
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
                "2026-09-05T11:00:00+00:00",
                "2026-09-05T11:00:00+00:00",
            ),
        )

        empty_publication_id = cursor.lastrowid

        persistence._connection.commit()

        empty_result = operations.execute(
            GetPublicationContentRequest(
                publication_id=empty_publication_id,
            )
        )

        assert empty_result.success is True
        assert empty_result.contents == ()

        pass_check(
            "Publication with no authored content returns empty set"
        )

        operations.disconnect()

    print()

    separator()

    print(
        "[PASS] Publication Content retrieval verification complete."
    )

    separator()

    print()


if __name__ == "__main__":

    main()