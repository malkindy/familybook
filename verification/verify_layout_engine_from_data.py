#!/usr/bin/env python3

"""
============================================================
Layout Engine From Data Verification

Verifies the complete Layout pipeline using the
controlled Operations/Persistence retrieval path.

No direct SQL connection is supplied to LayoutEngine.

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

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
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

        publication = LayoutEngine().build(
            data
        )
        branches = BranchAnalyzer().analyze(
            publication
        )

        depth_analyzer = GenerationDepthAnalyzer()
        root_selector = RootFamilySelector()
        traversal = GenerationTraversal()

        print()
        print("=" * 60)
        print("Layout Engine From Data Verification")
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

        print(
            f"Branches : "
            f"{len(branches)}"
        )

        print()

        assert len(
            publication.persons
        ) == 124

        assert len(
            publication.families
        ) == 31

        assert len(
            branches
        ) == 2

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

            index = traversal.traverse(
                branch,
                root_family,
            )

            print(
                f"Branch {number}"
            )

            print(
                f"  Persons             : "
                f"{len(branch.persons)}"
            )

            print(
                f"  Families            : "
                f"{len(branch.families)}"
            )

            print(
                f"  Root Family         : "
                f"{root_family.publication_id}"
            )

            print(
                f"  Person Occurrences  : "
                f"{len(index.person_occurrences)}"
            )

            print(
                f"  Family Occurrences  : "
                f"{len(index.family_occurrences)}"
            )

            print()

        print(
            "[PASS] Complete Layout pipeline "
            "verified through controlled "
            "Operations/Persistence retrieval."
        )

    finally:

        operations.disconnect()


if __name__ == "__main__":
    main()