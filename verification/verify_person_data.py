#!/usr/bin/env python3

from pathlib import Path

from familybook.importer import Importer

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT_ROOT / "projects" / "example.ged"


def main():

    print()
    print("=" * 70)
    print("PERSON DATA")
    print("=" * 70)
    print()

    importer = Importer()

    with importer.open_source(SOURCE) as parser:
        person = importer.read_persons(parser)[0]

    data = importer.get_person_data(person)

    print(f"GEDCOM ID      : {data.gedcom_id}")
    print(f"Original Name  : {data.name_original}")
    print(f"Sex            : {data.sex}")

    assert data.gedcom_id.startswith("@")
    assert data.gedcom_id.endswith("@")
    assert data.name_original
    assert data.sex in ("M", "F", None)

    print()
    print("PASS")
    print()


if __name__ == "__main__":
    main()