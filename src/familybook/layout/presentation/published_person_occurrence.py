"""
Family Book Layout Subsystem

Published Person Occurrence.

Represents one published Person occurrence exposed by
the Layout presentation result for consumption by
publication-level capabilities.

This model contains no geometry or pagination
information.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PublishedPersonOccurrence:
    """
    One published Person occurrence.
    """

    person_id: str
    destination_id: str
