#!/usr/bin/env python3

"""
Family Row Placement — Real Stream Verification.

Uses the real development FamilyStream and verifies physical
RTL placement of a Family Allocation Row containing at
least two consecutive real Family Units.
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
from familybook.layout.geometry.family_row_placer import (
    FamilyRowPlacer,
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

    geometry_analyzer = FamilyGeometryAnalyzer()
    row_allocator = FamilyRowAllocator()
    row_placer = FamilyRowPlacer()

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
    # Analyze the complete real stream once.
    # ----------------------------------------------------------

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
        for family in stream.families
    )

    # ----------------------------------------------------------
    # Find the first real consecutive segment that allocates
    # at least two Family Units into the same row.
    # ----------------------------------------------------------

    selected_start = None
    selected_row = None

    for start in range(len(profiles)):

        candidate_profiles = profiles[start:]

        if not candidate_profiles:
            break

        try:
            candidate_row = row_allocator.allocate(
                profiles=candidate_profiles,
                families=publication.families,
                available_width=chart_width,
                family_gap=family_gap,
            )
        except ValueError:
            continue

        if candidate_row.family_count >= 2:
            selected_start = start
            selected_row = candidate_row
            break

    if selected_row is None:
        raise RuntimeError(
            "No real FamilyStream segment produced a row "
            "containing at least two Family Units"
        )

    row = selected_row

    profile_lookup = {
        profile.family_id: profile
        for profile in profiles
    }

    placement = row_placer.place(
        row=row,
        profiles=profile_lookup,
        x=0.0,
        y=20.0,
        box_width=box_width,
        box_height=box_height,
        spouse_gap=spouse_gap,
        sibling_gap=sibling_gap,
        generation_gap=generation_gap,
        child_row_gap=child_row_gap,
        family_gap=family_gap,
    )

    # ----------------------------------------------------------
    # Output.
    # ----------------------------------------------------------

    separator()
    print(
        "FAMILY ROW PLACEMENT — REAL STREAM VERIFICATION"
    )
    separator()

    print()
    print(
        f"Root Family      : {root_family.publication_id}"
    )
    print(
        f"Stream Families  : {stream.family_count}"
    )
    print(
        f"Selected Start   : {selected_start + 1}"
    )
    print(
        f"Available Width  : {chart_width:.1f} mm"
    )
    print(
        f"Used Width       : {row.used_width:.1f} mm"
    )
    print(
        f"Family Gap       : {family_gap:.1f} mm"
    )
    print(
        f"Placed Row X     : {placement.x:.1f} mm"
    )
    print()

    print("PLACED FAMILY UNITS")
    print("-" * 70)

    for position, placed_family in enumerate(
        placement.families,
        start=1,
    ):
        print(
            f"{position:2d}  "
            f"{placed_family.family.publication_id:<12}  "
            f"x={placed_family.x:7.1f} mm  "
            f"width={placed_family.width:6.1f} mm"
        )

    # ----------------------------------------------------------
    # Structural assertions.
    # ----------------------------------------------------------

    assert placement.family_count == row.family_count
    assert placement.family_ids == row.family_ids
    assert placement.width == row.used_width
    assert placement.height == row.row_height

    expected_row_x = (
        chart_width
        - row.used_width
    )

    assert abs(
        placement.x
        - expected_row_x
    ) < 1e-9

    # First Family in stream/allocation order must be physically
    # rightmost. Every following Family must progress left.

    for current, following in zip(
        placement.families,
        placement.families[1:],
    ):
        assert current.x > following.x

        actual_gap = (
            current.x
            - (
                following.x
                + following.width
            )
        )

        assert abs(
            actual_gap
            - family_gap
        ) < 1e-9

    # The first Family ends exactly at the right edge of the
    # available Chart Area.

    first = placement.families[0]

    assert abs(
        first.x
        + first.width
        - chart_width
    ) < 1e-9

    # The last Family begins exactly at the left edge of the
    # placed row.

    last = placement.families[-1]

    assert abs(
        last.x
        - placement.x
    ) < 1e-9

    print()
    separator()
    print(
        "[PASS] Real Family Allocation Row is physically "
        "placed right-to-left while preserving FamilyStream "
        "order and FAMILY_GAP."
    )
    separator()
    print()


if __name__ == "__main__":
    main()
