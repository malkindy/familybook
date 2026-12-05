from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)

import unicodedata

def _normalize_index_name(name: str) -> str:
    """
    Normalize a publication name for Arabic Index sorting.

    The displayed name is not changed.
    """

    normalized = unicodedata.normalize(
        "NFKD",
        name,
    )

    normalized = "".join(
        character
        for character in normalized
        if not unicodedata.combining(character)
    )

    normalized = normalized.translate(
        str.maketrans(
            {
                "أ": "ا",
                "إ": "ا",
                "آ": "ا",
                "ٱ": "ا",
            }
        )
    )

    return normalized

class IndividualIndexBuilder:
    """
    Build the semantic Individual Index.

    Person information supplies publication-facing
    identity and display name.

    Layout occurrences supply destination references.

    Physical page numbers are deliberately outside
    this builder.
    """

    def build(
        self,
        persons,
        occurrences,
    ) -> tuple[PersonIndexEntry, ...]:

        person_by_id = {
            person.publication_id: person
            for person in persons
        }

        destinations_by_person = {}

        for occurrence in occurrences:

            destinations = destinations_by_person.setdefault(
                occurrence.person_id,
                [],
            )

            if occurrence.destination_id not in destinations:
                destinations.append(
                    occurrence.destination_id
                )

        entries = []

        indexed_persons = sorted(
            (
                person
                for person in persons
                if person.publication_id
                in destinations_by_person
            ),
            key=lambda person: (
                _normalize_index_name(
                    person.name_original
                ),
                person.publication_id,
            ),
        )

        for person_number, person in enumerate(
            indexed_persons,
            start=1,
        ):
            person_id = person.publication_id

            entries.append(
                PersonIndexEntry(
                    person_id=person_id,
                    person_number=f"{person_number:04d}",
                    display_name=person.name_original,
                    destinations=tuple(
                        destinations_by_person[
                            person_id
                        ]
                    ),
                )
            )

        return tuple(entries)