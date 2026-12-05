"""
Family Book Layout Subsystem

Relationship Path.

Defines one immutable routed relationship path composed of
orthogonal segments.

The path contains geometry only.

It performs no placement, Theme loading, presentation,
rendering, or route calculation.
"""

from dataclasses import dataclass

from familybook.layout.routing.orthogonal_segment import (
    OrthogonalSegment,
)


@dataclass(frozen=True)
class RelationshipPath:
    """
    One routed relationship path.
    """

    relationship_type: str

    segments: tuple[
        OrthogonalSegment,
        ...,
    ]

    def __post_init__(self):

        if not self.relationship_type:
            raise ValueError(
                "relationship_type must not be empty"
            )

        if not self.segments:
            raise ValueError(
                "RelationshipPath must contain at least "
                "one OrthogonalSegment"
            )