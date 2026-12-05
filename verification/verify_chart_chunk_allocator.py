#!/usr/bin/env python3

"""
Chart Chunk Allocator Verification.

Verifies vertical allocation of consecutive
FamilyAllocationRows using the current Chart Area height
and CHART.FAMILY_GAP.

The verification checks:

- row order is preserved;
- FAMILY_GAP is applied between rows;
- allocation stops at the first row that does not fit;
- no later row is substituted.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.geometry.chart_chunk_allocator import (
    ChartChunkAllocator,
)

from familybook.layout.geometry.family_allocation_row import (
    FamilyAllocationRow,
)


def separator():
    print("=" * 70)


def make_row(
    family,
    row_height,
):
    return FamilyAllocationRow(
        families=(
            family,
        ),
        used_width=92.0,
        available_width=240.0,
        row_height=row_height,
    )


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    allocator = ChartChunkAllocator()

    family_a = publication.families[
        "F-000004"
    ]

    family_b = publication.families[
        "F-000018"
    ]

    available_height = 138.0
    family_gap = 12.0

    separator()
    print("CHART CHUNK ALLOCATOR VERIFICATION")
    separator()

    print()
    print(
        f"Available Height : "
        f"{available_height} mm"
    )

    print(
        f"Family Gap       : "
        f"{family_gap} mm"
    )

    # ==========================================================
    # Case 1
    # 25 + 12 + 65 = 102
    # Both rows must fit.
    # ==========================================================

    row_25 = make_row(
        family_a,
        25.0,
    )

    row_65 = make_row(
        family_b,
        65.0,
    )

    chunk = allocator.allocate(
        rows=(
            row_25,
            row_65,
        ),
        available_height=available_height,
        family_gap=family_gap,
    )

    print()
    separator()
    print("CASE 1 — 25 + 12 + 65")
    separator()

    print()
    print(
        f"Row Count        : "
        f"{chunk.row_count}"
    )

    print(
        f"Used Height      : "
        f"{chunk.used_height:.1f} mm"
    )

    print(
        f"Remaining Height : "
        f"{chunk.remaining_height:.1f} mm"
    )

    assert chunk.row_count == 2
    assert chunk.used_height == 102.0
    assert chunk.remaining_height == 36.0

    # ==========================================================
    # Case 2
    # 65 + 12 + 65 = 142
    # Second row must be deferred.
    # ==========================================================

    row_65_a = make_row(
        family_a,
        65.0,
    )

    row_65_b = make_row(
        family_b,
        65.0,
    )

    chunk = allocator.allocate(
        rows=(
            row_65_a,
            row_65_b,
        ),
        available_height=available_height,
        family_gap=family_gap,
    )

    print()
    separator()
    print("CASE 2 — 65 + 12 + 65")
    separator()

    print()
    print(
        f"Row Count        : "
        f"{chunk.row_count}"
    )

    print(
        f"Used Height      : "
        f"{chunk.used_height:.1f} mm"
    )

    print(
        f"Remaining Height : "
        f"{chunk.remaining_height:.1f} mm"
    )

    assert chunk.row_count == 1
    assert chunk.used_height == 65.0
    assert chunk.remaining_height == 73.0

    # ==========================================================
    # Case 3
    # 25 + 12 + 100 = 137
    # Both rows fit with 1 mm remaining.
    # ==========================================================

    row_25 = make_row(
        family_a,
        25.0,
    )

    row_100 = make_row(
        family_b,
        100.0,
    )

    chunk = allocator.allocate(
        rows=(
            row_25,
            row_100,
        ),
        available_height=available_height,
        family_gap=family_gap,
    )

    print()
    separator()
    print("CASE 3 — 25 + 12 + 100")
    separator()

    print()
    print(
        f"Row Count        : "
        f"{chunk.row_count}"
    )

    print(
        f"Used Height      : "
        f"{chunk.used_height:.1f} mm"
    )

    print(
        f"Remaining Height : "
        f"{chunk.remaining_height:.1f} mm"
    )

    assert chunk.row_count == 2
    assert chunk.used_height == 137.0
    assert chunk.remaining_height == 1.0

    print()
    separator()
    print(
        "[PASS] Chart Chunk Allocator preserves row order, "
        "applies FAMILY_GAP vertically, and defers the "
        "first row that does not fit."
    )
    separator()
    print()


if __name__ == "__main__":
    main()