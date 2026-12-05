#!/usr/bin/env python3

"""
Family Geometry Profile Verification.

Verifies construction of the immutable per-Family
geometry analysis result model.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)


def separator():
    print("=" * 70)


def main():

    profile = FamilyGeometryProfile(
        family_id="F-000001",
        child_count=6,
        child_row_capacity=5,
        child_row_count=2,
        spouse_row_width=92.0,
        widest_child_row_width=232.0,
        required_width=232.0,
        required_height=100.0,
        fits_chart_width=True,
        fits_chart_height=True,
        fits_single_chart_chunk=True,
    )

    separator()
    print("FAMILY GEOMETRY PROFILE VERIFICATION")
    separator()

    print()
    print(f"Family             : {profile.family_id}")
    print(f"Children           : {profile.child_count}")
    print(f"Child Row Capacity : {profile.child_row_capacity}")
    print(f"Child Rows         : {profile.child_row_count}")
    print(f"Spouse Row Width   : {profile.spouse_row_width} mm")
    print(f"Widest Child Row   : {profile.widest_child_row_width} mm")
    print(f"Required Width     : {profile.required_width} mm")
    print(f"Required Height    : {profile.required_height} mm")
    print(f"Fits Width         : {profile.fits_chart_width}")
    print(f"Fits Height        : {profile.fits_chart_height}")
    print(
        f"Fits Chart Chunk   : "
        f"{profile.fits_single_chart_chunk}"
    )

    assert profile.family_id == "F-000001"
    assert profile.child_count == 6
    assert profile.child_row_capacity == 5
    assert profile.child_row_count == 2
    assert profile.required_width == 232.0
    assert profile.required_height == 100.0
    assert profile.fits_single_chart_chunk is True

    print()
    separator()
    print(
        "[PASS] Family Geometry Profile model "
        "created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()