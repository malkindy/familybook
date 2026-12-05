#!/usr/bin/env python3

"""
Publication Placement — Real Verification.

Uses the real development Publication and verifies the
permanent PublicationPlacer geometry endpoint.

Acceptance criteria:

- every Branch is processed;
- every FamilyStream is represented;
- all 902 Publication Families are placed;
- no Family is omitted;
- no Family is duplicated;
- Branch order is preserved;
- FamilyStream order is preserved within each Branch.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.publication_placer import (
    PublicationPlacer,
)

from familybook.layout.structure.family_stream_builder import (
    FamilyStreamBuilder,
)

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
)


def separator():

    print("=" * 70)


def theme_value_map(
    service: LayoutService,
    project_name: str,
) -> dict:

    properties = (
        service.load_current_theme_properties(
            project_name
        )
    )

    values = {}

    for property_value in properties:

        if property_value.value_decimal is not None:

            value = property_value.value_decimal

        elif property_value.value_integer is not None:

            value = property_value.value_integer

        elif property_value.value_boolean is not None:

            value = property_value.value_boolean

        else:

            value = property_value.value_text

        values[
            property_value.code
        ] = value

    return values


def main():

    project_name = "demo"

    service = LayoutService()

    # ======================================================
    # Publication
    # ======================================================

    publication = (
        service.build_publication(
            project_name
        )
    )

    branches = (
        service.analyze_branches(
            publication
        )
    )

    # ======================================================
    # Theme
    # ======================================================

    values = theme_value_map(
        service,
        project_name,
    )

    chart_area = (
        service.calculate_chart_area(
            project_name,
            page_side="RIGHT",
        )
    )

    chart_width = float(
        chart_area.width
    )

    chart_height = float(
        chart_area.height
    )

    box_width = float(
        values[
            "PERSON_BOX.WIDTH"
        ]
    )

    box_height = float(
        values[
            "PERSON_BOX.HEIGHT"
        ]
    )

    spouse_gap = float(
        values[
            "CHART.SPOUSE_GAP"
        ]
    )

    sibling_gap = float(
        values[
            "CHART.SIBLING_GAP"
        ]
    )

    generation_gap = float(
        values[
            "CHART.GENERATION_GAP"
        ]
    )

    child_row_gap = float(
        values[
            "CHART.CHILD_ROW_GAP"
        ]
    )

    child_row_routing_corridor = float(
        values[
            "CHART.CHILD_ROW_ROUTING_CORRIDOR"
        ]
    )

    family_gap = float(
        values[
            "CHART.FAMILY_GAP"
        ]
    )

    # ======================================================
    # Prepare real Branch profile sequences
    # ======================================================

    analyzer = FamilyGeometryAnalyzer()

    branch_profiles = []

    expected_branch_ids = []

    branch_report = []

    for branch_number, branch in enumerate(
        branches,
        start=1,
    ):

        root_family = (
            service.select_root_family(
                branch
            )
        )

        generation_index = (
            GenerationTraversal().traverse(
                branch,
                root_family,
            )
        )

        stream = (
            FamilyStreamBuilder().build(
                root_family=root_family,
                generation_index=generation_index,
                families=publication.families,
            )
        )

        profiles = tuple(
            analyzer.analyze(
                family=family,
                chart_width=chart_width,
                chart_height=chart_height,
                box_width=box_width,
                box_height=box_height,
                spouse_gap=spouse_gap,
                sibling_gap=sibling_gap,
                generation_gap=generation_gap,
                child_row_gap=child_row_gap,
                child_row_routing_corridor=(
                    child_row_routing_corridor
                ),
            )
            for family in stream.families
        )

        branch_profiles.append(
            profiles
        )

        branch_ids = tuple(
            family.publication_id
            for family in stream.families
        )

        expected_branch_ids.append(
            branch_ids
        )

        branch_report.append(
            (
                branch_number,
                root_family.publication_id,
                stream.family_count,
            )
        )

    branch_profiles = tuple(
        branch_profiles
    )

    # ======================================================
    # Permanent Publication placement
    # ======================================================

    placement = (
        PublicationPlacer().place(
            branch_profiles=branch_profiles,
            families=publication.families,
            chart_x=float(
                chart_area.x
            ),
            chart_y=float(
                chart_area.y
            ),
            chart_width=chart_width,
            chart_height=chart_height,
            box_width=box_width,
            box_height=box_height,
            spouse_gap=spouse_gap,
            sibling_gap=sibling_gap,
            generation_gap=generation_gap,
            child_row_gap=child_row_gap,
            child_row_routing_corridor=(
                child_row_routing_corridor
            ),
            family_gap=family_gap,
        )
    )

    # ======================================================
    # Verification
    # ======================================================

    publication_ids = set(
        publication.families.keys()
    )

    placed_ids = set(
        placement.family_ids
    )

    assert (
        placement.branch_count
        == len(
            branches
        )
    )

    assert (
        placement.family_count
        == len(
            publication.families
        )
    )

    assert (
        len(
            placement.family_ids
        )
        == len(
            set(
                placement.family_ids
            )
        )
    )

    assert (
        placed_ids
        == publication_ids
    )

    for branch_placement, expected_ids in zip(
        placement.branches,
        expected_branch_ids,
    ):

        assert (
            branch_placement.family_ids
            == expected_ids
        )

    # ======================================================
    # Report
    # ======================================================

    separator()

    print(
        "PUBLICATION PLACEMENT — REAL VERIFICATION"
    )

    separator()

    print()

    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Branches             : "
        f"{placement.branch_count}"
    )

    print()

    print(
        "BRANCHES"
    )

    print(
        "-" * 70
    )

    for (
        branch_number,
        root_id,
        stream_count,
    ), branch_placement in zip(
        branch_report,
        placement.branches,
    ):

        print(
            f"Branch {branch_number:2d}  "
            f"root={root_id:<10}  "
            f"families={stream_count:4d}  "
            f"chunks={branch_placement.chunk_count:4d}"
        )

    print()

    print(
        "PUBLICATION TOTALS"
    )

    print(
        "-" * 70
    )

    print(
        f"Placed Families      : "
        f"{placement.family_count}"
    )

    print(
        f"Unique Families      : "
        f"{len(placed_ids)}"
    )

    print(
        f"Total Chart Chunks   : "
        f"{placement.chunk_count}"
    )

    print()

    separator()

    print(
        "[PASS] Permanent PublicationPlacement contains "
        "every Publication Family exactly once and "
        "preserves Branch and FamilyStream order."
    )

    separator()

    print()


if __name__ == "__main__":

    main()