#!/usr/bin/env python3

"""
Branch Placement — Real Stream Verification.

Uses the real development Publication and verifies complete
placement of one Branch FamilyStream across all required
Chart Chunks.

The verification confirms:

- every Family in the Branch stream is placed exactly once;
- FamilyStream order is preserved across Chart Chunks;
- each Chart Chunk remains within the Theme-defined
  Chart Area;
- placement continues until the complete Branch stream
  has been consumed.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.branch_placer import (
    BranchPlacer,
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

        values[property_value.code] = value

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

    box_width = float(
        values["PERSON_BOX.WIDTH"]
    )

    box_height = float(
        values["PERSON_BOX.HEIGHT"]
    )

    spouse_gap = float(
        values["CHART.SPOUSE_GAP"]
    )

    sibling_gap = float(
        values["CHART.SIBLING_GAP"]
    )

    generation_gap = float(
        values["CHART.GENERATION_GAP"]
    )

    child_row_gap = float(
        values["CHART.CHILD_ROW_GAP"]
    )

    family_gap = float(
        values["CHART.FAMILY_GAP"]
    )

    analyzer = FamilyGeometryAnalyzer()

    profiles = tuple(
        analyzer.analyze(
            family=family,
            chart_width=float(
                chart_area.width
            ),
            chart_height=float(
                chart_area.height
            ),
            box_width=box_width,
            box_height=box_height,
            spouse_gap=spouse_gap,
            sibling_gap=sibling_gap,
            generation_gap=generation_gap,
            child_row_gap=child_row_gap,
        )
        for family in stream.families
    )

    placement = (
        BranchPlacer().place(
            profiles=profiles,
            families=publication.families,
            chart_x=float(
                chart_area.x
            ),
            chart_y=float(
                chart_area.y
            ),
            chart_width=float(
                chart_area.width
            ),
            chart_height=float(
                chart_area.height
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

    separator()

    print(
        "BRANCH PLACEMENT — REAL STREAM VERIFICATION"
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
        f"Placed Families  : "
        f"{placement.family_count}"
    )

    print(
        f"Chart Chunks     : "
        f"{placement.chunk_count}"
    )

    print()

    print(
        "CHART CHUNK SUMMARY"
    )

    print(
        "-" * 70
    )

    for number, chunk in enumerate(
        placement.chunks,
        start=1,
    ):

        print(
            f"Chunk {number:3d}  "
            f"families={chunk.family_count:3d}  "
            f"rows={chunk.row_count:2d}  "
            f"height={chunk.height:7.2f} mm"
        )

    expected_ids = tuple(
        family.publication_id
        for family in stream.families
    )

    assert (
        placement.family_count
        == stream.family_count
    )

    assert (
        placement.family_ids
        == expected_ids
    )

    assert (
        len(
            set(
                placement.family_ids
            )
        )
        == placement.family_count
    )

    for chunk in placement.chunks:

        assert (
            chunk.height
            <= float(
                chart_area.height
            )
        )

        assert (
            chunk.x
            == float(
                chart_area.x
            )
        )

        assert (
            chunk.y
            == float(
                chart_area.y
            )
        )

    print()

    separator()

    print(
        "[PASS] Complete Branch FamilyStream is placed "
        "across all required Chart Chunks with no "
        "omissions, duplicates, or ordering changes."
    )

    separator()

    print()


if __name__ == "__main__":

    main()