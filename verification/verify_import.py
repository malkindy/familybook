#!/usr/bin/env python3

"""
Family Book Import Verification

Official verification program for the
Family Book Import Subsystem.

Implemented milestones:

    FB-4000-M01  Project Creation
    FB-4000-M02  GEDCOM Import
    FB-4000-M03  Import Metadata
    FB-4000-M04  Person Import
    FB-4000-M05  Family Import
"""

from pathlib import Path
import sqlite3

from familybook.db.project import (
    Project,
    PROJECT_DIRECTORY,
)


# ============================================================================
# Configuration
# ============================================================================

PROJECT_NAME = "verify-import"

PROJECT_ROOT = Path(__file__).resolve().parent.parent

GEDCOM_SOURCE = (
    PROJECT_ROOT /
    "projects" /
    "example.ged"
)

EXPECTED_PERSONS = 124
EXPECTED_FAMILIES = 31
EXPECTED_CHILD_REFERENCES = 91


# ============================================================================
# Helpers
# ============================================================================

def separator() -> None:

    print("=" * 60)


def status(
    label: str,
    passed: bool,
) -> None:

    print(
        f"{label:<40}"
        f"{'PASS' if passed else 'FAIL'}"
    )


def remove_existing_database() -> None:

    database = (
        PROJECT_DIRECTORY /
        f"{PROJECT_NAME}.fbk"
    )

    if database.exists():
        database.unlink()


def scalar(
    connection: sqlite3.Connection,
    sql: str,
):

    cursor = connection.execute(sql)

    return cursor.fetchone()[0]


# ============================================================================
# Verification
# ============================================================================

def main() -> int:

    separator()
    print(
        "Family Book Import Verification"
    )
    separator()
    print()

    remove_existing_database()

    project = Project()

    #
    # FB-4000-M01
    #

    print(
        "FB-4000-M01  Project Creation"
    )

    project.create_project(
        PROJECT_NAME
    )

    status(
        "Project created",
        True,
    )

    print()

    #
    # FB-4000-M02
    #

    print(
        "FB-4000-M02  GEDCOM Import"
    )

    project.import_gedcom(
        GEDCOM_SOURCE
    )

    status(
        "GEDCOM imported",
        True,
    )

    print()

    project.close_project()

    database = (
        PROJECT_DIRECTORY /
        f"{PROJECT_NAME}.fbk"
    )

    connection = sqlite3.connect(
        database
    )

    #
    # FB-4000-M03
    #

    print(
        "FB-4000-M03  Import Metadata"
    )

    status(
        "Import records",
        scalar(
            connection,
            "SELECT COUNT(*) FROM import"
        ) == 1,
    )

    print()

    #
    # FB-4000-M04
    #

    print(
        "FB-4000-M04  Person Import"
    )

    person_count = scalar(
        connection,
        "SELECT COUNT(*) FROM person"
    )

    print(
        f"Persons imported : {person_count}"
    )

    status(
        "Person count",
        person_count == EXPECTED_PERSONS,
    )

    print()

    #
    # FB-4000-M05
    #

    print(
        "FB-4000-M05  Family Import"
    )

    family_count = scalar(
        connection,
        "SELECT COUNT(*) FROM family"
    )

    print(
        f"Families imported: {family_count}"
    )

    status(
        "Family count",
        family_count == EXPECTED_FAMILIES,
    )

    print()

    child_count = scalar(
        connection,
        "SELECT COUNT(*) FROM family_child"
    )

    print(f"Child references imported: {child_count}")

    status(
        "Child reference count",
        child_count == EXPECTED_CHILD_REFERENCES,
    )

    import_count = scalar(
        connection,
        "SELECT COUNT(*) FROM import"
    )

    connection.close()

    separator()

    if (
        person_count == EXPECTED_PERSONS
        and family_count == EXPECTED_FAMILIES
        and child_count == EXPECTED_CHILD_REFERENCES
        and import_count == 1
    ):

        print(
            "OVERALL RESULT".ljust(40),
            "PASS",
        )

    else:

        print(
            "OVERALL RESULT".ljust(40),
            "FAIL",
        )

    separator()

    return 0 if (
        person_count == EXPECTED_PERSONS
        and family_count == EXPECTED_FAMILIES
        and child_count == EXPECTED_CHILD_REFERENCES
        and import_count == 1
    ) else 1


if __name__ == "__main__":

    raise SystemExit(
        main()
    )