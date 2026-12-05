from dataclasses import dataclass

from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)


@dataclass(frozen=True)
class IndexColumn:
    """
    One explicitly paginated Individual Index column.

    Entries preserve authoritative Index order.
    """

    entries: tuple[PersonIndexEntry, ...]