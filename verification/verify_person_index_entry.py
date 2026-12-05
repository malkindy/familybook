#!/usr/bin/env python3

"""
Verify semantic Individual Index entry model.

Stage 7 verification for stable Person identity,
display name, destination preservation, and the
absence of physical page-number state.
"""

from dataclasses import fields

from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)


entry = PersonIndexEntry(
    person_id="P-001385",
    display_name="Example Person",
    destinations=(
        "destination-A",
        "destination-B",
        "destination-C",
    ),
)

assert entry.person_id == "P-001385"
assert entry.display_name == "Example Person"

assert entry.destinations == (
    "destination-A",
    "destination-B",
    "destination-C",
)

field_names = tuple(
    field.name
    for field in fields(PersonIndexEntry)
)

assert field_names == (
    "person_id",
    "display_name",
    "destinations",
)

print(
    "[PASS] Person Index Entry semantic model"
)