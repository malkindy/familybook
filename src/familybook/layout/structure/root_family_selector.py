"""
Family Book Layout Subsystem

Root Family Selector

Selects the structural root Family of a
genealogical Branch.
"""

from familybook.layout.publication.model import (
    Family,
)

from familybook.layout.structure.branch import (
    Branch,
)


class RootFamilySelector:
    """
    Select the root Family of a Branch using
    previously calculated generation depths.

    The Family with the greatest descendant
    generation depth is selected.

    Where multiple Families have equal depth,
    preference is given to a Family whose spouses
    have no parent Family.

    A stable publication identifier provides the
    final deterministic tie-break.
    """

    def select(
        self,
        branch: Branch,
        depths: dict[str, int],
    ) -> Family:
        """
        Select and return the root Family.
        """

        if not branch.families:
            raise ValueError(
                "Cannot select a root Family "
                "from a Branch containing no Families."
            )

        candidates = sorted(
            branch.families,
            key=lambda family: family.publication_id,
        )

        return max(
            candidates,
            key=lambda family: (
                self._family_depth(
                    family,
                    depths,
                ),
                self._is_top_level_family(
                    family,
                ),
            ),
        )

    def _family_depth(
        self,
        family: Family,
        depths: dict[str, int],
    ) -> int:
        """
        Return the greatest generation depth
        belonging to either spouse of the Family.
        """

        spouse_depths: list[int] = []

        if family.father is not None:

            spouse_depths.append(
                depths[
                    family.father.publication_id
                ]
            )

        if family.mother is not None:

            spouse_depths.append(
                depths[
                    family.mother.publication_id
                ]
            )

        if not spouse_depths:
            return 0

        return max(
            spouse_depths
        )

    def _is_top_level_family(
        self,
        family: Family,
    ) -> bool:
        """
        Return True when neither spouse has a
        parent Family within the Publication graph.
        """

        father_top_level = (
            family.father is None
            or family.father.parent_family is None
        )

        mother_top_level = (
            family.mother is None
            or family.mother.parent_family is None
        )

        return (
            father_top_level
            and mother_top_level
        )