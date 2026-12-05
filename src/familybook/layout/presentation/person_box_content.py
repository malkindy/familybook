"""
Family Book Layout Subsystem

Person Box Content.

Represents the prepared textual content displayed inside
one Person Box.

This object contains presentation-ready textual content
only.

It performs no geometry calculation, placement, Theme
loading, HTML generation, or rendering.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PersonBoxContent:
    """
    Prepared textual content for one Person Box.
    """

    publication_id: str

    display_name: str

    life_text: str | None
