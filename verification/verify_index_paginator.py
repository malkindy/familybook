#!/usr/bin/env python3

"""
Verify Publisher Index paginator.
"""

from familybook.publisher.index_paginator import (
    IndexPaginator,
)
from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)
from familybook.renderer.measurement_result import (
    MeasurementBox,
)

entries = tuple(
    PersonIndexEntry(
        person_id=f"P-{number:06d}",
        person_number=f"{number:04d}",
        display_name=f"Person {number}",
        destinations=(),
    )
    for number in range(
        1,
        6,
    )
)


measurements = tuple(
    MeasurementBox(
        element_id=f"index-entry-{number:04d}",
        page_number=1,
        x=0.0,
        y=0.0,
        width=100.0,
        height=20.0,
    )
    for number in range(
        1,
        6,
    )
)


pagination = IndexPaginator().paginate(
    entries=entries,
    measurements=measurements,
    column_height_points=70.0,
    entry_spacing_points=5.0,
    columns_per_page=2,
)


assert len(pagination.columns) == 2

assert tuple(
    entry.person_number
    for entry in pagination.columns[0].entries
) == (
    "0001",
    "0002",
    "0003",
)

assert tuple(
    entry.person_number
    for entry in pagination.columns[1].entries
) == (
    "0004",
    "0005",
)

assert len(pagination.pages) == 1

assert len(
    pagination.pages[0].columns
) == 2

assert pagination.pages[0].columns == (
    pagination.columns[0],
    pagination.columns[1],
)

print("[PASS] Publisher Index paginator")