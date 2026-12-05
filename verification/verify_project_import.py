#!/usr/bin/env python3

"""
Family Book Project Import Verification

Verifies the complete import pipeline.

Project
    ↓
ImportService
    ↓
Importer
    ↓
RegisterImportRequest
    ↓
Operations
    ↓
Persistence
    ↓
SQLite
"""

from pathlib import Path
import sqlite3

from familybook.db.project import (
    Project,
    PROJECT_DIRECTORY,
)

PROJECT_NAME = "verify-import"

APPLICATION_ROOT = Path(__file__).resolve().parents[1]

GEDCOM_FILE = (
    APPLICATION_ROOT
    / "projects"
    / "example.ged"
)


def remove_existing_project() -> None:

    database = (
        PROJECT_DIRECTORY
        / f"{PROJECT_NAME}.fbk"
    )

    if database.exists():
        database.unlink()


def verify_database() -> None:

    database = (
        PROJECT_DIRECTORY
        / f"{PROJECT_NAME}.fbk"
    )

    connection = sqlite3.connect(
        database
    )

    cursor = connection.execute(
        """
        SELECT

            original_filename,
            source_hash,
            gedcom_version,
            character_encoding,
            source_application,
            person_count,
            family_count,
            family_child_count

        FROM import
        """
    )

    rows = cursor.fetchall()

    print()
    print("--------------------------------")
    print("Database Verification")
    print("--------------------------------")

    if len(rows) != 1:

        raise RuntimeError(
            f"Expected 1 import record, found {len(rows)}."
        )

    row = rows[0]

    print(f"Original File : {row[0]}")
    print(f"SHA256        : {row[1]}")
    print(f"GEDCOM        : {row[2]}")
    print(f"Encoding      : {row[3]}")
    print(f"Source        : {row[4]}")
    print(f"Persons       : {row[5]}")
    print(f"Families      : {row[6]}")
    print(f"Children      : {row[7]}")

    connection.close()


def main() -> None:

    print()
    print("--------------------------------")
    print("Project Import Verification")
    print("--------------------------------")

    remove_existing_project()

    project = Project()

    print("Creating project...")

    project.create_project(
        PROJECT_NAME
    )

    print("✓ Project created.")

    print()

    print("Importing GEDCOM...")

    project.import_gedcom(
        GEDCOM_FILE
    )

    print("✓ Import completed.")

    verify_database()

    project.close_project()

    print()
    print("Verification completed successfully.")


if __name__ == "__main__":
    main()