"""
Family Book Layout Subsystem

Genealogical Branch

Defines the structural representation of an
independent genealogical branch.
"""

from dataclasses import dataclass

from familybook.layout.publication.model import (
    Family,
    Person,
)


@dataclass(frozen=True)
class Branch:
    """
    Independent genealogical branch.

    Represents one maximal connected component
    of Persons and Families within a Publication.
    """

    persons: tuple[Person, ...]
    families: tuple[Family, ...]