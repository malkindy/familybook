#!/usr/bin/env python3

"""
Chart Chunk Placement — Real Stream Verification.

Uses the real development FamilyStream and verifies physical
placement of a real multi-row Chart Chunk.

The verification covers the complete geometry path:

    FamilyStream
        ↓
    FamilyGeometryProfile
        ↓
    FamilyRowAllocator
        ↓
    ChartChunkPlanner
        ↓
    ChartChunk
        ↓
    FamilyRowPlacer
        ↓
    ChartChunkPlacer
        ↓
    ChartChunkPlacement

The verification confirms:

- FamilyStream order is preserved;
- multiple physical rows are placed top-to-bottom;
- Families within each row remain RTL;
- FAMILY_GAP is preserved horizontally and vertically;
- physical Chart Chunk height agrees with allocation
  geometry.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.chart_chunk_planner import (
    ChartChunkPlanner,
)

from familybook.layout.geometry.chart_chunk_placer import (
    ChartChunkPlacer,
)

from familybook.layout.structure.family_stream_builder import (
    FamilyStreamBuilder,
)

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
)


# ==========================================================
# Helpers
# ==========================================================

def separator():

    print("=" * 70)


# ==========================================================
# Verification
# ==========================================================

def main():

    # ------------------------------------------------------
    # Real Publication.
    # ------------------------------------------------------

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

    # ------------------------------------------------------
    # Geometry configuration.
    #
    # These are the same working dimensions used by the
    # preceding real Family-row verification.
    # ------------------------------------------------------

    chart_width = 240.0
    chart_height = 138.0

    box_width = 40.0
    box_height = 25.0

    spouse_gap = 12.0
    sibling_gap = 8.0
    generation_gap = 15.0
    child_row_gap = 10.0

    family_gap = 12.0

    # ------------------------------------------------------
    # Geometry analysis.
    # ------------------------------------------------------

    geometry_analyzer = (
        FamilyGeometryAnalyzer()
    )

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

    profile_lookup = {
        profile.family_id: profile
        for profile in profiles
    }

    # ------------------------------------------------------
    # Find a real stream position which produces a
    # multi-row Chart Chunk.
    #
    # We do not fabricate a row structure here.
    # ChartChunkPlanner must create it from the real
    # FamilyStream geometry.
    # ------------------------------------------------------

    planner = ChartChunkPlanner()

    selected_start = None
    selected_chunk = None

    for start in range(
        len(profiles)
    ):

        candidate_profiles = (
            profiles[start:]
        )

        if not candidate_profiles:
            break

        try:

            candidate_chunk = planner.plan(
                profiles=candidate_profiles,
                families=publication.families,
                available_width=chart_width,
                available_height=chart_height,
                family_gap=family_gap,
            )

        except ValueError:

            continue

        if candidate_chunk.row_count >= 2:

            selected_start = start
            selected_chunk = candidate_chunk

            break

    if selected_chunk is None:

        raise RuntimeError(
            "No real FamilyStream segment produced "
            "a multi-row Chart Chunk"
        )

    chunk = selected_chunk

    # ------------------------------------------------------
    # Physical placement.
    # ------------------------------------------------------

    placer = ChartChunkPlacer()

    placement = placer.place(
        chunk=chunk,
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

    # ------------------------------------------------------
    # Report.
    # ------------------------------------------------------

    separator()

    print(
        "CHART CHUNK PLACEMENT — "
        "REAL STREAM VERIFICATION"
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
        f"Selected Start   : "
        f"{selected_start + 1}"
    )

    print(
        f"Available Width  : "
        f"{chart_width:.1f} mm"
    )

    print(
        f"Available Height : "
        f"{chart_height:.1f} mm"
    )

    print(
        f"Chunk Families   : "
        f"{chunk.family_count}"
    )

    print(
        f"Chunk Rows       : "
        f"{chunk.row_count}"
    )

    print(
        f"Used Height      : "
        f"{chunk.used_height:.1f} mm"
    )

    print(
        f"Placed Height    : "
        f"{placement.height:.1f} mm"
    )

    print(
        f"Family Gap       : "
        f"{family_gap:.1f} mm"
    )

    print()

    print(
        "PLACED FAMILY ROWS"
    )

    print(
        "-" * 70
    )

    for row_number, row in enumerate(
        placement.rows,
        start=1,
    ):

        print(
            f"Row {row_number:2d}  "
            f"y={row.y:7.1f} mm  "
            f"height={row.height:6.1f} mm  "
            f"families={row.family_count}"
        )

        for family_number, family in enumerate(
            row.families,
            start=1,
        ):

            print(
                f"    "
                f"{family_number:2d}  "
                f"{family.family.publication_id:<12}  "
                f"x={family.x:7.1f} mm  "
                f"y={family.y:7.1f} mm  "
                f"width={family.width:6.1f} mm"
            )

    # ------------------------------------------------------
    # Structural verification.
    # ------------------------------------------------------

    assert placement.row_count == (
        chunk.row_count
    )

    assert placement.family_count == (
        chunk.family_count
    )

    assert placement.family_ids == (
        chunk.family_ids
    )

    assert placement.height == (
        chunk.used_height
    )

    # ------------------------------------------------------
    # Family order and RTL placement within each row.
    # ------------------------------------------------------

    for allocated_row, placed_row in zip(
        chunk.rows,
        placement.rows,
    ):

        assert placed_row.family_count == (
            allocated_row.family_count
        )

        assert placed_row.family_ids == (
            allocated_row.family_ids
        )

        assert placed_row.width == (
            allocated_row.used_width
        )

        assert placed_row.height == (
            allocated_row.row_height
        )

        #
        # The complete used row is right-aligned within
        # the available Chart Area.
        #

        expected_row_x = (
            chart_width
            - allocated_row.used_width
        )

        assert abs(
            placed_row.x
            - expected_row_x
        ) < 1e-9

        #
        # Family allocation order maps physically from
        # right to left.
        #

        for current, following in zip(
            placed_row.families,
            placed_row.families[1:],
        ):

            assert (
                current.x
                > following.x
            )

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

        #
        # First Family ends at the right edge of the
        # available Chart Area.
        #

        first = (
            placed_row.families[0]
        )

        assert abs(
            first.x
            + first.width
            - chart_width
        ) < 1e-9

        #
        # Last Family begins at the left edge of the
        # physically occupied row.
        #

        last = (
            placed_row.families[-1]
        )

        assert abs(
            last.x
            - placed_row.x
        ) < 1e-9

    # ------------------------------------------------------
    # Top-to-bottom row placement.
    # ------------------------------------------------------

    assert abs(
        placement.rows[0].y
        - placement.y
    ) < 1e-9

    for current, following in zip(
        placement.rows,
        placement.rows[1:],
    ):

        expected_following_y = (
            current.y
            + current.height
            + family_gap
        )

        assert abs(
            following.y
            - expected_following_y
        ) < 1e-9

        assert (
            following.y
            > current.y
        )

    # ------------------------------------------------------
    # Final vertical edge.
    # ------------------------------------------------------

    last_row = (
        placement.rows[-1]
    )

    actual_bottom = (
        last_row.y
        + last_row.height
    )

    expected_bottom = (
        placement.y
        + placement.height
    )

    assert abs(
        actual_bottom
        - expected_bottom
    ) < 1e-9

    # ------------------------------------------------------
    # Result.
    # ------------------------------------------------------

    print()

    separator()

    print(
        "[PASS] Real Chart Chunk is physically placed "
        "top-to-bottom while preserving FamilyStream "
        "order, RTL Family placement, FAMILY_GAP, and "
        "allocated Chart Chunk geometry."
    )

    separator()

    print()


if __name__ == "__main__":

    main()