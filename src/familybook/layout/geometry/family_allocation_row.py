"""
Family Book Layout Subsystem

Family Allocation Row.

Represents one horizontal row of consecutive Family Units
allocated within a Chart Area.

The row records allocation geometry only.

It performs no Family geometry calculation, Chart Chunk
allocation, placement, page creation, routing, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.publication.model import (
    Family,
)


@dataclass(frozen=True)
class FamilyAllocationRow:
    """
    Horizontal allocation row containing one or more
    consecutive Family Units.
    """

    families: tuple[
        Family,
        ...,
    ]

    used_width: float

    available_width: float

    row_height: float

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the number of Families in the row.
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
        Return the ordered Publication Family identifiers.
        """

        return tuple(
            family.publication_id
            for family in self.families
        )

    @property
    def remaining_width(
        self,
    ) -> float:
        """
        Return unused horizontal Chart Area.
        """

        return (
            self.available_width
            - self.used_width
        )