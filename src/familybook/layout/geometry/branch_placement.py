"""
Family Book Layout Subsystem

Branch Placement.

Represents the complete physical placement of one
genealogical Branch across one or more Chart Chunks.

Each Chart Chunk Placement represents one consecutive
portion of the Branch FamilyStream.

The Branch Placement:

- preserves FamilyStream order;
- contains every placed Family exactly once;
- records the ordered Chart Chunk placements required
  by the Branch.

It performs no geometry analysis, allocation,
placement calculation, routing, Theme loading,
page creation, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.geometry.chart_chunk_placement import (
    ChartChunkPlacement,
)


@dataclass(frozen=True)
class BranchPlacement:
    """
    Complete ordered physical placement of one Branch.
    """

    chunks: tuple[
        ChartChunkPlacement,
        ...,
    ]

    @property
    def chunk_count(
        self,
    ) -> int:
        """
        Return the number of Chart Chunks required by
        the Branch.
        """

        return len(
            self.chunks
        )

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the total number of placed Family Units.
        """

        return sum(
            chunk.family_count
            for chunk in self.chunks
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
        FamilyStream order across all Chart Chunks.
        """

        return tuple(
            family_id
            for chunk in self.chunks
            for family_id in chunk.family_ids
        )