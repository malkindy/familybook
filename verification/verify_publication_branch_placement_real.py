#!/usr/bin/env python3

"""
Publication Branch Placement — Real Verification.

Verifies that every Branch in the real Publication can
be converted to a FamilyStream and completely placed
across Chart Chunks.

Acceptance criteria:

- every Publication Branch is processed;
- every Branch FamilyStream is completely placed;
- FamilyStream order is preserved within each Branch;
- no Family is duplicated between Branch placements;
- no Publication Family is omitted;
- total placed Families equals total Publication Families.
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

    family_gap = float(
        values[
            "CHART.FAMILY_GAP"
        ]
    )

    # ======================================================
    # Process every Branch
    # ======================================================

    analyzer = (
        FamilyGeometryAnalyzer()
    )

    branch_placer = (
        BranchPlacer()
    )

    all_stream_ids = []
    all_placed_ids = []

    branch_results = []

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
            )
            for family in stream.families
        )

        placement = (
            branch_placer.place(
                profiles=profiles,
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
                family_gap=family_gap,
            )
        )

        stream_ids = tuple(
            family.publication_id
            for family in stream.families
        )

        # --------------------------------------------------
        # Branch integrity.
        # --------------------------------------------------

        assert (
            placement.family_count
            == stream.family_count
        )

        assert (
            placement.family_ids
            == stream_ids
        )

        assert (
            len(
                set(
                    placement.family_ids
                )
            )
            == placement.family_count
        )

        all_stream_ids.extend(
            stream_ids
        )

        all_placed_ids.extend(
            placement.family_ids
        )

        branch_results.append(
            (
                branch_number,
                root_family.publication_id,
                stream.family_count,
                placement.family_count,
                placement.chunk_count,
            )
        )

    # ======================================================
    # Publication integrity
    # ======================================================

    publication_ids = set(
        publication.families.keys()
    )

    stream_id_set = set(
        all_stream_ids
    )

    placed_id_set = set(
        all_placed_ids
    )

    assert (
        len(
            all_stream_ids
        )
        == len(
            stream_id_set
        )
    )

    assert (
        len(
            all_placed_ids
        )
        == len(
            placed_id_set
        )
    )

    assert (
        stream_id_set
        == publication_ids
    )

    assert (
        placed_id_set
        == publication_ids
    )

    assert (
        len(
            all_placed_ids
        )
        == len(
            publication.families
        )
    )

    # ======================================================
    # Report
    # ======================================================

    separator()

    print(
        "PUBLICATION BRANCH PLACEMENT — "
        "REAL VERIFICATION"
    )

    separator()

    print()

    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Branches             : "
        f"{len(branches)}"
    )

    print()

    print(
        "BRANCH PLACEMENT"
    )

    print(
        "-" * 70
    )

    total_chunks = 0

    for (
        branch_number,
        root_id,
        stream_count,
        placed_count,
        chunk_count,
    ) in branch_results:

        total_chunks += (
            chunk_count
        )

        print(
            f"Branch {branch_number:2d}  "
            f"root={root_id:<10}  "
            f"stream={stream_count:4d}  "
            f"placed={placed_count:4d}  "
            f"chunks={chunk_count:4d}"
        )

    print()

    print(
        "PUBLICATION TOTALS"
    )

    print(
        "-" * 70
    )

    print(
        f"Stream Families      : "
        f"{len(all_stream_ids)}"
    )

    print(
        f"Placed Families      : "
        f"{len(all_placed_ids)}"
    )

    print(
        f"Unique Families      : "
        f"{len(placed_id_set)}"
    )

    print(
        f"Total Chart Chunks   : "
        f"{total_chunks}"
    )

    print()

    separator()

    print(
        "[PASS] Every Publication Family is placed "
        "exactly once across all Branches with complete "
        "FamilyStream order preservation."
    )

    separator()

    print()


if __name__ == "__main__":

    main()