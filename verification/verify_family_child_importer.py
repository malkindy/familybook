#!/usr/bin/env python3

"""
Family Book Verification

Verify Family-Child Importer

This utility verifies that the importer correctly
extracts Family-Child relationships from a GEDCOM
file.

It does not access the database.
"""

from pathlib import Path

from familybook.importer.importer import Importer


def main() -> None:
    """
    Verify Family-Child extraction.
    """

    project_root = Path(__file__).resolve().parent.parent

    gedcom_file = (
    project_root
    / "projects"
    / "example.ged"
)
    if not gedcom_file.exists():

        raise FileNotFoundError(
            f"GEDCOM file not found: {gedcom_file}"
        )

    importer = Importer()

    with importer.open_source(
        gedcom_file,
    ) as parser:

        family_count = 0
        relationship_count = 0

        for family in importer.read_families(
            parser,
        ):

            family_count += 1

            children = importer.get_family_child_data(
                family,
            )

            if not children:
                continue

            print("=" * 70)
            print(
                f"Family   : {family.xref_id}"
            )
            print(
                f"Children : {len(children)}"
            )
            print("-" * 70)

            for child in children:

                relationship_count += 1

                print(
                    f"Order : {child.child_order}"
                )
                print(
                    f"Child : {child.gedcom_child_id}"
                )
                print()

        print("=" * 70)
        print("Verification Summary")
        print("=" * 70)
        print(
            f"Families examined      : {family_count}"
        )
        print(
            f"Relationships imported : {relationship_count}"
        )


if __name__ == "__main__":
    main()