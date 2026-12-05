from dataclasses import dataclass

from familybook.publisher.index_column import (
    IndexColumn,
)

from familybook.publisher.index_page import (
    IndexPage,
)


@dataclass(frozen=True)
class IndexPagination:
    """
    Explicit Individual Index pagination result.

    Columns preserve authoritative Index order.
    """

    columns: tuple[IndexColumn, ...]
    pages: tuple[IndexPage, ...]