#!/usr/bin/env python3

"""
Family Book Verification

Verify GEDCOM Identifier Lookup

This utility verifies that GEDCOM identifiers
can be resolved to their corresponding database
identifiers.
"""

from pathlib import Path

from familybook.db.operations import Operations


def main() -> None:
    """
    Verify lookup operations.
    """

    database_file = Path(
        "projects/example.fbk"
    )

    operations = Operations(
        database_file,
    )

    print("=" * 70)
    print("Person Lookup")
    print("=" * 70)

    person_id = operations.person_id_for_gedcom(
        "@X9031@"
    )

    print(f"GEDCOM : @X9031@")
    print(f"Person : {person_id}")

    print()

    print("=" * 70)
    print("Family Lookup")
    print("=" * 70)

    family_id = operations.family_id_for_gedcom(
        "@X10744@"
    )

    print(f"GEDCOM : @X10744@")
    print(f"Family : {family_id}")


if __name__ == "__main__":
    main()