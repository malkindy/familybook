"""
Family Book Layout Subsystem

Family Row Placement.

Represents the physical placement of one
Family Allocation Row within a Chart Area.

The row preserves Family Stream order while mapping
that order onto the physical RTL presentation direction.

It performs no placement calculation, relationship
routing, Theme loading, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.geometry.family_unit_placement import (
    FamilyUnitPlacement,
)


@dataclass(frozen=True)
class FamilyRowPlacement:
    """
    Physical placement of one Family allocation row.
    """

    families: tuple[
        FamilyUnitPlacement,
        ...,
    ]

    x: float
    y: float

    width: float
    height: float

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the number of placed Family Units.
        """

        return len(
            self.families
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
        Family Stream order.
        """

        return tuple(
            placement.family.publication_id
            for placement in self.families
        )
