"""
Family Book Layout Subsystem

Publication Placer.

Places all prepared Branch FamilyStreams belonging to one
Publication.

The placer:

- preserves Branch order;
- delegates each Branch to BranchPlacer;
- combines the resulting BranchPlacements into one
  PublicationPlacement;
- verifies that no Family is omitted or duplicated.

It performs no branch discovery, FamilyStream construction,
geometry analysis, Theme loading, relationship routing,
presentation, or rendering.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.branch_placer import (
    BranchPlacer,
)

from familybook.layout.geometry.publication_placement import (
    PublicationPlacement,
)

from familybook.layout.publication.model import (
    Family,
)


class PublicationPlacer:
    """
    Place all prepared Branch FamilyStreams belonging to
    one Publication.
    """

    def __init__(
        self,
        branch_placer: BranchPlacer | None = None,
    ) -> None:

        self._branch_placer = (
            branch_placer
            if branch_placer is not None
            else BranchPlacer()
        )

    def place(
        self,
        branch_profiles: tuple[
            tuple[
                FamilyGeometryProfile,
                ...,
            ],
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
    ) -> PublicationPlacement:
        """
        Place every prepared Branch.

        Each tuple in branch_profiles represents one
        authoritative Branch FamilyStream in its already
        established Family order.
        """

        if not branch_profiles:

            raise ValueError(
                "branch_profiles must contain at least "
                "one Branch"
            )

        placements = []

        expected_ids = []

        for profiles in branch_profiles:

            if not profiles:

                raise ValueError(
                    "Each Branch must contain at least "
                    "one FamilyGeometryProfile"
                )

            branch_placement = (
                self._branch_placer.place(
                    profiles=profiles,
                    families=families,
                    chart_x=chart_x,
                    chart_y=chart_y,
                    chart_width=chart_width,
                    chart_height=chart_height,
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

            placements.append(
                branch_placement
            )

            expected_ids.extend(
                profile.family_id
                for profile in profiles
            )

        result = PublicationPlacement(
            branches=tuple(
                placements
            ),
        )

        expected_ids = tuple(
            expected_ids
        )

        #
        # Complete sequence must survive unchanged.
        #

        if result.family_ids != expected_ids:

            raise RuntimeError(
                "Publication placement does not preserve "
                "the supplied Branch Family sequences"
            )

        #
        # No Family may disappear.
        #

        if result.family_count != len(
            expected_ids
        ):

            raise RuntimeError(
                "Publication placement Family count does "
                "not match supplied Family profiles"
            )

        #
        # A Family may belong to only one Branch.
        #

        if len(
            set(
                result.family_ids
            )
        ) != result.family_count:

            raise RuntimeError(
                "Publication placement contains duplicate "
                "Family identifiers"
            )

        return result