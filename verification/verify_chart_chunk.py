#!/usr/bin/env python3

"""
Chart Chunk Verification.

Verifies the immutable ChartChunk model using
two pre-built FamilyAllocationRows.

This verification does not test vertical packing policy.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.geometry.chart_chunk import (
    ChartChunk,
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

    family_c = publication.families[
        "F-000024"
    ]

    row_1 = FamilyAllocationRow(
        families=(
            family_a,
            family_b,
        ),
        used_width=196.0,
        available_width=240.0,
        row_height=65.0,
    )

    row_2 = FamilyAllocationRow(
        families=(
            family_c,
        ),
        used_width=232.0,
        available_width=240.0,
        row_height=100.0,
    )

    chunk = ChartChunk(
        rows=(
            row_1,
            row_2,
        ),
        used_height=177.0,
        available_height=200.0,
    )

    separator()
    print("CHART CHUNK MODEL VERIFICATION")
    separator()

    print()
    print(
        f"Row Count        : "
        f"{chunk.row_count}"
    )

    print(
        f"Family Count     : "
        f"{chunk.family_count}"
    )

    print(
        f"Family IDs       : "
        f"{chunk.family_ids}"
    )

    print(
        f"Used Height      : "
        f"{chunk.used_height} mm"
    )

    print(
        f"Available Height : "
        f"{chunk.available_height} mm"
    )

    print(
        f"Remaining Height : "
        f"{chunk.remaining_height} mm"
    )

    assert chunk.row_count == 2

    assert chunk.family_count == 3

    assert chunk.family_ids == (
        "F-000004",
        "F-000018",
        "F-000024",
    )

    assert chunk.used_height == 177.0

    assert chunk.remaining_height == 23.0

    print()
    separator()
    print(
        "[PASS] Chart Chunk model created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()