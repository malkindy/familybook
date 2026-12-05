#!/usr/bin/env python3

"""
Verify Individual Index Builder boundary.

Stage 7 verification for the initial semantic
Index builder contract.
"""

from familybook.publisher.individual_index_builder import (
    IndividualIndexBuilder,
)

from inspect import signature

builder = IndividualIndexBuilder()

entries = builder.build(
    persons=(),
    occurrences=(),
)

assert entries == ()

class Person:
    def __init__(
        self,
        publication_id,
        name_original,
    ):
        self.publication_id = publication_id
        self.name_original = name_original


class Occurrence:
    def __init__(
        self,
        person_id,
        destination_id,
    ):
        self.person_id = person_id
        self.destination_id = destination_id


persons = (
    Person(
        "P-001385",
        "Example Person",
    ),
)

occurrences = (
    Occurrence(
        "P-001385",
        "destination-A",
    ),
    Occurrence(
        "P-001385",
        "destination-B",
    ),
    Occurrence(
        "P-001385",
        "destination-A",
    ),
)

entries = builder.build(
    persons=persons,
    occurrences=occurrences,
)

assert len(entries) == 1

assert entries[0].person_id == "P-001385"
assert entries[0].display_name == "Example Person"

assert entries[0].destinations == (
    "destination-A",
    "destination-B",
)

# ==========================================================
# Multiple Persons
# Sort by publication display name.
# ==========================================================

persons = (
    Person(
        "P-000002",
        "Zulu Person",
    ),
    Person(
        "P-000001",
        "Alpha Person",
    ),
)

occurrences = (
    Occurrence(
        "P-000001",
        "destination-1",
    ),
    Occurrence(
        "P-000002",
        "destination-2",
    ),
)

entries = builder.build(
    persons=persons,
    occurrences=occurrences,
)

assert tuple(
    entry.person_id
    for entry in entries
) == (
    "P-000001",
    "P-000002",
)

assert tuple(
    entry.person_number
    for entry in entries
) == (
    "0001",
    "0002",
)

# ==========================================================
# Arabic Alphabetical Ordering
# Ignore Arabic diacritics when sorting.
# ==========================================================

persons = (
    Person(
        "P-000003",
        "بدر",
    ),
    Person(
        "P-000002",
        "أَحمد",
    ),
    Person(
        "P-000001",
        "احمد",
    ),
)

occurrences = (
    Occurrence(
        "P-000003",
        "destination-3",
    ),
    Occurrence(
        "P-000002",
        "destination-2",
    ),
    Occurrence(
        "P-000001",
        "destination-1",
    ),
)

entries = builder.build(
    persons=persons,
    occurrences=occurrences,
)

assert tuple(
    entry.person_id
    for entry in entries
) == (
    "P-000001",
    "P-000002",
    "P-000003",
)

assert tuple(
    entry.person_number
    for entry in entries
) == (
    "0001",
    "0002",
    "0003",
)

parameters = tuple(
    signature(
        IndividualIndexBuilder.build
    ).parameters
)

assert parameters == (
    "self",
    "persons",
    "occurrences",
)

print(
    "[PASS] Individual Index Builder boundary"
)