"""
Family Book Layout Subsystem

Family Row Placer.

Calculates physical Family Unit positions for one
Family Allocation Row.

The placer:

- preserves Family allocation order;
- maps that order onto the physical RTL direction;
- right-aligns the allocated row within the available
  horizontal row width;
- applies FAMILY_GAP only between adjacent Family Units;
- delegates internal Family Unit placement to
  FamilyUnitPlacer.

It performs no Family allocation, Chart Chunk planning,
relationship routing, Theme loading, or rendering.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.family_allocation_row import (
    FamilyAllocationRow,
)

from familybook.layout.geometry.family_row_placement import (
    FamilyRowPlacement,
)

from familybook.layout.geometry.family_unit_placer import (
    FamilyUnitPlacer,
)


class FamilyRowPlacer:
    """
    Calculate physical placement of one Family
    Allocation Row.
    """

    def __init__(
        self,
        family_unit_placer: FamilyUnitPlacer | None = None,
    ) -> None:

        self._family_unit_placer = (
            family_unit_placer
            if family_unit_placer is not None
            else FamilyUnitPlacer()
        )

    def place(
        self,
        row: FamilyAllocationRow,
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
    ) -> FamilyRowPlacement:
        """
        Place one allocated Family row.

        x and y identify the top-left origin of the
        available horizontal row area.

        The allocated row is right-aligned within its
        available width. Family allocation order is then
        mapped from right to left.
        """

        if child_row_routing_corridor < 0:
            raise ValueError(
                "child_row_routing_corridor must not be negative"
            )
        if family_gap < 0:
            raise ValueError(
                "family_gap must not be negative"
            )

        if not row.families:
            raise ValueError(
                "FamilyAllocationRow must contain at "
                "least one Family"
            )

        if row.used_width <= 0:
            raise ValueError(
                "FamilyAllocationRow used_width must be "
                "greater than zero"
            )

        if row.used_width > row.available_width:
            raise ValueError(
                "FamilyAllocationRow used_width exceeds "
                "available_width"
            )

        #
        # Physical row alignment.
        #
        # A single-Family row is centred within the
        # available Chart Area.
        #
        # Rows containing multiple Families remain
        # right-aligned for RTL presentation.
        #

        if len(row.families) == 1:

            row_x = (
                x
                + (
                    row.available_width
                    - row.used_width
                )
                / 2
            )

        else:

            row_x = (
                x
                + row.available_width
                - row.used_width
            )

        right_edge = (
            row_x
            + row.used_width
        )

        placements = []

        for family in row.families:

            profile = profiles.get(
                family.publication_id
            )

            if profile is None:
                raise ValueError(
                    "No FamilyGeometryProfile supplied "
                    f"for Family {family.publication_id}"
                )

            if profile.family_id != family.publication_id:
                raise ValueError(
                    "FamilyGeometryProfile does not belong "
                    f"to Family {family.publication_id}"
                )

            family_x = (
                right_edge
                - profile.required_width
            )

            placement = self._family_unit_placer.place(
                family=family,
                profile=profile,
                x=family_x,
                y=y,
                box_width=box_width,
                box_height=box_height,
                spouse_gap=spouse_gap,
                sibling_gap=sibling_gap,
                generation_gap=generation_gap,
                child_row_gap=child_row_gap,
                child_row_routing_corridor=(
                    child_row_routing_corridor
                ),
            )

            placements.append(
                placement
            )

            right_edge = (
                family_x
                - family_gap
            )

        expected_left_edge = row_x

        if placements:
            actual_left_edge = min(
                placement.x
                for placement in placements
            )

            if abs(
                actual_left_edge
                - expected_left_edge
            ) > 1e-9:
                raise ValueError(
                    "FamilyAllocationRow geometry does not "
                    "match supplied Family profiles and "
                    "family_gap"
                )

        return FamilyRowPlacement(
            families=tuple(
                placements
            ),
            x=row_x,
            y=y,
            width=row.used_width,
            height=row.row_height,
        )
