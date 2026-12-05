"""
Family Book Layout Subsystem

Family Stream.

Defines the ordered Family stream produced for
presentation planning of one Branch.

The stream contains each emitted Family exactly once.

It contains no geometry, Chart Chunk allocation,
placement, spacing, or routing information.
"""

from dataclasses import dataclass

from familybook.layout.publication.model import (
    Family,
)


@dataclass(frozen=True)
class FamilyStream:
    """
    Ordered presentation stream of Families belonging
    to one Branch.
    """

    families: tuple[
        Family,
        ...,
    ]

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the number of Families in the stream.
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