"""
Family Book Layout Subsystem

Relationship-Aware Family Sequencer.

Builds a Layout-side Family sequence for one parent Family
using the existing Publication Family structure together
with Generation Index provenance.

The sequencer:

- preserves the parent Family's existing child order;
- groups all descendant Families associated with each child;
- does not use traversal discovery order as presentation order;
- does not perform page allocation, geometry, placement,
  spacing, or routing.
"""

from familybook.layout.publication.model import (
    Family,
)

from familybook.layout.structure.family_sequence import (
    ChildFamilyGroup,
    RelationshipAwareFamilySequence,
)

from familybook.layout.structure.generation_index import (
    GenerationIndex,
)


class FamilySequencer:
    """
    Builds relationship-aware Family sequences.
    """

    def build(
        self,
        parent_family: Family,
        generation_index: GenerationIndex,
        families: dict[str, Family],
    ) -> RelationshipAwareFamilySequence:
        """
        Build the relationship-aware sequence for one
        parent Family.

        The order of child_groups follows the existing
        parent_family.children sequence.

        All CHILD_TO_SPOUSE_FAMILY occurrences belonging
        to a child are grouped before processing moves to
        the next child.
        """

        child_groups = []

        for child in parent_family.children:

            descendant_families = []

            seen_family_ids = set()

            for occurrence in (
                generation_index.family_occurrences
            ):

                if (
                    occurrence.source_family_id
                    != parent_family.publication_id
                ):
                    continue

                if (
                    occurrence.source_person_id
                    != child.publication_id
                ):
                    continue

                if (
                    occurrence.transition_type
                    != "CHILD_TO_SPOUSE_FAMILY"
                ):
                    continue

                if (
                    occurrence.family_id
                    in seen_family_ids
                ):
                    continue

                family = families.get(
                    occurrence.family_id
                )

                if family is None:
                    continue

                seen_family_ids.add(
                    occurrence.family_id
                )

                descendant_families.append(
                    family
                )

            child_groups.append(
                ChildFamilyGroup(
                    child=child,
                    descendant_families=tuple(
                        descendant_families
                    ),
                )
            )

        return RelationshipAwareFamilySequence(
            parent_family=parent_family,
            child_groups=tuple(
                child_groups
            ),
        )