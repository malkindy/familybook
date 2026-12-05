#!/usr/bin/env python3

from pathlib import Path

from familybook.importer import Importer


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT_ROOT / "projects" / "example.ged"


def main():

    print()
    print("=" * 70)
    print("PERSON IDENTITY")
    print("=" * 70)
    print()

    importer = Importer()

    with importer.open_source(SOURCE) as parser:

        persons = importer.read_persons(parser)

    print(f"Persons discovered : {len(persons)}")
    print()

    first = persons[0]

    imported = importer.get_person_data(first)

    gedcom_id = imported.gedcom_id
    name = imported.name_original
    sex = imported.sex

    print(f"GEDCOM ID : {gedcom_id}")
    print(f"Name      : {name}")
    print(f"Sex       : {sex}")

    assert isinstance(gedcom_id, str)
    assert gedcom_id.startswith("@")
    assert gedcom_id.endswith("@")

    print()
    print("PASS")
    print()


if __name__ == "__main__":
    main()