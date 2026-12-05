#!/usr/bin/env python3

"""
Verify Publisher Index column model.
"""

from familybook.publisher.index_column import (
    IndexColumn,
)
from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)


entry = PersonIndexEntry(
    person_id="P-000001",
    person_number="0001",
    display_name="Test Person",
    destinations=(
        "person-P-000001-family-F-000001-child",
    ),
)

column = IndexColumn(
    entries=(
        entry,
    )
)


assert len(column.entries) == 1
assert column.entries[0] == entry

print("[PASS] Publisher Index column")