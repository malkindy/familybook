"""
Family Book Layout Subsystem

Chart Chunk.

Represents consecutive Family Allocation Rows assigned
to one chartable physical area.

A Chart Chunk records:

- its horizontal Family allocation rows;
- the vertical space consumed by those rows;
- the available chartable height.

CHART.FAMILY_GAP is applied by the allocator between
successive physical Family allocation rows.

The Chart Chunk itself performs no allocation,
placement, routing, page creation, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.geometry.family_allocation_row import (
    FamilyAllocationRow,
)


@dataclass(frozen=True)
class ChartChunk:
    """
    Consecutive Family Allocation Rows occupying one
    chartable physical area.
    """

    rows: tuple[
        FamilyAllocationRow,
        ...,
    ]

    used_height: float

    available_height: float

    @property
    def row_count(
        self,
    ) -> int:
        """
        Return the number of physical Family allocation
        rows in the Chart Chunk.
        """

        return len(
            self.rows
        )

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the total number of Family Units contained
        in the Chart Chunk.
        """

        return sum(
            row.family_count
            for row in self.rows
        )

    @property
    def family_ids(
        self,
    ) -> tuple[
        str,
        ...,
    ]:
        """
        Return Family identifiers in allocation order.
        """

        return tuple(
            family_id
            for row in self.rows
            for family_id in row.family_ids
        )

    @property
    def remaining_height(
        self,
    ) -> float:
        """
        Return unused vertical chartable space.
        """

        return (
            self.available_height
            - self.used_height
        )