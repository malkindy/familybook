"""
Family Book Import Subsystem

Imported Person
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ImportedPerson:
    """
    Represents one person exactly as imported from
    the GEDCOM source.

    This object preserves the original GEDCOM values.
    Interpretation and transformation are performed
    later by the application layer.
    """

    gedcom_id: str
    name_original: str
    sex: str | None
    given_name: str | None = None
    surname: str | None = None
    

    # Birth

    birth_date_qualifier: str | None = None
    birth_calendar: str | None = None
    birth_year: int | None = None
    birth_month: int | None = None
    birth_day: int | None = None
    birth_end_calendar: str | None = None
    birth_end_year: int | None = None
    birth_end_month: int | None = None
    birth_end_day: int | None = None
    birth_date_original: str | None = None

    # Death

    death_date_qualifier: str | None = None
    death_calendar: str | None = None
    death_year: int | None = None
    death_month: int | None = None
    death_day: int | None = None
    death_end_calendar: str | None = None
    death_end_year: int | None = None
    death_end_month: int | None = None
    death_end_day: int | None = None
    death_date_original: str | None = None