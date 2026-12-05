#!/usr/bin/env python3

"""
============================================================
Publication Graph Data Retrieval Verification

Verifies the new controlled database retrieval path:

    Operations
        ↓
    Persistence
        ↓
    GetPublicationGraphDataRequest

No Layout subsystem code is used here.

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

        result = operations.execute(
            GetPublicationGraphDataRequest()
        )

        print()
        print("=" * 60)
        print("Publication Graph Data Verification")
        print("=" * 60)
        print()

        print(
            f"Persons         : "
            f"{len(result.persons)}"
        )

        print(
            f"Families        : "
            f"{len(result.families)}"
        )

        print(
            f"Family Children : "
            f"{len(result.family_children)}"
        )

        assert len(result.persons) == 124
        assert len(result.families) == 31

        assert result.persons
        assert result.families

        print()
        print(
            "[PASS] Publication graph data "
            "retrieved through Operations/Persistence."
        )

    finally:

        operations.disconnect()


if __name__ == "__main__":
    main()