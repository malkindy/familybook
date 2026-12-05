"""
Family Book Layout Subsystem

Chart Chunk Placement.

Represents the physical placement of one Chart Chunk.

A Chart Chunk Placement contains the physical Family
Row Placements accepted into that Chart Chunk.

It performs no placement calculation, allocation,
relationship routing, Theme loading, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.geometry.family_row_placement import (
    FamilyRowPlacement,
)


@dataclass(frozen=True)
class ChartChunkPlacement:
    """
    Physical placement of one Chart Chunk.
    """

    rows: tuple[
        FamilyRowPlacement,
        ...,
    ]

    x: float
    y: float

    width: float
    height: float

    @property
    def row_count(
        self,
    ) -> int:
        """
        Return the number of placed Family rows.
        """

        return len(
            self.rows
        )

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the total number of placed Family Units.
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
        Return Family identifiers in preserved
        Chart Chunk order.
        """

        return tuple(
            family_id
            for row in self.rows
            for family_id in row.family_ids
        )