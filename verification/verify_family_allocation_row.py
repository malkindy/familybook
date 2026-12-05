#!/usr/bin/env python3

"""
Family Allocation Row Verification.

Verifies the immutable horizontal Family allocation
row model using real Families from the demo Publication.

This verification does not test packing policy.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.geometry.family_allocation_row import (
    FamilyAllocationRow,
)


def separator():
    print("=" * 70)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    family_a = publication.families[
        "F-000004"
    ]

    family_b = publication.families[
        "F-000018"
    ]

    row = FamilyAllocationRow(
        families=(
            family_a,
            family_b,
        ),
        used_width=196.0,
        available_width=240.0,
        row_height=65.0,
    )

    separator()
    print("FAMILY ALLOCATION ROW VERIFICATION")
    separator()

    print()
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
        f"{row.used_width} mm"
    )

    print(
        f"Available Width : "
        f"{row.available_width} mm"
    )

    print(
        f"Remaining Width : "
        f"{row.remaining_width} mm"
    )

    print(
        f"Row Height      : "
        f"{row.row_height} mm"
    )

    assert row.family_count == 2

    assert row.family_ids == (
        "F-000004",
        "F-000018",
    )

    assert row.used_width == 196.0

    assert row.remaining_width == 44.0

    assert row.row_height == 65.0

    print()
    separator()
    print(
        "[PASS] Family Allocation Row model "
        "created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()