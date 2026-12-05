"""
Family Book Import Subsystem

Imported Family Child Relationship
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ImportedFamilyChild:
    """
    Represents one Family–Child relationship exactly
    as imported from the GEDCOM source.

    This object preserves the original GEDCOM values.
    Interpretation and transformation are performed
    later by the application layer.
    """

    gedcom_family_id: str
    gedcom_child_id: str
    child_order: int