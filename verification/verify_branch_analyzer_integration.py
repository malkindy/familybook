#!/usr/bin/env python3

"""
============================================================
Branch Analyzer Integration Verification

Builds the real Publication Graph through the
public LayoutEngine interface, then verifies
BranchAnalyzer against that graph.

BranchAnalyzer itself performs no database access.

============================================================
"""

from pathlib import Path

from familybook.layout.engine import (
    LayoutEngine,
)

from familybook.layout.structure.branch_analyzer import (
    BranchAnalyzer,
)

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

    print(DATABASE)

    persistence = Persistence()

    operations = Operations(
        persistence
    )

    operations.connect(
        DATABASE
    )

    data = operations.execute(
        GetPublicationGraphDataRequest()
    )

    publication = LayoutEngine().build(
        data
    )

    #
    # Structural analysis operates only on
    # the completed Publication graph.
    #

    analyzer = BranchAnalyzer()

    branches = analyzer.analyze(
        publication
    )

    print()
    print("=" * 60)
    print("Branch Analyzer Integration Verification")
    print("=" * 60)
    print()

    print(
        f"Publication Persons  : "
        f"{len(publication.persons)}"
    )

    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Branches             : "
        f"{len(branches)}"
    )

    print()

    for number, branch in enumerate(
        branches,
        start=1,
    ):

        print(
            f"Branch {number}"
        )

        print(
            f"  Persons  : "
            f"{len(branch.persons)}"
        )

        print(
            f"  Families : "
            f"{len(branch.families)}"
        )

        print(
            f"  First Person : "
            f"{branch.persons[0].publication_id}"
        )

        print()

    total_persons = sum(
        len(branch.persons)
        for branch in branches
    )

    total_families = sum(
        len(branch.families)
        for branch in branches
    )

    print(
        f"Branch Person Total  : "
        f"{total_persons}"
    )

    print(
        f"Branch Family Total  : "
        f"{total_families}"
    )

    assert total_persons == len(
        publication.persons
    )

    assert total_families == len(
        publication.families
    )

    print()
    print(
        "[PASS] Branch analysis covers the "
        "complete real Publication graph."
    )

    operations.disconnect()


if __name__ == "__main__":
    main()