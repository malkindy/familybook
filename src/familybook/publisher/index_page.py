from dataclasses import dataclass

from familybook.publisher.index_column import (
    IndexColumn,
)


@dataclass(frozen=True)
class IndexPage:
    """
    One explicitly paginated Individual Index page.

    Columns preserve authoritative Index order.
    """

    columns: tuple[IndexColumn, ...]