#!/usr/bin/env python3

"""
Family Row Allocator — Real Stream Verification.

Uses the real FamilyStream produced for Branch 1 and
verifies horizontal allocation of consecutive Families.

The verification demonstrates that:

- real FamilyStream order is preserved;
- distinct consecutive Families are used;
- FAMILY_GAP is applied between allocated Families;
- allocation stops at the first Family that does not fit;
- no later Family is substituted for the deferred Family.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.family_row_allocator import (
    FamilyRowAllocator,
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

    branch = branches[0]

    root_family = service.select_root_family(
        branch
    )

    generation_index = (
        GenerationTraversal().traverse(
            branch,
            root_family,
        )
    )

    stream = FamilyStreamBuilder().build(
        root_family=root_family,
        generation_index=generation_index,
        families=publication.families,
    )

    geometry_analyzer = (
        FamilyGeometryAnalyzer()
    )

    row_allocator = (
        FamilyRowAllocator()
    )

    # ----------------------------------------------------------
    # Current development geometry.
    # ----------------------------------------------------------

    chart_width = 240.0
    chart_height = 138.0

    box_width = 40.0
    box_height = 25.0

    spouse_gap = 12.0
    sibling_gap = 8.0
    generation_gap = 15.0
    child_row_gap = 10.0

    family_gap = 12.0

    # ----------------------------------------------------------
    # Analyze the first real consecutive Families in the stream.
    # ----------------------------------------------------------

    test_families = stream.families[:10]

    profiles = tuple(
        geometry_analyzer.analyze(
            family=family,
            chart_width=chart_width,
            chart_height=chart_height,
            box_width=box_width,
            box_height=box_height,
            spouse_gap=spouse_gap,
            sibling_gap=sibling_gap,
            generation_gap=generation_gap,
            child_row_gap=child_row_gap,
        )
        for family in test_families
    )

    row = row_allocator.allocate(
        profiles=profiles,
        families=publication.families,
        available_width=chart_width,
        family_gap=family_gap,
    )

    # ----------------------------------------------------------
    # Output.
    # ----------------------------------------------------------

    separator()
    print(
        "FAMILY ROW ALLOCATOR — REAL STREAM VERIFICATION"
    )
    separator()

    print()
    print(
        f"Root Family      : "
        f"{root_family.publication_id}"
    )

    print(
        f"Stream Families  : "
        f"{stream.family_count}"
    )

    print(
        f"Available Width  : "
        f"{chart_width:.1f} mm"
    )

    print(
        f"Family Gap       : "
        f"{family_gap:.1f} mm"
    )

    print()

    print("REAL STREAM LOOK-AHEAD")
    print("-" * 70)

    allocated_count = (
        row.family_count
    )

    for position, profile in enumerate(
        profiles,
        start=1,
    ):

        if position <= allocated_count:

            status = "ALLOCATED"

        elif position == allocated_count + 1:

            status = "DEFERRED"

        else:

            status = "NOT EXAMINED"

        print(
            f"{position:2d}  "
            f"{profile.family_id:<12}  "
            f"width={profile.required_width:6.1f} mm  "
            f"height={profile.required_height:6.1f} mm  "
            f"{status}"
        )

    print()

    print("ALLOCATED ROW")
    print("-" * 70)

    print(
        f"Family Count     : "
        f"{row.family_count}"
    )

    print(
        f"Family IDs       : "
        f"{row.family_ids}"
    )

    print(
        f"Used Width       : "
        f"{row.used_width:.1f} mm"
    )

    print(
        f"Remaining Width  : "
        f"{row.remaining_width:.1f} mm"
    )

    print(
        f"Row Height       : "
        f"{row.row_height:.1f} mm"
    )

    # ----------------------------------------------------------
    # Structural assertions.
    # ----------------------------------------------------------

    assert row.family_count > 0

    expected_ids = tuple(
        profile.family_id
        for profile in profiles[
            :row.family_count
        ]
    )

    assert (
        row.family_ids
        == expected_ids
    )

    # Every Family in this real stream segment must be distinct.

    profile_ids = tuple(
        profile.family_id
        for profile in profiles
    )

    assert (
        len(profile_ids)
        == len(set(profile_ids))
    )

    # If another Family remains, prove that it is exactly the
    # next stream Family and that adding it would exceed width.

    if row.family_count < len(profiles):

        deferred_profile = profiles[
            row.family_count
        ]

        required_if_added = (
            row.used_width
            + family_gap
            + deferred_profile.required_width
        )

        assert (
            required_if_added
            > chart_width
        )

        assert (
            deferred_profile.family_id
            == stream.families[
                row.family_count
            ].publication_id
        )

    print()
    separator()
    print(
        "[PASS] Family Row Allocator preserves the real "
        "FamilyStream and defers the first Family that "
        "does not fit."
    )
    separator()
    print()


if __name__ == "__main__":
    main()