#!/usr/bin/env python3

"""
Family Book Verification

FB-4000-M04 Acceptance Verification

Verifies the complete Family Child import
workflow.

Workflow

    Create new database

    Install schema

    Import GEDCOM

    Verify database counts
"""

from pathlib import Path
import sqlite3

from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.importer.import_service import ImportService


PROJECT_ROOT = Path(__file__).resolve().parent.parent

GEDCOM_FILE = (
    PROJECT_ROOT
    / "projects"
    / "example.ged"
)

DATABASE_FILE = (
    PROJECT_ROOT
    / "projects"
    / "example-test.fbk"
)


def count_table(
    connection: sqlite3.Connection,
    table: str,
) -> int:

    cursor = connection.execute(
        f"SELECT COUNT(*) FROM {table}"
    )

    return cursor.fetchone()[0]


def main() -> None:

    print("=" * 70)
    print("FB-4000-M04 Acceptance Verification")
    print("=" * 70)

    #
    # Remove previous database.
    #

    if DATABASE_FILE.exists():

        DATABASE_FILE.unlink()

        print("[PASS] Removed previous database")

    else:

        print("[PASS] No previous database")

    #
    # Create Operations.
    #

    persistence = Persistence()

    operations = Operations(
        persistence,
    )

    operations.connect(
        DATABASE_FILE,
    )

    print("[PASS] Connected")
    print(f"Database : {DATABASE_FILE.resolve()}")
    print(f"Exists   : {DATABASE_FILE.exists()}")
    print(f"Size     : {DATABASE_FILE.stat().st_size} bytes")

    operations.install_schema()

    print("[PASS] Installed schema")

    operations.verify_schema()

    print("[PASS] Verified schema")

    #
    # Import.
    #

    service = ImportService(
        operations,
    )

    print()

    print("Importing GEDCOM...")

    service.import_gedcom(
        GEDCOM_FILE,
    )

    print("[PASS] Import complete")

    operations.disconnect()

    #
    # Verify counts.
    #

    connection = sqlite3.connect(
        DATABASE_FILE,
    )

    person_count = count_table(
        connection,
        "person",
    )

    family_count = count_table(
        connection,
        "family",
    )

    family_child_count = count_table(
        connection,
        "family_child",
    )

    connection.close()

    print()

    print("=" * 70)
    print("Database")
    print("=" * 70)

    print(f"Persons              : {person_count}")
    print(f"Families             : {family_count}")
    print(f"Family Relationships : {family_child_count}")

    print()

    print("=" * 70)
    print("ACCEPTANCE TEST COMPLETE")
    print("=" * 70)


if __name__ == "__main__":

    main()