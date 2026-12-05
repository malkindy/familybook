#!/usr/bin/env python3

"""
Family Book Project Verification
"""

from pathlib import Path

from familybook.db.project import (
    Project,
    PROJECT_DIRECTORY,
)


PROJECT_NAME = "verify-project"


def remove_existing():

    database = (
        PROJECT_DIRECTORY /
        f"{PROJECT_NAME}.fbk"
    )

    if database.exists():
        database.unlink()


def main():

    print()
    print("--------------------------------")
    print("Project Component Verification")
    print("--------------------------------")

    remove_existing()

    project = Project()

    print("Creating project...")

    project.create_project(
        PROJECT_NAME
    )

    print("✓ Project created.")

    print("Closing project...")

    project.close_project()

    print("✓ Project closed.")

    print("Opening project...")

    project.open_project(
        PROJECT_NAME
    )

    print("✓ Project opened.")

    print("Closing project...")

    project.close_project()

    print("✓ Project closed.")

    print()

    print("Verification completed successfully.")


if __name__ == "__main__":
    main()