from pathlib import Path

from familybook.importer import Importer

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT_ROOT / "projects" / "example.ged"

def main():

    importer = Importer()

    with importer.open_source(SOURCE) as parser:
        persons = importer.read_persons(parser)

    for person in persons:

        imported = importer.get_person_data(person)

        if imported.birth_year is not None:

            print()
            print("GEDCOM ID :", imported.gedcom_id)
            print("Name      :", imported.name_original)
            print()
            print("Qualifier :", imported.birth_date_qualifier)
            print("Calendar  :", imported.birth_calendar)
            print("Year      :", imported.birth_year)
            print("Month     :", imported.birth_month)
            print("Day       :", imported.birth_day)
            print("Original  :", imported.birth_date_original)
            print()
            print("PASS")
            return

    raise RuntimeError("No birth date found.")
    

if __name__ == "__main__":
    main()