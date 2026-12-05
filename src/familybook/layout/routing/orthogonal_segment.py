"""
Family Book Layout Subsystem

Orthogonal Segment.

Defines one immutable horizontal or vertical segment used by
relationship routing.

A segment must be orthogonal. Diagonal segments are invalid.
"""

from dataclasses import dataclass

from familybook.layout.routing.routing_point import (
    RoutingPoint,
)


@dataclass(frozen=True)
class OrthogonalSegment:
    """
    One horizontal or vertical routing segment.
    """

    start: RoutingPoint
    end: RoutingPoint

    def __post_init__(self):

        horizontal = (
            self.start.y
            == self.end.y
        )

        vertical = (
            self.start.x
            == self.end.x
        )

        if not (
            horizontal
            or vertical
        ):
            raise ValueError(
                "OrthogonalSegment must be horizontal "
                "or vertical"
            )