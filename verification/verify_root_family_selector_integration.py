#!/usr/bin/env python3

"""
============================================================
Root Family Selector Integration Verification

Uses the real Publication graph to discover all
Branches, calculate generation depth, and select
the structural root Family of each Branch.

============================================================
"""

from pathlib import Path

from familybook.layout.engine import (
    LayoutEngine,
)

from familybook.layout.structure.branch_analyzer import (
    BranchAnalyzer,
)

from familybook.layout.structure.generation_depth_analyzer import (
    GenerationDepthAnalyzer,
)

from familybook.layout.structure.root_family_selector import (
    RootFamilySelector,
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

    branches = BranchAnalyzer().analyze(
        publication
    )

    depth_analyzer = (
        GenerationDepthAnalyzer()
    )

    root_selector = (
        RootFamilySelector()
    )

    print()
    print("=" * 60)
    print("Root Family Selector Integration Verification")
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

        depths = depth_analyzer.analyze(
            branch
        )

        root_family = root_selector.select(
            branch,
            depths,
        )

        root_depth = max(
            depths[
                person.publication_id
            ]
            for person in (
                root_family.father,
                root_family.mother,
            )
            if person is not None
        )

        print(
            f"Branch {number}"
        )

        print(
            f"  Persons       : "
            f"{len(branch.persons)}"
        )

        print(
            f"  Families      : "
            f"{len(branch.families)}"
        )

        print(
            f"  Maximum Depth : "
            f"{max(depths.values())}"
        )

        print(
            f"  Root Family   : "
            f"{root_family.publication_id}"
        )

        print(
            f"  Root Depth    : "
            f"{root_depth}"
        )

        print(
            f"  Father        : "
            f"{person_description(root_family.father)}"
        )

        print(
            f"  Mother        : "
            f"{person_description(root_family.mother)}"
        )

        print()

        assert (
            root_depth
            == max(depths.values())
        )

    print(
        "[PASS] A maximum-depth root Family "
        "was selected for every Branch."
    )

    operations.disconnect()


def person_description(
    person,
):

    if person is None:
        return "None"

    return (
        f"{person.publication_id} "
        f"{person.display_name}"
    )


if __name__ == "__main__":
    main()