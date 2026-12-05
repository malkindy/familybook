#!/usr/bin/env python3

"""
Layout Profile Model Verification
"""

from familybook.layout.analysis.layout_profile import (
    DistributionEntry,
    FamilyStatistics,
    FamilyGeometryStatistics,
    LayoutProfile,
    MultipleFamilyPersonStatistics,
    RelatedFamilyGroupStatistics,
)

def separator():
    print("=" * 70)


separator()
print("LAYOUT PROFILE MODEL VERIFICATION")
separator()

family_statistics = FamilyStatistics(
    total_families=902,
    families_without_children=100,
    families_with_children=802,
    minimum_children=0,
    mean_children=3.2,
    median_children=3.0,
    p75_children=4.0,
    p90_children=6.0,
    p95_children=7.0,
    p99_children=10.0,
    maximum_children=12,
    largest_family_id="F-000001",
    largest_family_child_count=12,
    child_count_distribution=(
        DistributionEntry(
            value=0,
            count=100,
        ),
        DistributionEntry(
            value=1,
            count=150,
        ),
        DistributionEntry(
            value=2,
            count=200,
        ),
    ),
)

multiple_family_statistics = (
    MultipleFamilyPersonStatistics(
        persons_participating_in_families=1500,
        persons_with_one_family=1400,
        persons_with_multiple_families=100,
        maximum_families_per_person=4,
        most_connected_person_id="P-000001",
        most_connected_person_name="Example Person",
        most_connected_person_family_count=4,
        family_count_distribution=(
            DistributionEntry(
                value=1,
                count=1400,
            ),
            DistributionEntry(
                value=2,
                count=80,
            ),
            DistributionEntry(
                value=3,
                count=19,
            ),
            DistributionEntry(
                value=4,
                count=1,
            ),
        ),
    )
)

related_family_group_statistics = (
    RelatedFamilyGroupStatistics(
        persons_with_related_family_groups=100,
        minimum_families_per_group=2,
        mean_families_per_group=2.4,
        median_families_per_group=2.0,
        maximum_families_per_group=6,
        minimum_children_per_group=0,
        mean_children_per_group=6.8,
        median_children_per_group=6.0,
        p75_children_per_group=8.0,
        p90_children_per_group=10.0,
        p95_children_per_group=12.0,
        p99_children_per_group=15.0,
        maximum_children_per_group=18,
        most_families_group_person_id="P-000001",
        most_families_group_person_name="Example Person",
        most_families_group_family_count=6,
        most_families_group_child_count=18,

        most_children_group_person_id="P-000002",
        most_children_group_person_name="Example Person 2",
        most_children_group_family_count=3,
        most_children_group_child_count=22,
        family_count_distribution=(
            DistributionEntry(
                value=2,
                count=80,
            ),
            DistributionEntry(
                value=3,
                count=15,
            ),
            DistributionEntry(
                value=4,
                count=4,
            ),
            DistributionEntry(
                value=6,
                count=1,
            ),
        ),
        child_count_distribution=(
            DistributionEntry(
                value=0,
                count=2,
            ),
            DistributionEntry(
                value=6,
                count=20,
            ),
            DistributionEntry(
                value=18,
                count=1,
            ),
        ),
    )
)

family_geometry_statistics = (
    FamilyGeometryStatistics(
        total_families=902,
        child_row_capacity=5,
        families_fitting_single_chart_chunk=901,
        families_not_fitting_single_chart_chunk=1,
        minimum_required_height=25.0,
        mean_required_height=72.5,
        median_required_height=65.0,
        p75_required_height=65.0,
        p90_required_height=100.0,
        p95_required_height=100.0,
        p99_required_height=135.0,
        maximum_required_height=170.0,
        tallest_family_id="F-000509",
        tallest_family_height=170.0,
        child_row_count_distribution=(
            DistributionEntry(
                value=0,
                count=213,
            ),
            DistributionEntry(
                value=1,
                count=562,
            ),
            DistributionEntry(
                value=2,
                count=108,
            ),
            DistributionEntry(
                value=3,
                count=18,
            ),
            DistributionEntry(
                value=4,
                count=1,
            ),
        ),
    )
)

profile = LayoutProfile(
    family_statistics=family_statistics,
    multiple_family_person_statistics=(
        multiple_family_statistics
    ),
    related_family_group_statistics=(
        related_family_group_statistics
    ),
    family_geometry_statistics=(
        family_geometry_statistics
    ),
)

assert profile.family_statistics.total_families == 902

assert (
    profile.family_statistics.maximum_children
    == 12
)

assert (
    profile.multiple_family_person_statistics
    .persons_with_multiple_families
    == 100
)

assert (
    profile.multiple_family_person_statistics
    .maximum_families_per_person
    == 4
)

assert (
    profile.related_family_group_statistics
    .maximum_families_per_group
    == 6
)

assert (
    profile.family_geometry_statistics
    .families_not_fitting_single_chart_chunk
    == 1
)

separator()
print("[PASS] Layout Profile model created successfully.")
separator()

print()
print(profile)