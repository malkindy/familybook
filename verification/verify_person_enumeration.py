#!/usr/bin/env python3

from pathlib import Path

from familybook.importer import Importer


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT_ROOT / "projects" / "example.ged"


def main():

    print()
    print("=" * 70)
    print("PERSON ENUMERATION")
    print("=" * 70)
    print()

    importer = Importer()

    print("Opening GEDCOM...")

    with importer.open_source(SOURCE) as parser:

        print("Reading persons...")

        persons = importer.read_persons(parser)

    print()
    print(f"Persons discovered : {len(persons)}")
    print()

    assert len(persons) == 124

    print("PASS")
    print()


if __name__ == "__main__":
    main()