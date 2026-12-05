"""
Family Book Layout Subsystem

Publication Routing.

Represents the complete ordered relationship-routing result
for one Publication.

The object contains one FamilyRouting result for every
physically placed Family Unit.

It performs no routing calculation, placement, Theme loading,
presentation, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.routing.family_routing import (
    FamilyRouting,
)


@dataclass(frozen=True)
class PublicationRouting:
    """
    Complete ordered routing result for one Publication.
    """

    families: tuple[
        FamilyRouting,
        ...,
    ]

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the number of routed Families.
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
        Return routed Family identifiers in preserved
        Publication placement order.
        """

        return tuple(
            routing.family_id
            for routing in self.families
        )