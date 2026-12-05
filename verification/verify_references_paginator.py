#!/usr/bin/env python3

from familybook.publisher.reference_entry import (
    ReferenceEntry,
)
from familybook.publisher.references_paginator import (
    ReferencesPaginator,
)
from familybook.renderer.measurement_result import (
    MeasurementBox,
)


def measurement(
    element_id: str,
    height: float,
) -> MeasurementBox:

    return MeasurementBox(
        element_id=element_id,
        page_number=1,
        x=0.0,
        y=0.0,
        width=100.0,
        height=height,
    )


def main():

    print("=" * 70)
    print("FB-12000 — References Paginator Verification")
    print("=" * 70)

    entries = tuple(
        ReferenceEntry(
            text=f"Reference {number}"
        )
        for number in range(1, 7)
    )

    measurements = (
        measurement("reference-1", 40.0),
        measurement("reference-2", 40.0),
        measurement("reference-3", 40.0),
        measurement("reference-4", 40.0),
        measurement("reference-5", 40.0),
        measurement("reference-6", 40.0),
    )

    pagination = ReferencesPaginator().paginate(
        entries=entries,
        measurements=measurements,
        column_height_points=100.0,
        entry_spacing_points=10.0,
        columns_per_page=2,
    )

    assert len(pagination.columns) == 3

    assert tuple(
        len(column.entries)
        for column in pagination.columns
    ) == (
        2,
        2,
        2,
    )

    print(
        "[PASS] References entries respect "
        "measured column height"
    )

    assert len(pagination.pages) == 2

    assert len(
        pagination.pages[0].columns
    ) == 2

    assert len(
        pagination.pages[1].columns
    ) == 1

    print(
        "[PASS] References columns are grouped "
        "into configured pages"
    )

    flattened = tuple(
        entry.text
        for column in pagination.columns
        for entry in column.entries
    )

    assert flattened == tuple(
        entry.text
        for entry in entries
    )

    print(
        "[PASS] Publication-authored References "
        "order is preserved"
    )

    print("=" * 70)
    print(
        "[PASS] FB-12000 References paginator verified"
    )
    print("=" * 70)


if __name__ == "__main__":
    main()