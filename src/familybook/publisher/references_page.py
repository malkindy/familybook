from dataclasses import dataclass

from familybook.publisher.references_column import (
    ReferencesColumn,
)


@dataclass(frozen=True)
class ReferencesPage:
    """
    One explicitly paginated References page.

    Columns preserve Publication-authored order.
    """

    columns: tuple[ReferencesColumn, ...]