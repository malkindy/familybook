"""
Family Book Layout Subsystem

Publication Placement.

Represents the complete physical placement of all
genealogical Branches belonging to one Publication.

A Publication Placement contains the ordered Branch
Placements produced by the geometry subsystem.

It performs no geometry analysis, allocation, placement
calculation, relationship routing, Theme loading,
presentation, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.geometry.branch_placement import (
    BranchPlacement,
)


@dataclass(frozen=True)
class PublicationPlacement:
    """
    Complete physical placement of one Publication.
    """

    branches: tuple[
        BranchPlacement,
        ...,
    ]

    @property
    def branch_count(
        self,
    ) -> int:
        """
        Return the number of placed genealogical Branches.
        """

        return len(
            self.branches
        )

    @property
    def chunk_count(
        self,
    ) -> int:
        """
        Return the total number of Chart Chunks across all
        placed Branches.
        """

        return sum(
            branch.chunk_count
            for branch in self.branches
        )

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the total number of placed Family Units.
        """

        return sum(
            branch.family_count
            for branch in self.branches
        )

    @property
    def family_ids(
        self,
    ) -> tuple[
        str,
        ...,
    ]:
        """
        Return all placed Family identifiers in Branch
        order and FamilyStream order within each Branch.
        """

        return tuple(
            family_id
            for branch in self.branches
            for family_id in branch.family_ids
        )