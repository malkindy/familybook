"""
Family Book Layout Subsystem

Chart Chunk Allocator.

Allocates consecutive Family Allocation Rows vertically
into one Chart Chunk.

The allocator:

- preserves allocation-row order;
- applies FAMILY_GAP between successive physical rows;
- stops when the next consecutive row does not fit;
- never skips a row to search for a smaller one.

It performs no horizontal Family allocation, page
allocation, placement, routing, or rendering.
"""

from familybook.layout.geometry.chart_chunk import (
    ChartChunk,
)

from familybook.layout.geometry.family_allocation_row import (
    FamilyAllocationRow,
)


class ChartChunkAllocator:
    """
    Allocates consecutive Family Allocation Rows into
    one Chart Chunk.
    """

    def allocate(
        self,
        rows: tuple[
            FamilyAllocationRow,
            ...,
        ],
        available_height: float,
        family_gap: float,
    ) -> ChartChunk:
        """
        Allocate as many consecutive physical Family rows
        as fit within available_height.

        Allocation always begins with rows[0].

        The first row requires only its own height.

        Every additional row requires:

            FAMILY_GAP + row height
        """

        if available_height <= 0:

            raise ValueError(
                "available_height must be greater than zero"
            )

        if family_gap < 0:

            raise ValueError(
                "family_gap must not be negative"
            )

        if not rows:

            raise ValueError(
                "rows must contain at least one "
                "FamilyAllocationRow"
            )

        first_row = rows[0]

        if (
            first_row.row_height
            > available_height
        ):

            raise ValueError(
                "First Family allocation row does not fit "
                "within available Chart Chunk height"
            )

        allocated_rows = [
            first_row
        ]

        used_height = (
            first_row.row_height
        )

        for row in rows[1:]:

            additional_height = (
                family_gap
                + row.row_height
            )

            if (
                used_height
                + additional_height
                > available_height
            ):

                break

            allocated_rows.append(
                row
            )

            used_height += (
                additional_height
            )

        return ChartChunk(
            rows=tuple(
                allocated_rows
            ),
            used_height=used_height,
            available_height=available_height,
        )