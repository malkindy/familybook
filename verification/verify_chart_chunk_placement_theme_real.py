#!/usr/bin/env python3

"""
Chart Chunk Placement — Real Theme Verification.

Uses:

- the real development Publication;
- the current project Theme;
- the calculated physical Chart Area;
- the real FamilyStream;
- real Family geometry;
- real Chart Chunk planning; and
- physical Chart Chunk placement.

This verifies that physical Family coordinates are
placed inside the actual Theme-defined Chart Area.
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

        if (
            property_value.value_decimal
            is not None
        ):

            value = (
                property_value.value_decimal
            )

        elif (
            property_value.value_integer
            is not None
        ):

            value = (
                property_value.value_integer
            )

        elif (
            property_value.value_boolean
            is not None
        ):

            value = (
                property_value.value_boolean
            )

        else:

            value = (
                property_value.value_text
            )

        values[
            property_value.code
        ] = value

    return values


# ==========================================================
# Verification
# ==========================================================

def main():

    project_name = "demo"

    service = LayoutService()

    # ------------------------------------------------------
    # Real Publication.
    # ------------------------------------------------------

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

    # ------------------------------------------------------
    # Real Theme.
    # ------------------------------------------------------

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
    

    # ------------------------------------------------------
    # Real Family Geometry.
    # ------------------------------------------------------

    analyzer = (
        FamilyGeometryAnalyzer()
    )

    profiles = tuple(
        analyzer.analyze(
            family=family,
            chart_width=(
                float(
                    chart_area.width
                )
            ),
            chart_height=(
                float(
                    chart_area.height
                )
            ),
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

    profile_lookup = {
        profile.family_id: profile
        for profile in profiles
    }

    # ------------------------------------------------------
    # Find the first real FamilyStream position whose
    # first Family fits the actual Chart Area.
    # ------------------------------------------------------

    planner = (
        ChartChunkPlanner()
    )

    selected_start = None
    chunk = None

    for start in range(
        len(profiles)
    ):

        first_profile = (
            profiles[start]
        )

        if not (
            first_profile.fits_single_chart_chunk
        ):

            continue

        try:

            candidate = planner.plan(
                profiles=profiles[start:],
                families=publication.families,
                available_width=float(
                    chart_area.width
                ),
                available_height=float(
                    chart_area.height
                ),
                family_gap=family_gap,
            )

        except ValueError:

            continue

        selected_start = start
        chunk = candidate

        break

    if chunk is None:

        raise RuntimeError(
            "No real FamilyStream segment could be "
            "planned into the Theme-defined Chart Area"
        )

    # ------------------------------------------------------
    # Physical placement at the REAL Chart Area origin.
    # ------------------------------------------------------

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
            child_row_routing_corridor=(
                child_row_routing_corridor
            ),
        )
    )

    # ------------------------------------------------------
    # Report.
    # ------------------------------------------------------

    separator()

    print(
        "CHART CHUNK PLACEMENT — "
        "REAL THEME VERIFICATION"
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

    print()

    print(
        "THEME CHART AREA"
    )

    print(
        "-" * 70
    )

    print(
        f"X                 : "
        f"{chart_area.x:.2f} mm"
    )

    print(
        f"Y                 : "
        f"{chart_area.y:.2f} mm"
    )

    print(
        f"Width             : "
        f"{chart_area.width:.2f} mm"
    )

    print(
        f"Height            : "
        f"{chart_area.height:.2f} mm"
    )

    print()

    print(
        "THEME GEOMETRY"
    )

    print(
        "-" * 70
    )

    print(
        f"Person Box        : "
        f"{box_width:.2f} × "
        f"{box_height:.2f} mm"
    )

    print(
        f"Spouse Gap        : "
        f"{spouse_gap:.2f} mm"
    )

    print(
        f"Sibling Gap       : "
        f"{sibling_gap:.2f} mm"
    )

    print(
        f"Generation Gap    : "
        f"{generation_gap:.2f} mm"
    )

    print(
        f"Child Row Gap     : "
        f"{child_row_gap:.2f} mm"
    )

    print(
        f"Family Gap        : "
        f"{family_gap:.2f} mm"
    )

    print()

    print(
        "CHART CHUNK"
    )

    print(
        "-" * 70
    )

    print(
        f"Families          : "
        f"{placement.family_count}"
    )

    print(
        f"Rows              : "
        f"{placement.row_count}"
    )

    print(
        f"X                 : "
        f"{placement.x:.2f} mm"
    )

    print(
        f"Y                 : "
        f"{placement.y:.2f} mm"
    )

    print(
        f"Used Width        : "
        f"{placement.width:.2f} mm"
    )

    print(
        f"Used Height       : "
        f"{placement.height:.2f} mm"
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
            f"x={row.x:7.2f}  "
            f"y={row.y:7.2f}  "
            f"width={row.width:7.2f}  "
            f"height={row.height:7.2f}"
        )

        for family in row.families:

            print(
                f"    "
                f"{family.family.publication_id:<12} "
                f"x={family.x:7.2f}  "
                f"y={family.y:7.2f}  "
                f"width={family.width:7.2f}"
            )

    # ------------------------------------------------------
    # Verification.
    # ------------------------------------------------------

    #
    # Chunk origin must equal the real Chart Area origin.
    #

    assert abs(
        placement.x
        - float(
            chart_area.x
        )
    ) < 1e-9

    assert abs(
        placement.y
        - float(
            chart_area.y
        )
    ) < 1e-9

    #
    # Allocation and physical placement must agree.
    #

    assert (
        placement.family_ids
        == chunk.family_ids
    )

    assert (
        placement.family_count
        == chunk.family_count
    )

    assert (
        placement.row_count
        == chunk.row_count
    )

    assert abs(
        placement.height
        - chunk.used_height
    ) < 1e-9

    #
    # Physical chunk must remain inside the real
    # Theme-defined Chart Area.
    #

    assert (
        placement.height
        <= float(
            chart_area.height
        )
    )

    #
    # Every row is right-aligned to the real Chart Area.
    #

    chart_right = (
        float(
            chart_area.x
        )
        + float(
            chart_area.width
        )
    )

    for row in placement.rows:

        expected_row_x = (
            chart_right
            - row.width
        )

        assert abs(
            row.x
            - expected_row_x
        ) < 1e-9

        first_family = (
            row.families[0]
        )

        assert abs(
            first_family.x
            + first_family.width
            - chart_right
        ) < 1e-9

        #
        # RTL order and horizontal FAMILY_GAP.
        #

        for current, following in zip(
            row.families,
            row.families[1:],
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
    # Rows progress downward with FAMILY_GAP.
    #

    for current, following in zip(
        placement.rows,
        placement.rows[1:],
    ):

        expected_y = (
            current.y
            + current.height
            + family_gap
        )

        assert abs(
            following.y
            - expected_y
        ) < 1e-9

    # ------------------------------------------------------
    # Result.
    # ------------------------------------------------------

    print()

    separator()

    print(
        "[PASS] Real Chart Chunk is physically placed "
        "inside the actual Theme-defined Chart Area."
    )

    separator()

    print()


if __name__ == "__main__":

    main()