#!/usr/bin/env python3

"""
Family Row Allocator Verification.

Verifies that consecutive FamilyGeometryProfiles are
allocated left-to-right into one horizontal row while:

- preserving order;
- applying FAMILY_GAP;
- stopping at the first Family that does not fit;
- never skipping ahead.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.family_row_allocator import (
    FamilyRowAllocator,
)


def separator():
    print("=" * 70)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    geometry_analyzer = FamilyGeometryAnalyzer()
    row_allocator = FamilyRowAllocator()

    chart_width = 240.0
    chart_height = 138.0

    box_width = 40.0
    box_height = 25.0

    spouse_gap = 12.0
    sibling_gap = 8.0
    generation_gap = 15.0
    child_row_gap = 10.0

    family_gap = 12.0

    family_a = publication.families[
        "F-000004"
    ]

    family_b = publication.families[
        "F-000004"
    ]

    family_c = publication.families[
        "F-000018"
    ]

    profile_a = geometry_analyzer.analyze(
        family=family_a,
        chart_width=chart_width,
        chart_height=chart_height,
        box_width=box_width,
        box_height=box_height,
        spouse_gap=spouse_gap,
        sibling_gap=sibling_gap,
        generation_gap=generation_gap,
        child_row_gap=child_row_gap,
    )

    profile_b = geometry_analyzer.analyze(
        family=family_b,
        chart_width=chart_width,
        chart_height=chart_height,
        box_width=box_width,
        box_height=box_height,
        spouse_gap=spouse_gap,
        sibling_gap=sibling_gap,
        generation_gap=generation_gap,
        child_row_gap=child_row_gap,
    )

    profile_c = geometry_analyzer.analyze(
        family=family_c,
        chart_width=chart_width,
        chart_height=chart_height,
        box_width=box_width,
        box_height=box_height,
        spouse_gap=spouse_gap,
        sibling_gap=sibling_gap,
        generation_gap=generation_gap,
        child_row_gap=child_row_gap,
    )

    row = row_allocator.allocate(
        profiles=(
            profile_a,
            profile_b,
            profile_c,
        ),
        families=publication.families,
        available_width=chart_width,
        family_gap=family_gap,
    )

    separator()
    print("FAMILY ROW ALLOCATOR VERIFICATION")
    separator()

    print()
    print(
        f"Available Width : "
        f"{chart_width} mm"
    )

    print(
        f"Family Gap      : "
        f"{family_gap} mm"
    )

    print()
    print("INPUT FAMILY WIDTHS")
    print("-" * 70)

    print(
        f"A : {profile_a.required_width:.1f} mm"
    )

    print(
        f"B : {profile_b.required_width:.1f} mm"
    )

    print(
        f"C : {profile_c.required_width:.1f} mm"
    )

    print()
    print("ALLOCATED ROW")
    print("-" * 70)

    print(
        f"Family Count    : "
        f"{row.family_count}"
    )

    print(
        f"Family IDs      : "
        f"{row.family_ids}"
    )

    print(
        f"Used Width      : "
        f"{row.used_width:.1f} mm"
    )

    print(
        f"Remaining Width : "
        f"{row.remaining_width:.1f} mm"
    )

    print(
        f"Row Height      : "
        f"{row.row_height:.1f} mm"
    )

    expected_used_width = (
        profile_a.required_width
        + family_gap
        + profile_b.required_width
    )

    assert row.family_count == 2

    assert row.family_ids == (
        "F-000004",
        "F-000004",
    )

    assert (
        row.used_width
        == expected_used_width
    )

    assert (
        row.row_height
        == max(
            profile_a.required_height,
            profile_b.required_height,
        )
    )

    print()
    separator()
    print(
        "[PASS] Family Row Allocator preserves order, "
        "applies FAMILY_GAP, and stops at the first "
        "Family that does not fit."
    )
    separator()
    print()


if __name__ == "__main__":
    main()