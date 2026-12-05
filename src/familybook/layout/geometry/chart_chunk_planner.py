"""
Family Book Layout Subsystem

Chart Chunk Planner.

Plans consecutive Family geometry profiles into
horizontal Family Allocation Rows and then vertically
into one Chart Chunk.

The planner:

- preserves Family Stream order;
- uses FamilyRowAllocator for horizontal packing;
- uses ChartChunkAllocator for vertical packing;
- applies FAMILY_GAP between distinct Family Units;
- never skips a Family;
- stops when the next allocation row cannot fit in the
  current Chart Chunk.

It performs no page creation, final placement,
relationship routing, or rendering.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.chart_chunk import (
    ChartChunk,
)

from familybook.layout.geometry.chart_chunk_allocator import (
    ChartChunkAllocator,
)

from familybook.layout.geometry.family_row_allocator import (
    FamilyRowAllocator,
)

from familybook.layout.publication.model import (
    Family,
)


class ChartChunkPlanner:
    """
    Plans consecutive Family geometry profiles into
    one Chart Chunk.
    """

    def __init__(
        self,
        row_allocator: FamilyRowAllocator | None = None,
        chunk_allocator: ChartChunkAllocator | None = None,
    ) -> None:

        self._row_allocator = (
            row_allocator
            if row_allocator is not None
            else FamilyRowAllocator()
        )

        self._chunk_allocator = (
            chunk_allocator
            if chunk_allocator is not None
            else ChartChunkAllocator()
        )

    def plan(
        self,
        profiles: tuple[
            FamilyGeometryProfile,
            ...,
        ],
        families: dict[
            str,
            Family,
        ],
        available_width: float,
        available_height: float,
        family_gap: float,
    ) -> ChartChunk:
        """
        Plan the first Chart Chunk from consecutive
        Family geometry profiles.

        Profiles not accommodated by the returned chunk
        remain available for the next Chart Chunk.
        """

        if not profiles:

            raise ValueError(
                "profiles must contain at least one "
                "FamilyGeometryProfile"
            )

        rows = []

        profile_position = 0

        while profile_position < len(
            profiles
        ):

            remaining_profiles = profiles[
                profile_position:
            ]

            row = self._row_allocator.allocate(
                profiles=remaining_profiles,
                families=families,
                available_width=available_width,
                family_gap=family_gap,
            )

            candidate_rows = tuple(
                rows + [row]
            )

            try:

                candidate_chunk = (
                    self._chunk_allocator.allocate(
                        rows=candidate_rows,
                        available_height=available_height,
                        family_gap=family_gap,
                    )
                )

            except ValueError:

                if not rows:
                    raise

                break

            # If the candidate allocator could not retain
            # every proposed row, the new row belongs to
            # the next Chart Chunk.

            if (
                candidate_chunk.row_count
                != len(candidate_rows)
            ):

                break

            rows.append(
                row
            )

            profile_position += (
                row.family_count
            )

        if not rows:

            raise ValueError(
                "No Family allocation row fits within "
                "the Chart Chunk"
            )

        return self._chunk_allocator.allocate(
            rows=tuple(
                rows
            ),
            available_height=available_height,
            family_gap=family_gap,
        )