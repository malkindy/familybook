#!/usr/bin/env python3

"""
============================================================
Generation Depth Integration Verification

Builds the real Publication Graph, discovers all
Branches, and calculates generation depth for every
Person in every Branch.

No root-selection policy is applied here.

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

    analyzer = GenerationDepthAnalyzer()

    total_measured = 0

    print()
    print("=" * 60)
    print("Generation Depth Integration Verification")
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

        depths = analyzer.analyze(
            branch
        )

        maximum_depth = max(
            depths.values()
        )

        candidates = sorted(
            publication_id
            for publication_id, depth
            in depths.items()
            if depth == maximum_depth
        )

        total_measured += len(
            depths
        )

        print(
            f"Branch {number}"
        )

        print(
            f"  Persons            : "
            f"{len(branch.persons)}"
        )

        print(
            f"  Families           : "
            f"{len(branch.families)}"
        )

        print(
            f"  Persons Measured   : "
            f"{len(depths)}"
        )

        print(
            f"  Maximum Depth      : "
            f"{maximum_depth}"
        )

        print(
            f"  Maximum Candidates : "
            f"{len(candidates)}"
        )

        print(
            "  Candidates:"
        )

        for publication_id in candidates:

            print(
                f"    {publication_id}"
            )

        print()

        assert len(depths) == len(
            branch.persons
        )

        assert all(
            depth >= 1
            for depth in depths.values()
        )

    print(
        f"Total Persons Measured : "
        f"{total_measured}"
    )

    assert total_measured == len(
        publication.persons
    )

    print()
    print(
        "[PASS] Generation depth calculated "
        "for every Person in every Branch."
    )

    operations.disconnect()


if __name__ == "__main__":
    main()