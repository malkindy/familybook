"""
Family Book Layout Subsystem

Chart Chunk Placer.

Calculates physical placement of the Family rows
contained within one Chart Chunk.

The placer:

- preserves Chart Chunk row order;
- places rows from top to bottom;
- applies FAMILY_GAP between successive physical rows;
- delegates horizontal Family placement to
  FamilyRowPlacer.

It performs no Chart Chunk allocation, page allocation,
relationship routing, Theme loading, or rendering.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.chart_chunk import (
    ChartChunk,
)

from familybook.layout.geometry.chart_chunk_placement import (
    ChartChunkPlacement,
)

from familybook.layout.geometry.family_row_placer import (
    FamilyRowPlacer,
)


class ChartChunkPlacer:
    """
    Calculate physical placement of one Chart Chunk.
    """

    def __init__(
        self,
        family_row_placer: FamilyRowPlacer | None = None,
    ) -> None:

        self._family_row_placer = (
            family_row_placer
            if family_row_placer is not None
            else FamilyRowPlacer()
        )

    def place(
        self,
        chunk: ChartChunk,
        profiles: dict[
            str,
            FamilyGeometryProfile,
        ],
        x: float,
        y: float,
        box_width: float,
        box_height: float,
        spouse_gap: float,
        sibling_gap: float,
        generation_gap: float,
        child_row_gap: float,
        child_row_routing_corridor: float,
        family_gap: float,
    ) -> ChartChunkPlacement:
        """
        Place all Family rows in one Chart Chunk.

        x and y identify the top-left origin of the
        Chart Chunk.

        Rows are placed from top to bottom.

        FAMILY_GAP is used both:

        - horizontally between adjacent Family Units;
        - vertically between successive physical
          Family rows.

        This matches the allocation geometry already
        recorded by ChartChunk.
        """
        if child_row_routing_corridor < 0:

            raise ValueError(
                "child_row_routing_corridor must not be negative"
            )
        if family_gap < 0:

            raise ValueError(
                "family_gap must not be negative"
            )

        if not chunk.rows:

            raise ValueError(
                "ChartChunk must contain at least one "
                "Family Allocation Row"
            )

        row_placements = []

        current_y = y

        for row in chunk.rows:

            row_placement = (
                self._family_row_placer.place(
                    row=row,
                    profiles=profiles,
                    x=x,
                    y=current_y,
                    box_width=box_width,
                    box_height=box_height,
                    spouse_gap=spouse_gap,
                    sibling_gap=sibling_gap,
                    generation_gap=generation_gap,
                    child_row_gap=child_row_gap,
                    child_row_routing_corridor=(
                        child_row_routing_corridor
                    ),
                    family_gap=family_gap,
                )
            )

            row_placements.append(
                row_placement
            )

            current_y += (
                row.row_height
                + family_gap
            )

        height = (
            sum(
                row.height
                for row in row_placements
            )
            + (
                max(
                    0,
                    len(row_placements) - 1,
                )
                * family_gap
            )
        )

        #
        # Placement geometry must agree with the
        # allocation geometry already calculated for
        # the Chart Chunk.
        #

        if abs(
            height
            - chunk.used_height
        ) > 1e-9:

            raise ValueError(
                "ChartChunk placement height does not "
                "match allocated ChartChunk used_height"
            )

        width = max(
            row.width
            for row in row_placements
        )

        return ChartChunkPlacement(
            rows=tuple(
                row_placements
            ),
            x=x,
            y=y,
            width=width,
            height=height,
        )