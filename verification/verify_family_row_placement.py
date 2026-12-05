#!/usr/bin/env python3

"""
Family Book Layout Subsystem

Verify physical RTL placement of one Family allocation row.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)
from familybook.layout.geometry.family_allocation_row import (
    FamilyAllocationRow,
)
from familybook.layout.geometry.family_row_placer import (
    FamilyRowPlacer,
)
from familybook.layout.publication.model import Family, Person


def person(publication_id: str) -> Person:
    value = Person()
    value.publication_id = publication_id
    return value


def family(publication_id: str) -> Family:
    value = Family()
    value.publication_id = publication_id
    value.father = person(f"{publication_id}-H")
    value.mother = person(f"{publication_id}-W")
    return value


def profile(
    family_id: str,
    required_width: float,
    required_height: float,
) -> FamilyGeometryProfile:
    return FamilyGeometryProfile(
        family_id=family_id,
        child_count=0,
        child_row_capacity=0,
        child_row_count=0,
        spouse_row_width=92.0,
        widest_child_row_width=0.0,
        required_width=required_width,
        required_height=required_height,
        fits_chart_width=True,
        fits_chart_height=True,
        fits_single_chart_chunk=True,
    )


families = (
    family("F-1"),
    family("F-2"),
    family("F-3"),
)

profiles = {
    "F-1": profile("F-1", 100.0, 25.0),
    "F-2": profile("F-2", 120.0, 25.0),
    "F-3": profile("F-3", 80.0, 25.0),
}

family_gap = 10.0
used_width = 100.0 + 10.0 + 120.0 + 10.0 + 80.0

row = FamilyAllocationRow(
    families=families,
    used_width=used_width,
    available_width=400.0,
    row_height=25.0,
)

placement = FamilyRowPlacer().place(
    row=row,
    profiles=profiles,
    x=20.0,
    y=30.0,
    box_width=40.0,
    box_height=25.0,
    spouse_gap=12.0,
    sibling_gap=8.0,
    generation_gap=15.0,
    child_row_gap=10.0,
    child_row_routing_corridor=5.0,
    family_gap=family_gap,
)

print("Family IDs :", placement.family_ids)
print("Row x      :", placement.x)
print("Row width  :", placement.width)
print()

for placed_family in placement.families:
    print(
        placed_family.family.publication_id,
        "x=",
        placed_family.x,
        "width=",
        placed_family.width,
    )

assert placement.family_ids == (
    "F-1",
    "F-2",
    "F-3",
)

assert placement.x == 100.0
assert placement.width == 320.0

assert placement.families[0].x == 320.0
assert placement.families[1].x == 190.0
assert placement.families[2].x == 100.0

assert (
    placement.families[0].x
    > placement.families[1].x
    > placement.families[2].x
)

print()
print("[PASS] Family row physical RTL placement")

print()
print("=" * 70)
print("SINGLE FAMILY ROW CENTERING")
print("=" * 70)

single_row = FamilyAllocationRow(
    families=(
        family("F-4"),
    ),
    used_width=100.0,
    available_width=400.0,
    row_height=25.0,
)

single_profiles = {
    "F-4": profile(
        "F-4",
        100.0,
        25.0,
    ),
}

single_placement = FamilyRowPlacer().place(
    row=single_row,
    profiles=single_profiles,
    x=20.0,
    y=80.0,
    box_width=40.0,
    box_height=25.0,
    spouse_gap=12.0,
    sibling_gap=8.0,
    generation_gap=15.0,
    child_row_gap=10.0,
    child_row_routing_corridor=5.0,
    family_gap=family_gap,
)

print(
    "Row x      :",
    single_placement.x,
)

print(
    "Row width  :",
    single_placement.width,
)

print(
    "Family x   :",
    single_placement.families[0].x,
)

expected_x = (
    20.0
    + (
        400.0
        - 100.0
    )
    / 2
)

assert (
    single_placement.x
    == expected_x
)

assert (
    single_placement.families[0].x
    == expected_x
)

print()
print(
    "[PASS] Single-Family row is horizontally centred."
)
