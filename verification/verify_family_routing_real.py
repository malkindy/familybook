#!/usr/bin/env python3

"""
Family Routing — Real Verification.

Verifies deterministic relationship routing against
representative real Families from the development Publication.

Cases:

- F-000001: one child row;
- F-000003: two child rows;
- F-000148: three child rows.

Acceptance criteria:

- correct Family ID;
- spouse path exists;
- parent-child path exists;
- all segments are orthogonal;
- expected child-row count;
- expected parent-child segment count;
- Family placement geometry remains unchanged.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.family_unit_placer import (
    FamilyUnitPlacer,
)

from familybook.layout.routing.family_router import (
    FamilyRouter,
)


def separator():

    print("=" * 70)


def build_placement(
    publication,
    family_id: str,
):

    family = publication.families[
        family_id
    ]

    profile = FamilyGeometryAnalyzer().analyze(
        family=family,
        chart_width=240.0,
        chart_height=142.0,
        box_width=40.0,
        box_height=25.0,
        spouse_gap=12.0,
        sibling_gap=8.0,
        generation_gap=15.0,
        child_row_gap=10.0,
        child_row_routing_corridor=5.0,
    )

    return FamilyUnitPlacer().place(
        family=family,
        profile=profile,
        x=20.0,
        y=30.0,
        box_width=40.0,
        box_height=25.0,
        spouse_gap=12.0,
        sibling_gap=8.0,
        generation_gap=15.0,
        child_row_gap=10.0,
        child_row_routing_corridor=5.0,
    )


def assert_orthogonal(
    routing,
):

    for path in routing.paths:

        for segment in path.segments:

            horizontal = (
                segment.start.y
                == segment.end.y
            )

            vertical = (
                segment.start.x
                == segment.end.x
            )

            assert (
                horizontal
                or vertical
            )


def verify_case(
    router,
    publication,
    family_id: str,
    expected_child_rows: int,
    expected_parent_child_segments: int,
):

    placement = build_placement(
        publication,
        family_id,
    )

    original_geometry = (
        placement.x,
        placement.y,
        placement.width,
        placement.height,
        placement.husband.x,
        placement.husband.y,
        placement.wife.x,
        placement.wife.y,
        tuple(
            (
                child.x,
                child.y,
                child.width,
                child.height,
            )
            for child in placement.children
        ),
    )

    routing = router.route(
        placement
    )

    assert (
        routing.family_id
        == family_id
    )

    assert len(
        routing.paths
    ) == 2

    spouse_path = routing.paths[
        0
    ]

    parent_child_path = routing.paths[
        1
    ]

    assert (
        spouse_path.relationship_type
        == "SPOUSE"
    )

    assert (
        parent_child_path.relationship_type
        == "PARENT_CHILD"
    )

    assert len(
        spouse_path.segments
    ) == 1

    assert (
        router._child_row_count(
            placement
        )
        == expected_child_rows
    )

    assert len(
        parent_child_path.segments
    ) == expected_parent_child_segments

    assert_orthogonal(
        routing
    )

    unchanged_geometry = (
        placement.x,
        placement.y,
        placement.width,
        placement.height,
        placement.husband.x,
        placement.husband.y,
        placement.wife.x,
        placement.wife.y,
        tuple(
            (
                child.x,
                child.y,
                child.width,
                child.height,
            )
            for child in placement.children
        ),
    )

    assert (
        original_geometry
        == unchanged_geometry
    )

    print(
        f"{family_id:<10} "
        f"rows={expected_child_rows:<2} "
        f"spouse_segments={len(spouse_path.segments):<2} "
        f"parent_child_segments="
        f"{len(parent_child_path.segments):<2}"
    )


def main():

    separator()

    print(
        "FAMILY ROUTING — REAL VERIFICATION"
    )

    separator()

    print()

    publication = (
        LayoutService().build_publication(
            "demo"
        )
    )

    router = FamilyRouter()

    verify_case(
        router=router,
        publication=publication,
        family_id="F-000001",
        expected_child_rows=1,
        expected_parent_child_segments=6,
    )

    verify_case(
        router=router,
        publication=publication,
        family_id="F-000003",
        expected_child_rows=2,
        expected_parent_child_segments=14,
    )

    verify_case(
        router=router,
        publication=publication,
        family_id="F-000148",
        expected_child_rows=3,
        expected_parent_child_segments=20,
    )

    print()

    separator()

    print(
        "[PASS] Deterministic Family routing is correct "
        "for one-, two-, and three-row real Families, "
        "and routing does not modify placement geometry."
    )

    separator()

    print()


if __name__ == "__main__":

    main()