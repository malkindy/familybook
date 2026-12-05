"""
Family Book Layout Subsystem

Family Routing.

Defines the immutable routing result for one Family Unit.

A FamilyRouting groups the relationship paths calculated
for one placed Family Unit.

It contains routing results only.

It performs no placement, Theme loading, HTML generation,
rendering, or route calculation.
"""

from dataclasses import dataclass

from familybook.layout.routing.relationship_path import (
    RelationshipPath,
)


@dataclass(frozen=True)
class FamilyRouting:
    """
    Complete relationship routing result for one Family.
    """

    family_id: str

    paths: tuple[
        RelationshipPath,
        ...,
    ]

    def __post_init__(self):

        if not self.family_id:
            raise ValueError(
                "family_id must not be empty"
            )