"""
Family Book Layout Subsystem

Branch Placer.

Places a complete Branch FamilyStream across one or
more Chart Chunks.

The placer:

- preserves FamilyStream order;
- repeatedly plans the next Chart Chunk;
- physically places each planned Chart Chunk;
- advances through the FamilyStream without skipping
  or duplicating Families;
- returns one complete BranchPlacement.

It performs no branch discovery, Theme loading,
relationship routing, page creation, or rendering.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.branch_placement import (
    BranchPlacement,
)

from familybook.layout.geometry.chart_chunk_placer import (
    ChartChunkPlacer,
)

from familybook.layout.geometry.chart_chunk_planner import (
    ChartChunkPlanner,
)

from familybook.layout.publication.model import (
    Family,
)


class BranchPlacer:
    """
    Place one complete ordered FamilyStream across one
    or more Chart Chunks.
    """

    def __init__(
        self,
        chart_chunk_planner: ChartChunkPlanner | None = None,
        chart_chunk_placer: ChartChunkPlacer | None = None,
    ) -> None:

        self._chart_chunk_planner = (
            chart_chunk_planner
            if chart_chunk_planner is not None
            else ChartChunkPlanner()
        )

        self._chart_chunk_placer = (
            chart_chunk_placer
            if chart_chunk_placer is not None
            else ChartChunkPlacer()
        )

    def place(
        self,
        profiles: tuple[
            FamilyGeometryProfile,
            ...,
        ],
        families: dict[
            str,
            Family,
        ],
        chart_x: float,
        chart_y: float,
        chart_width: float,
        chart_height: float,
        box_width: float,
        box_height: float,
        spouse_gap: float,
        sibling_gap: float,
        generation_gap: float,
        child_row_gap: float,
        child_row_routing_corridor: float,
        family_gap: float,
    ) -> BranchPlacement:
        """
        Place all Families represented by profiles.

        profiles must already be in authoritative
        FamilyStream order.
        """

        if not profiles:

            raise ValueError(
                "profiles must contain at least one "
                "FamilyGeometryProfile"
            )

        if chart_width <= 0:

            raise ValueError(
                "chart_width must be greater than zero"
            )

        if chart_height <= 0:

            raise ValueError(
                "chart_height must be greater than zero"
            )

        profile_lookup = {
            profile.family_id: profile
            for profile in profiles
        }

        chunks = []

        position = 0

        while position < len(
            profiles
        ):

            remaining_profiles = (
                profiles[position:]
            )

            chunk = (
                self._chart_chunk_planner.plan(
                    profiles=remaining_profiles,
                    families=families,
                    available_width=chart_width,
                    available_height=chart_height,
                    family_gap=family_gap,
                )
            )

            if chunk.family_count <= 0:

                raise RuntimeError(
                    "ChartChunkPlanner produced an empty "
                    "Chart Chunk"
                )

            placement = (
                self._chart_chunk_placer.place(
                    chunk=chunk,
                    profiles=profile_lookup,
                    x=chart_x,
                    y=chart_y,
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

            chunks.append(
                placement
            )

            position += (
                chunk.family_count
            )

        result = BranchPlacement(
            chunks=tuple(
                chunks
            ),
        )

        #
        # Defensive integrity verification.
        #
        # The placed Family sequence must be identical to
        # the supplied authoritative FamilyStream sequence.
        #

        expected_ids = tuple(
            profile.family_id
            for profile in profiles
        )

        if result.family_ids != expected_ids:

            raise RuntimeError(
                "Branch placement does not preserve "
                "FamilyStream order"
            )

        if result.family_count != len(
            profiles
        ):

            raise RuntimeError(
                "Branch placement Family count does not "
                "match FamilyStream"
            )

        return result