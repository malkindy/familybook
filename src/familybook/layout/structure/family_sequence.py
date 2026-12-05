"""
Family Book Layout Subsystem

Relationship-Aware Family Sequence Models.

Defines the Layout-side representation used to preserve
authoritative child order while grouping descendant Family
occurrences belonging to the same child.
"""

from dataclasses import dataclass

from familybook.layout.publication.model import (
    Family,
    Person,
)


@dataclass(frozen=True)
class ChildFamilyGroup:
    """
    Descendant Family grouping for one child.

    The child is represented once in the sequencing model.

    descendant_families contains all Families in which that
    child participates as a spouse in the descendant context.

    An empty tuple represents a leaf child.
    """

    child: Person

    descendant_families: tuple[
        Family,
        ...,
    ]


@dataclass(frozen=True)
class RelationshipAwareFamilySequence:
    """
    Relationship-aware descendant sequence for one
    parent Family.

    child_groups preserves the authoritative child order
    of the parent Family.

    Each ChildFamilyGroup contains all descendant Families
    associated with that child before sequencing proceeds
    to the next child.
    """

    parent_family: Family

    child_groups: tuple[
        ChildFamilyGroup,
        ...,
    ]