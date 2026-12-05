from dataclasses import dataclass


@dataclass(slots=True)
class ImportedFamily:
    """Intermediate representation of a GEDCOM Family."""

    gedcom_id: str
    spouse_1_gedcom_id: str | None
    spouse_2_gedcom_id: str | None