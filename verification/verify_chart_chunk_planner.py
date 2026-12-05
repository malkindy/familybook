#!/usr/bin/env python3

"""
Chart Chunk Planner Verification.

Verifies the combined horizontal and vertical planning
of consecutive Family geometry profiles into one
Chart Chunk.

The verification checks that:

- Family Stream order is preserved;
- horizontal Family allocation is performed first;
- FAMILY_GAP is respected horizontally and vertically;
- the first Family belonging to a row that cannot fit
  vertically is deferred rather than consumed or lost.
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


def separator():
    print("=" * 70)


def analyze_family(
    analyzer,
    family,
):
    return analyzer.analyze(
        family=family,
        chart_width=240.0,
        chart_height=138.0,
        box_width=40.0,
        box_height=25.0,
        spouse_gap=12.0,
        sibling_gap=8.0,
        generation_gap=15.0,
        child_row_gap=10.0,
    )


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    analyzer = FamilyGeometryAnalyzer()
    planner = ChartChunkPlanner()

    available_width = 240.0
    available_height = 138.0
    family_gap = 12.0

    separator()
    print("CHART CHUNK PLANNER VERIFICATION")
    separator()

    print()
    print(
        f"Chart Area : "
        f"{available_width:.1f} × "
        f"{available_height:.1f} mm"
    )

    print(
        f"Family Gap : "
        f"{family_gap:.1f} mm"
    )

    # ==========================================================
    # CASE 1
    #
    # F-000004:
    #     required width  = 92
    #     required height = 25
    #
    # F-000018:
    #     required width  = 232
    #     required height = 65
    #
    # They cannot share one horizontal row:
    #
    #     92 + 12 + 232 = 336 > 240
    #
    # Therefore:
    #
    #     Row 1 = F-000004       25 mm
    #     gap                     12 mm
    #     Row 2 = F-000018       65 mm
    #
    #     total = 102 mm
    #
    # Both rows should fit in one Chart Chunk.
    # ==========================================================

    family_a = publication.families[
        "F-000004"
    ]

    family_b = publication.families[
        "F-000018"
    ]

    profile_a = analyze_family(
        analyzer,
        family_a,
    )

    profile_b = analyze_family(
        analyzer,
        family_b,
    )

    chunk = planner.plan(
        profiles=(
            profile_a,
            profile_b,
        ),
        families=publication.families,
        available_width=available_width,
        available_height=available_height,
        family_gap=family_gap,
    )

    print()
    separator()
    print("CASE 1 — SECOND ROW FITS")
    separator()

    print()
    print(
        f"{profile_a.family_id} : "
        f"{profile_a.required_width:.1f} × "
        f"{profile_a.required_height:.1f} mm"
    )

    print(
        f"{profile_b.family_id} : "
        f"{profile_b.required_width:.1f} × "
        f"{profile_b.required_height:.1f} mm"
    )

    print()

    for number, row in enumerate(
        chunk.rows,
        start=1,
    ):

        print(
            f"Row {number} : "
            f"{row.family_ids} "
            f"height={row.row_height:.1f} mm"
        )

    print()

    print(
        f"Chunk Families   : "
        f"{chunk.family_ids}"
    )

    print(
        f"Chunk Row Count  : "
        f"{chunk.row_count}"
    )

    print(
        f"Used Height      : "
        f"{chunk.used_height:.1f} mm"
    )

    print(
        f"Remaining Height : "
        f"{chunk.remaining_height:.1f} mm"
    )

    assert chunk.family_ids == (
        "F-000004",
        "F-000018",
    )

    assert chunk.row_count == 2
    assert chunk.used_height == 102.0

    # ==========================================================
    # CASE 2
    #
    # We need two Families whose geometry is:
    #
    #     width  = 232 mm
    #     height = 65 mm
    #
    # Each therefore occupies its own horizontal row.
    #
    # Vertically:
    #
    #     65 + 12 + 65 = 142 > 138
    #
    # The second Family must therefore NOT appear in the
    # first Chart Chunk.
    #
    # We locate two distinct real Families with exactly
    # that geometry rather than manufacturing geometry.
    # ==========================================================

    matching_profiles = []

    for family in publication.families.values():

        profile = analyze_family(
            analyzer,
            family,
        )

        if (
            profile.required_width == 232.0
            and profile.required_height == 65.0
        ):

            matching_profiles.append(
                profile
            )

        if len(matching_profiles) == 2:
            break

    assert len(matching_profiles) == 2

    profile_c = matching_profiles[0]
    profile_d = matching_profiles[1]

    assert (
        profile_c.family_id
        != profile_d.family_id
    )

    chunk = planner.plan(
        profiles=(
            profile_c,
            profile_d,
        ),
        families=publication.families,
        available_width=available_width,
        available_height=available_height,
        family_gap=family_gap,
    )

    print()
    separator()
    print("CASE 2 — SECOND ROW DEFERRED")
    separator()

    print()
    print(
        f"{profile_c.family_id} : "
        f"{profile_c.required_width:.1f} × "
        f"{profile_c.required_height:.1f} mm"
    )

    print(
        f"{profile_d.family_id} : "
        f"{profile_d.required_width:.1f} × "
        f"{profile_d.required_height:.1f} mm"
    )

    print()

    for number, row in enumerate(
        chunk.rows,
        start=1,
    ):

        print(
            f"Row {number} : "
            f"{row.family_ids} "
            f"height={row.row_height:.1f} mm"
        )

    print()

    print(
        f"Chunk Families   : "
        f"{chunk.family_ids}"
    )

    print(
        f"Chunk Row Count  : "
        f"{chunk.row_count}"
    )

    print(
        f"Used Height      : "
        f"{chunk.used_height:.1f} mm"
    )

    print(
        f"Remaining Height : "
        f"{chunk.remaining_height:.1f} mm"
    )

    print(
        f"Deferred Family  : "
        f"{profile_d.family_id}"
    )

    assert chunk.family_ids == (
        profile_c.family_id,
    )

    assert (
        profile_d.family_id
        not in chunk.family_ids
    )

    assert chunk.row_count == 1
    assert chunk.used_height == 65.0

    print()
    separator()
    print(
        "[PASS] Chart Chunk Planner combines horizontal "
        "and vertical allocation without skipping or "
        "losing the next Family."
    )
    separator()
    print()


if __name__ == "__main__":
    main()