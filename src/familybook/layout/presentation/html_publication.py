"""
Family Book Layout Subsystem

HTML Publication.

Represents the result of presenting one complete
PublicationPlacement as HTML.

This object contains the generated HTML together with
presentation counts that allow the result to be audited.

It performs no geometry calculation, placement,
relationship routing, Theme loading, file writing,
or Prince rendering.
"""

from dataclasses import dataclass
from familybook.layout.presentation.published_person_occurrence import (
    PublishedPersonOccurrence,
)


@dataclass(frozen=True)
class HtmlPublication:
    """
    Complete HTML presentation result.
    """

    html: str
    stylesheet: str
    body_html: str
    page_width: float
    page_height: float

    chart_x: float
    chart_y: float
    chart_width: float
    chart_height: float

    footer_x: float
    footer_y: float
    footer_width: float
    footer_height: float
    family_ids: tuple[
        str,
        ...,
    ]

    chunk_count: int

    person_occurrences: tuple[
        PublishedPersonOccurrence,
        ...,
    ]

    @property
    def family_count(
        self,
    ) -> int:
        """
        Return the number of rendered Family Units.
        """

        return len(
            self.family_ids
        )

    @property
    def unique_family_count(
        self,
    ) -> int:
        """
        Return the number of unique rendered Families.
        """

        return len(
            set(
                self.family_ids
            )
        )