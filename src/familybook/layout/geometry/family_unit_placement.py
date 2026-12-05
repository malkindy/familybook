"""
Family Book Layout Subsystem

Family Unit Placement.

Represents the physical placement of one Family Unit
within a Chart Area.

The placement contains positioned Person Box occurrences
for the spouses and children.

It performs no placement calculation, routing,
Theme loading, content formatting, or rendering.
"""

from dataclasses import dataclass

from familybook.layout.geometry.person_box_placement import (
    PersonBoxPlacement,
)

from familybook.layout.publication.model import (
    Family,
)


@dataclass(frozen=True)
class FamilyUnitPlacement:
    """
    Physical placement of one Family occurrence.
    """

    family: Family

    x: float
    y: float

    width: float
    height: float

    husband: PersonBoxPlacement
    wife: PersonBoxPlacement

    children: tuple[
        PersonBoxPlacement,
        ...,
    ]