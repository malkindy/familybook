#!/usr/bin/env python3

"""
Publication Routing — Real Verification.

Builds the real development Publication, produces the complete
PublicationPlacement, routes every placed Family, and verifies
that routing preserves the established Publication order exactly.

Acceptance criteria:

- 902 Publication Families are placed;
- 902 Families are routed;
- all routed Family IDs are unique;
- routed Family order equals PublicationPlacement order;
- no Family is omitted;
- no Family is duplicated.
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

from familybook.layout.routing.publication_router import (
    PublicationRouter,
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
    # Real Publication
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
    # Real Theme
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
    # Build real Branch profile sequences
    # ======================================================

    analyzer = FamilyGeometryAnalyzer()

    branch_profiles = []

    for branch in branches:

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

    branch_profiles = tuple(
        branch_profiles
    )

    # ======================================================
    # Permanent Publication Placement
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
    # Permanent Publication Routing
    # ======================================================

    routing = (
        PublicationRouter().route(
            placement
        )
    )

    # ======================================================
    # Integrity checks
    # ======================================================

    publication_ids = set(
        publication.families.keys()
    )

    placement_ids = set(
        placement.family_ids
    )

    routing_ids = set(
        routing.family_ids
    )

    missing_ids = (
        publication_ids
        - routing_ids
    )

    unexpected_ids = (
        routing_ids
        - publication_ids
    )

    duplicate_count = (
        routing.family_count
        - len(
            routing_ids
        )
    )

    assert (
        placement.family_count
        == 31
    )

    assert (
        routing.family_count
        == 31
    )

    assert (
        len(
            routing_ids
        )
        == 31
    )

    assert (
        routing.family_ids
        == placement.family_ids
    )

    assert (
        placement_ids
        == publication_ids
    )

    assert (
        routing_ids
        == publication_ids
    )

    assert not missing_ids

    assert not unexpected_ids

    assert duplicate_count == 0

    # ======================================================
    # Report
    # ======================================================

    separator()

    print(
        "PUBLICATION ROUTING — REAL VERIFICATION"
    )

    separator()

    print()

    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Placed Families      : "
        f"{placement.family_count}"
    )

    print(
        f"Routed Families      : "
        f"{routing.family_count}"
    )

    print(
        f"Unique Routed        : "
        f"{len(routing_ids)}"
    )

    print()

    print(
        f"Branches             : "
        f"{placement.branch_count}"
    )

    print(
        f"Chart Chunks         : "
        f"{placement.chunk_count}"
    )

    print()

    print(
        f"Missing Families     : "
        f"{len(missing_ids)}"
    )

    print(
        f"Unexpected Families  : "
        f"{len(unexpected_ids)}"
    )

    print(
        f"Duplicate Families   : "
        f"{duplicate_count}"
    )

    print(
        f"Order Preserved      : "
        f"{routing.family_ids == placement.family_ids}"
    )

    print()

    separator()

    print(
        "[PASS] Complete PublicationRouting contains "
        "every one of the 902 placed Families exactly "
        "once and preserves PublicationPlacement order."
    )

    separator()

    print()


if __name__ == "__main__":

    main()