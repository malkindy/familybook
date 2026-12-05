from dataclasses import dataclass

from familybook.publisher.references_column import (
    ReferencesColumn,
)
from familybook.publisher.references_page import (
    ReferencesPage,
)


@dataclass(frozen=True)
class ReferencesPagination:
    """
    Explicit References pagination result.

    Columns preserve Publication-authored order.
    """

    columns: tuple[ReferencesColumn, ...]
    pages: tuple[ReferencesPage, ...]