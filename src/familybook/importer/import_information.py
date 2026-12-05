"""
Family Book Import Information
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ImportInformation:
    """
    Information extracted from a GEDCOM source.
    """

    original_filename: str
    source_hash: str

    gedcom_version: str | None
    character_encoding: str | None
    source_application: str | None

    person_count: int
    family_count: int
    family_child_count: int