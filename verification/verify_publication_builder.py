#!/usr/bin/env python3

"""
============================================================
Publication Builder Verification

Verifies that the Publication Builder constructs the
Publication Graph.

Milestone M01
-------------
Verify person construction.

============================================================
"""

import sqlite3
from pathlib import Path

from familybook.layout.publication.builder import (
    PublicationBuilder,
)


BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE = BASE_DIR / "projects" / "demo.fbk"


def main():

    print(DATABASE)

    connection = sqlite3.connect(DATABASE)

    connection.row_factory = sqlite3.Row

    builder = PublicationBuilder(connection)

    publication = builder.build()

    print()
    print("=" * 60)
    print("Publication Builder Verification")
    print("=" * 60)
    print()

    print(
        f"Persons : {len(publication.persons)}"
    )
    print(
        f"Families : {len(publication.families)}"
    )
    #
    # First Person
    #

    first_person = publication.persons["P-000001"]

    print()
    print("First Person")
    print("------------")

    print(
        f"Publication ID : "
        f"{first_person.publication_id}"
    )

    print(
        f"GEDCOM ID      : "
        f"{first_person.gedcom_id}"
    )

    print(
        f"Name           : "
        f"{first_person.display_name}"
    )

    print(
        f"Sex            : "
        f"{first_person.sex}"
    )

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
    # First Family
    #

    first_family = publication.families["F-000001"]

    print()
    print("First Family")
    print("------------")

    print(
        f"Publication ID : "
        f"{first_family.publication_id}"
    )

    print(
        f"Father : "
        f"{first_family.father.publication_id}"
    )

    print(
        f"Mother : "
        f"{first_family.mother.publication_id}"
    )
    
    print(
        f"Children : "
        f"{len(first_family.children)}"
    )

    first_child = first_family.children[0]

    print()
    print("First Child")
    print("-----------")

    print(
        f"Publication ID : "
        f"{first_child.publication_id}"
    )

    print(
        f"Parent Family : "
        f"{first_child.parent_family.publication_id}"
    )
    
    print()
    print("Father Spouse Families")
    print("----------------------")

    print(
        len(first_family.father.spouse_families)
    )
    
    print()
    print("Mother Spouse Families")
    print("----------------------")

    print(
    len(first_family.mother.spouse_families)
    )
    
    connection.close()


if __name__ == "__main__":
    main()