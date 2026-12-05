#!/usr/bin/env python3

from pathlib import Path

from familybook.importer import Importer


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT_ROOT / "projects" / "example.ged"


def main():

    print()
    print("=" * 70)
    print("IMPORT INFORMATION")
    print("=" * 70)

    importer = Importer()

    with importer.open_source(SOURCE) as parser:

        info = importer.read_import_information(
            parser,
            SOURCE,
        )

    print()

    print(f"Original File      : {info.original_filename}")
    print(f"SHA256             : {info.source_hash}")
    print(f"GEDCOM Version     : {info.gedcom_version}")
    print(f"Character Encoding : {info.character_encoding}")
    print(f"Source Application : {info.source_application}")
    print(f"Persons            : {info.person_count}")
    print(f"Families           : {info.family_count}")
    print(f"Family Children    : {info.family_child_count}")

    print()
    print("Verification completed successfully.")
    print()


if __name__ == "__main__":
    main()