from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class FamilyTreeContent:
    """
    Publisher runtime content for the Family Tree section.

    The content preserves the completed Layout HTML together
    with the structured Person occurrence information required
    by later Publisher pagination and index generation.
    """

    html: str
    stylesheet: str
    body_html: str
    family_ids: tuple[str, ...]
    chunk_count: int
    person_occurrences: tuple[Any, ...]
    page_width: float
    page_height: float
    footer_x: float
    footer_y: float
    footer_width: float
    footer_height: float
    chart_x: float
    chart_y: float
    chart_width: float
    chart_height: float