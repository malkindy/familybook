#!/usr/bin/env python3

"""
============================================================
Family Sequence Model Verification

Verifies the Layout-side relationship-aware sequencing
data objects.

This verification does not build the sequence from the
Publication Graph yet.

It only proves that:

- ChildFamilyGroup can represent a leaf child;
- ChildFamilyGroup can represent a child with one or more
  descendant Families;
- RelationshipAwareFamilySequence preserves parent Family
  and ordered child groups.

Verification only.
============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.structure.family_sequence import (
    ChildFamilyGroup,
    RelationshipAwareFamilySequence,
)


def separator():

    print("=" * 70)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    #
    # Use the real Family already discovered during
    # our relationship-aware sequencing probe.
    #

    parent_family = publication.families[
        "F-000024"
    ]

    child_1 = parent_family.children[0]
    child_2 = parent_family.children[1]
    child_5 = parent_family.children[4]

    family_343 = publication.families[
        "F-000343"
    ]

    family_035 = publication.families[
        "F-000035"
    ]

    family_036 = publication.families[
        "F-000036"
    ]

    family_037 = publication.families[
        "F-000037"
    ]

    group_1 = ChildFamilyGroup(
        child=child_1,
        descendant_families=(
            family_343,
        ),
    )

    group_2 = ChildFamilyGroup(
        child=child_2,
        descendant_families=(
            family_035,
            family_036,
            family_037,
        ),
    )

    leaf_group = ChildFamilyGroup(
        child=child_5,
        descendant_families=(),
    )

    sequence = RelationshipAwareFamilySequence(
        parent_family=parent_family,
        child_groups=(
            group_1,
            group_2,
            leaf_group,
        ),
    )

    separator()
    print("FAMILY SEQUENCE MODEL VERIFICATION")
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
    print("GROUPS")
    separator()

    for number, group in enumerate(
        sequence.child_groups,
        start=1,
    ):

        print()
        print(
            f"{number}. "
            f"{group.child.publication_id} | "
            f"{group.child.display_name}"
        )

        print(
            f"   Descendant Families: "
            f"{len(group.descendant_families)}"
        )

        for family in group.descendant_families:

            print(
                f"      - "
                f"{family.publication_id}"
            )

    print()
    separator()

    passed = (
        sequence.parent_family.publication_id
        == "F-000024"
        and
        len(sequence.child_groups)
        == 3
        and
        len(
            sequence.child_groups[0]
            .descendant_families
        )
        == 1
        and
        len(
            sequence.child_groups[1]
            .descendant_families
        )
        == 3
        and
        len(
            sequence.child_groups[2]
            .descendant_families
        )
        == 0
    )

    if passed:

        print(
            "[PASS] Relationship-aware Family "
            "sequence models represent leaf and "
            "multi-Family child groups."
        )

    else:

        print(
            "[FAIL] Family sequence model did not "
            "retain the expected structure."
        )

    separator()
    print()


if __name__ == "__main__":
    main()