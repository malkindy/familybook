"""
Family Book Layout Subsystem

Person Box Placement.

Represents one physically positioned Person Box within
a Chart Area.

Coordinates and dimensions are expressed in millimetres.

This model performs no placement calculation, routing,
Theme loading, content formatting, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.publication.model import (
    Person,
)


@dataclass(frozen=True)
class PersonBoxPlacement:
    """
    Physical placement of one published Person occurrence.
    """

    person: Person

    family_id: str
    role: str
    destination_id: str

    x: float
    y: float

    width: float
    height: float