#!/usr/bin/env python3

"""
============================================================
Family Geometry Analyzer Verification

Verifies predicted Family Unit geometry against known
boundary cases using the current baseline geometry.

The verification uses real Families from the demo
Publication selected by child count.

Verification only.
============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)


def separator():

    print("=" * 70)


def find_family_with_child_count(
    publication,
    child_count,
):

    for family in publication.families.values():

        if len(family.children) == child_count:
            return family

    return None


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    analyzer = FamilyGeometryAnalyzer()

    chart_width = 240.0
    chart_height = 138.0

    box_width = 40.0
    box_height = 25.0

    spouse_gap = 12.0
    sibling_gap = 8.0
    generation_gap = 15.0
    child_row_gap = 10.0

    requested_child_counts = (
        0,
        5,
        6,
        15,
    )

    expected = {
        0: {
            "rows": 0,
            "height": 25.0,
            "fits": True,
        },
        5: {
            "rows": 1,
            "height": 65.0,
            "fits": True,
        },
        6: {
            "rows": 2,
            "height": 100.0,
            "fits": True,
        },
        15: {
            "rows": 3,
            "height": 135.0,
            "fits": True,
        },

    }

    separator()
    print("FAMILY GEOMETRY ANALYZER VERIFICATION")
    separator()

    print()
    print(
        f"Chart Area        : "
        f"{chart_width} × {chart_height} mm"
    )

    print(
        f"Person Box        : "
        f"{box_width} × {box_height} mm"
    )

    print(
        f"Sibling Gap       : "
        f"{sibling_gap} mm"
    )

    print(
        f"Spouse Gap        : "
        f"{spouse_gap} mm"
    )

    print(
        f"Generation Gap    : "
        f"{generation_gap} mm"
    )

    print(
        f"Child Row Gap     : "
        f"{child_row_gap} mm"
    )

    print()
    separator()
    print("BOUNDARY CASES")
    separator()

    for child_count in requested_child_counts:

        family = find_family_with_child_count(
            publication,
            child_count,
        )

        if family is None:

            raise RuntimeError(
                f"No real Family found with "
                f"{child_count} children"
            )

        profile = analyzer.analyze(
            family=family,
            chart_width=chart_width,
            chart_height=chart_height,
            box_width=box_width,
            box_height=box_height,
            spouse_gap=spouse_gap,
            sibling_gap=sibling_gap,
            generation_gap=generation_gap,
            child_row_gap=child_row_gap,
            child_row_routing_corridor=5.0,
        )

        expected_case = expected[
            child_count
        ]

        print()
        print(
            f"Family {family.publication_id}"
        )

        print(
            f"  Children            : "
            f"{profile.child_count}"
        )

        print(
            f"  Row Capacity        : "
            f"{profile.child_row_capacity}"
        )

        print(
            f"  Child Rows          : "
            f"{profile.child_row_count}"
        )

        print(
            f"  Spouse Row Width    : "
            f"{profile.spouse_row_width:.1f} mm"
        )

        print(
            f"  Widest Child Row    : "
            f"{profile.widest_child_row_width:.1f} mm"
        )

        print(
            f"  Required Width      : "
            f"{profile.required_width:.1f} mm"
        )

        print(
            f"  Required Height     : "
            f"{profile.required_height:.1f} mm"
        )

        print(
            f"  Fits Chart Chunk    : "
            f"{profile.fits_single_chart_chunk}"
        )

        assert (
            profile.child_row_capacity
            == 5
        )

        assert (
            profile.child_row_count
            == expected_case["rows"]
        )

        assert (
            profile.required_height
            == expected_case["height"]
        )

        assert (
            profile.fits_single_chart_chunk
            == expected_case["fits"]
        )

    print()
    separator()
    print(
        "[PASS] Family Geometry Analyzer matches "
        "the expected boundary-case geometry."
    )
    separator()
    print()


if __name__ == "__main__":
    main()