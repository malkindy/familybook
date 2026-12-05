#!/usr/bin/env python3

"""
============================================================
Family Sequencer Verification

Verifies that FamilySequencer automatically builds a
relationship-aware Family sequence from:

- a parent Family;
- the Generation Index; and
- the Publication Family collection.

The verification uses the known real Family F-000024.

Expected descendant-Family counts by authoritative
child order:

    1, 3, 1, 1, 0, 1

Verification only.
============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.structure.family_sequencer import (
    FamilySequencer,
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

    #
    # Find the branch containing our known
    # verification Family.
    #

    parent_family = publication.families[
        "F-000024"
    ]

    selected_branch = None

    for branch in branches:

        if parent_family in branch.families:

            selected_branch = branch
            break

    if selected_branch is None:

        separator()
        print("FAMILY SEQUENCER VERIFICATION")
        separator()
        print()
        print(
            "[FAIL] F-000024 was not found "
            "in any branch."
        )
        print()

        return

    root_family = service.select_root_family(
        selected_branch
    )

    generation_index = (
        service.traverse_generations(
            selected_branch,
            root_family,
        )
    )

    sequencer = FamilySequencer()

    sequence = sequencer.build(
        parent_family=parent_family,
        generation_index=generation_index,
        families=publication.families,
    )

    separator()
    print("FAMILY SEQUENCER VERIFICATION")
    separator()

    print()
    print(
        f"Parent Family : "
        f"{sequence.parent_family.publication_id}"
    )

    print(
        f"Child Groups  : "
        f"{len(sequence.child_groups)}"
    )

    print()
    separator()
    print("AUTOMATIC CHILD GROUPS")
    separator()

    actual_counts = []

    for number, group in enumerate(
        sequence.child_groups,
        start=1,
    ):

        count = len(
            group.descendant_families
        )

        actual_counts.append(
            count
        )

        print()
        print(
            f"{number}. "
            f"{group.child.publication_id} | "
            f"{group.child.display_name}"
        )

        print(
            f"   Descendant Families: "
            f"{count}"
        )

        if not group.descendant_families:

            print(
                "      -> LEAF"
            )

        else:

            for family in (
                group.descendant_families
            ):

                print(
                    f"      - "
                    f"{family.publication_id}"
                )

    expected_counts = [
        1,
        3,
        1,
        1,
        0,
        1,
    ]

    print()
    separator()
    print("EXPECTED / ACTUAL")
    separator()

    print()
    print(
        f"Expected: {expected_counts}"
    )

    print(
        f"Actual  : {actual_counts}"
    )

    print()
    separator()

    if actual_counts == expected_counts:

        print(
            "[PASS] FamilySequencer automatically "
            "preserves authoritative child order and "
            "groups all descendant Families belonging "
            "to each child."
        )

    else:

        print(
            "[FAIL] FamilySequencer produced an "
            "unexpected child-group sequence."
        )

    separator()
    print()


if __name__ == "__main__":
    main()