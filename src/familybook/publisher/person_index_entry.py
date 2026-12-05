from dataclasses import dataclass


@dataclass(frozen=True)
class PersonIndexEntry:
    """
    One semantic Individual Index entry.

    A Person appears once in the Index regardless
    of how many times that Person occurs in the
    Publication.

    destinations preserves the distinct Layout
    occurrence destinations for the Person.

    Physical page numbers are deliberately absent
    from this model.
    """

    person_id: str
    person_number: str
    display_name: str
    destinations: tuple[str, ...]