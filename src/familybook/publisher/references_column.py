from dataclasses import dataclass

from familybook.publisher.reference_entry import (
    ReferenceEntry,
)


@dataclass(frozen=True)
class ReferencesColumn:
    """
    One explicitly paginated References column.

    Entries preserve Publication-authored order.
    """

    entries: tuple[ReferenceEntry, ...]