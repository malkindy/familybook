#!/usr/bin/env python3

"""
=============================================================
Family Book Layout Engine

Publication Harvester Verification

Verifies that the Publication Harvester correctly harvests
the publication model from the Family Book database.

=============================================================
"""

from pathlib import Path
import sqlite3

from familybook.layout.harvest.PublicationHarvester import (
    PublicationHarvester,
)


PROJECT_ROOT = Path(__file__).resolve().parent.parent

PROJECT_DATABASE = PROJECT_ROOT / "projects" / "demo.fbk"


def main():

    print(PROJECT_DATABASE)

    connection = sqlite3.connect(PROJECT_DATABASE)

    connection.row_factory = sqlite3.Row

    harvester = PublicationHarvester(connection)

    publication = harvester.harvest()

    print()

    print("=" * 60)
    print("Publication Harvester Verification")
    print("=" * 60)
    print()

    print(f"People   : {len(publication.people)}")
    print(f"Families : {len(publication.families)}")

    #
    # First person.
    #

    people = list(publication.people.values())

    first_person = people[0]

    print()

    print("First Person")
    print("------------")

    print(f"Publication ID : {first_person.publication_id}")
    print(f"GEDCOM ID      : {first_person.gedcom_id}")
    print(f"Name           : {first_person.display_name}")
    print(f"Sex            : {first_person.sex}")

    print()

    print("Birth")
    print("-----")

    print(f"Qualifier    : {first_person.birth_qualifier}")
    print(f"Calendar     : {first_person.birth_calendar}")
    print(f"Year         : {first_person.birth_year}")
    print(f"Month        : {first_person.birth_month}")
    print(f"Day          : {first_person.birth_day}")
    print(f"End Calendar : {first_person.birth_end_calendar}")
    print(f"End Year     : {first_person.birth_end_year}")
    print(f"End Month    : {first_person.birth_end_month}")
    print(f"End Day      : {first_person.birth_end_day}")

    print()

    print("Death")
    print("-----")

    print(f"Qualifier    : {first_person.death_qualifier}")
    print(f"Calendar     : {first_person.death_calendar}")
    print(f"Year         : {first_person.death_year}")
    print(f"Month        : {first_person.death_month}")
    print(f"Day          : {first_person.death_day}")
    print(f"End Calendar : {first_person.death_end_calendar}")
    print(f"End Year     : {first_person.death_end_year}")
    print(f"End Month    : {first_person.death_end_month}")
    print(f"End Day      : {first_person.death_end_day}")

    #
    # First family.
    #

    families = list(publication.families.values())

    first_family = families[0]

    print()

    print("First Family")
    print("------------")

    print(f"Publication ID : {first_family.publication_id}")

    print(
        f"Father ID      : "
        f"{first_family.father_person_id}"
    )

    print(
        f"Mother ID      : "
        f"{first_family.mother_person_id}"
    )

    print(
        f"Children       : "
        f"{len(first_family.child_person_ids)}"
    )

    print()

    connection.close()


if __name__ == "__main__":

    main()