"""
Family Book Layout Subsystem

Geometry Scenario.

Defines one candidate physical geometry configuration
for Layout analysis.

A GeometryScenario is diagnostic configuration only.

It allows alternative geometry values to be evaluated
against the same Publication without modifying the
authoritative Theme.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class GeometryScenario:
    """
    Candidate geometry configuration used for comparative
    Layout analysis.
    """

    name: str

    chart_width: float
    chart_height: float

    box_width: float
    box_height: float

    spouse_gap: float
    sibling_gap: float
    generation_gap: float
    child_row_gap: float
    child_row_routing_corridor: float
    family_gap: float