#!/usr/bin/env python3

"""
============================================================
Publication Builder From Data Verification

Verifies that PublicationBuilder can construct the
same Publication Graph from normalized persistence
data without executing SQL itself.

============================================================
"""

from pathlib import Path

from familybook.db.contracts import (
    GetPublicationGraphDataRequest,
)

from familybook.db.operations import (
    Operations,
)

from familybook.db.persistence import (
    Persistence,
)

from familybook.layout.publication.builder import (
    PublicationBuilder,
)


BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE = (
    BASE_DIR
    / "projects"
    / "demo.fbk"
)


def main():

    persistence = Persistence()

    operations = Operations(
        persistence
    )

    operations.connect(
        DATABASE
    )

    try:

        data = operations.execute(
            GetPublicationGraphDataRequest()
        )

        builder = PublicationBuilder(
            None
        )

        publication = builder.build_from_data(
            data
        )

        print()
        print("=" * 60)
        print("Publication Builder From Data Verification")
        print("=" * 60)
        print()

        print(
            f"Persons  : "
            f"{len(publication.persons)}"
        )

        print(
            f"Families : "
            f"{len(publication.families)}"
        )

        child_count = sum(
            len(family.children)
            for family
            in publication.families.values()
        )

        print(
            f"Children : "
            f"{child_count}"
        )

        assert len(
            publication.persons
        ) == 124

        assert len(
            publication.families
        ) == 31

        assert child_count == 2446

        print()
        print(
            "[PASS] Publication Graph built "
            "successfully from normalized "
            "persistence data."
        )

    finally:

        operations.disconnect()


if __name__ == "__main__":
    main()