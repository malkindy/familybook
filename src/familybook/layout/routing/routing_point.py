"""
Family Book Layout Subsystem

Routing Point.

Defines one immutable physical point used by relationship
routing.

Coordinates are expressed in millimetres.

This object contains geometry only.
It performs no routing, placement, Theme loading,
presentation, or rendering.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class RoutingPoint:
    """
    One physical routing point.
    """

    x: float
    y: float