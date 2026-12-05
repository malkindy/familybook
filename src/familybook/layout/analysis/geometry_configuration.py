"""
Family Book Layout Subsystem

Geometry Configuration.

Defines the physical geometry inputs used by layout analysis.

The configuration is independent of Theme loading. Values may
therefore originate from an active Theme or from a temporary
simulation scenario.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class GeometryConfiguration:
    """
    Physical geometry inputs used for Family analysis.

    All dimensions are expressed in millimetres.
    """

    chart_width: float
    chart_height: float

    box_width: float
    box_height: float

    spouse_gap: float
    sibling_gap: float

    generation_gap: float
    child_row_gap: float
    child_row_routing_corridor: float