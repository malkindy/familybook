"""
Project Schema Component Verification
"""

import sqlite3

from familybook.db.exceptions import (
    InvalidProjectError,
)

from familybook.db.project_schema import (
    PROJECT_SCHEMA_TABLES,
    get_project_schema_path,
    install_project_schema,
    verify_project_schema,
)


def verify_schema_location() -> None:
    """
    Verify that the Family Book schema file exists.
    """

    print("Locating schema...")

    schema_path = get_project_schema_path()

    print(f"Schema path : {schema_path}")

    if not schema_path.exists():

        raise RuntimeError(
            "Schema file not found."
        )

    if not schema_path.is_file():

        raise RuntimeError(
            "Schema path is not a file."
        )

    print("✓ Schema file found")
    print()


def verify_schema_installation(
    connection: sqlite3.Connection
) -> None:
    """
    Verify schema installation.
    """

    print("Installing schema...")

    install_project_schema(
        connection
    )

    print("✓ Schema installed")
    print()


def verify_schema_validation(
    connection: sqlite3.Connection
) -> None:
    """
    Verify schema validation.
    """

    print("Verifying schema...")

    try:

        verify_project_schema(
            connection
        )

    except InvalidProjectError:

        raise RuntimeError(
            "Schema verification failed."
        )

    print("✓ Schema verified")
    print()


def verify_schema_tables(
    connection: sqlite3.Connection
) -> None:
    """
    Verify that all expected tables exist.
    """

    print("Verifying installed tables...")

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        """
    )

    database_tables = {

        row[0]

        for row in cursor.fetchall()

        if not row[0].startswith(
            "sqlite_"
        )
    }

    if database_tables != PROJECT_SCHEMA_TABLES:

        raise RuntimeError(
            "Installed tables do not match the expected schema."
        )

    for table_name in sorted(
        database_tables
    ):

        print(
            f"✓ {table_name}"
        )

    print()


def main():

    print("--------------------------------")
    print("Project Schema Verification")
    print("--------------------------------")

    verify_schema_location()

    connection = sqlite3.connect(
        ":memory:"
    )

    try:

        verify_schema_installation(
            connection
        )

        verify_schema_validation(
            connection
        )

        verify_schema_tables(
            connection
        )

    finally:

        connection.close()

        print(
            "✓ Database connection closed"
        )

        print()

    print("PASS")


if __name__ == "__main__":
    main()