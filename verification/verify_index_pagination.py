#!/usr/bin/env python3

"""
Verify Publisher Index pagination model.
"""

from familybook.publisher.index_column import (
    IndexColumn,
)
from familybook.publisher.index_page import (
    IndexPage,
)
from familybook.publisher.index_pagination import (
    IndexPagination,
)
from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)


entry = PersonIndexEntry(
    person_id="P-000001",
    person_number="0001",
    display_name="Test Person",
    destinations=(),
)

column = IndexColumn(
    entries=(
        entry,
    )
)

page = IndexPage(
    columns=(
        column,
    )
)

pagination = IndexPagination(
    columns=(
        column,
    ),
    pages=(
        page,
    ),
)


assert len(pagination.columns) == 1
assert len(pagination.pages) == 1
assert pagination.pages[0].columns[0] == column

print("[PASS] Publisher Index pagination")