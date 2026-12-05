#!/usr/bin/env python3

"""
Chart Chunk SVG Preview — Real Verification.

Builds the real development Publication, calculates one real
Theme-defined Chart Chunk placement, and writes an SVG
preview containing only:

- Chart Area boundary;
- Family Unit boundaries;
- Person boxes;
- Person identifiers;
- Person display names.

No relationship lines are drawn.
"""

from pathlib import Path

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

from chart_chunk_svg_preview import (
    ChartChunkSvgPreview,
)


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

    branch = branches[0]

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

    family_gap = float(
        values[
            "CHART.FAMILY_GAP"
        ]
    )

    analyzer = (
        FamilyGeometryAnalyzer()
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
        )
        for family in stream.families
    )

    profile_lookup = {
        profile.family_id: profile
        for profile in profiles
    }

    chunk = (
        ChartChunkPlanner().plan(
            profiles=profiles,
            families=publication.families,
            available_width=chart_width,
            available_height=chart_height,
            family_gap=family_gap,
        )
    )

    placement = (
        ChartChunkPlacer().place(
            chunk=chunk,
            profiles=profile_lookup,
            x=float(
                chart_area.x
            ),
            y=float(
                chart_area.y
            ),
            box_width=box_width,
            box_height=box_height,
            spouse_gap=spouse_gap,
            sibling_gap=sibling_gap,
            generation_gap=generation_gap,
            child_row_gap=child_row_gap,
            family_gap=family_gap,
        )
    )

    output_path = Path(
        "verification/output/"
        "chart_chunk_preview_real.svg"
    )

    ChartChunkSvgPreview().render(
        placement=placement,
        chart_x=float(
            chart_area.x
        ),
        chart_y=float(
            chart_area.y
        ),
        chart_width=chart_width,
        chart_height=chart_height,
        output_path=output_path,
    )

    print(
        "SVG preview created:"
    )

    print(
        output_path.resolve()
    )

    print()

    print(
        "Families:",
        placement.family_ids,
    )

    print(
        "Rows:",
        placement.row_count,
    )

    print(
        "Height:",
        placement.height,
        "mm",
    )


if __name__ == "__main__":

    main()