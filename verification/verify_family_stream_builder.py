#!/usr/bin/env python3

"""
============================================================
Family Stream Builder Verification

Verifies that FamilyStreamBuilder produces complete,
duplicate-free Family coverage for each real Branch.

The verification checks:

- selected root Family appears first;
- every Branch Family appears exactly once;
- no Publication Family outside the Branch is emitted;
- no duplicate Family IDs exist in the stream.

This verification does not yet assert the final global
presentation order beyond those structural guarantees.
============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.structure.family_stream_builder import (
    FamilyStreamBuilder,
)

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
)


def separator():
    print("=" * 70)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    branches = service.analyze_branches(
        publication
    )

    builder = FamilyStreamBuilder()

    separator()
    print("FAMILY STREAM BUILDER VERIFICATION")
    separator()

    print()
    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Branches             : "
        f"{len(branches)}"
    )

    print()

    total_stream_families = 0

    for branch_number, branch in enumerate(
        branches,
        start=1,
    ):

        root_family = service.select_root_family(
            branch
        )

        generation_index = (
            GenerationTraversal().traverse(
                branch,
                root_family,
            )
        )

        stream = builder.build(
            root_family=root_family,
            generation_index=generation_index,
            families=publication.families,
        )

        branch_family_ids = {
            family.publication_id
            for family in branch.families
        }

        stream_family_ids = (
            stream.family_ids
        )

        stream_family_id_set = set(
            stream_family_ids
        )

        duplicate_count = (
            len(stream_family_ids)
            - len(stream_family_id_set)
        )

        missing_family_ids = (
            branch_family_ids
            - stream_family_id_set
        )

        extra_family_ids = (
            stream_family_id_set
            - branch_family_ids
        )

        print(
            f"Branch {branch_number}"
        )

        print(
            f"  Root Family      : "
            f"{root_family.publication_id}"
        )

        print(
            f"  Branch Families  : "
            f"{len(branch_family_ids)}"
        )

        print(
            f"  Stream Families  : "
            f"{stream.family_count}"
        )

        print(
            f"  Duplicates       : "
            f"{duplicate_count}"
        )

        print(
            f"  Missing          : "
            f"{len(missing_family_ids)}"
        )

        print(
            f"  Extra            : "
            f"{len(extra_family_ids)}"
        )

        print()

        assert stream.family_count > 0

        assert (
            stream.family_ids[0]
            == root_family.publication_id
        )

        assert duplicate_count == 0

        assert not missing_family_ids

        assert not extra_family_ids

        assert (
            stream.family_count
            == len(branch_family_ids)
        )

        total_stream_families += (
            stream.family_count
        )

    separator()
    print("TOTAL COVERAGE")
    separator()

    print()

    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Stream Families      : "
        f"{total_stream_families}"
    )

    print()

    assert (
        total_stream_families
        == len(publication.families)
    )

    separator()
    print(
        "[PASS] FamilyStreamBuilder provides "
        "complete duplicate-free Branch coverage."
    )
    separator()
    print()


if __name__ == "__main__":
    main()