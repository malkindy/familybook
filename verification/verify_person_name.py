from pathlib import Path

from familybook.importer import Importer

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT_ROOT / "projects" / "example.ged"


def main():

    importer = Importer()

    with importer.open_source(SOURCE) as parser:
        persons = importer.read_persons(parser)

    imported = importer.get_person_data(persons[0])

    print()
    print("======================================================================")
    print("PERSON NAME")
    print("======================================================================")
    print()

    print("GEDCOM ID :", imported.gedcom_id)
    print("Original  :", imported.name_original)
    print("Given     :", imported.given_name)
    print("Surname   :", imported.surname)
    print()

    print("PASS")


if __name__ == "__main__":
    main()