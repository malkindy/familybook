"""
Family Book Layout Subsystem

Layout Analysis Profile.

Defines the immutable result produced by the Layout Analyzer.

Version 1 contains factual Publication Family statistics only.
It does not contain geometry, page-fit calculations, simulation
results, or Theme overrides.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class DistributionEntry:
    """
    One entry in a discrete count distribution.

    value
        The measured value.

    count
        Number of Publication entities having that value.
    """

    value: int
    count: int


@dataclass(frozen=True)
class FamilyStatistics:
    """
    Factual statistics describing Publication Families.
    """

    total_families: int

    families_without_children: int
    families_with_children: int

    minimum_children: int
    mean_children: float
    median_children: float

    p75_children: float
    p90_children: float
    p95_children: float
    p99_children: float

    maximum_children: int

    largest_family_id: str | None
    largest_family_child_count: int

    child_count_distribution: tuple[
        DistributionEntry,
        ...,
    ]


@dataclass(frozen=True)
class MultipleFamilyPersonStatistics:
    """
    Factual statistics describing Person participation
    in Families.
    """

    persons_participating_in_families: int

    persons_with_one_family: int
    persons_with_multiple_families: int

    maximum_families_per_person: int

    most_connected_person_id: str | None
    most_connected_person_name: str | None
    most_connected_person_family_count: int

    family_count_distribution: tuple[
        DistributionEntry,
        ...,
    ]

@dataclass(frozen=True)
class RelatedFamilyGroupStatistics:
    """
    Factual statistics describing groups of Families
    associated with the same Person.

    A related Family group consists of all spouse Families
    in which one Person participates.

    These statistics describe structural grouping only.
    They do not yet estimate page fit or Chart Chunk count.
    """

    persons_with_related_family_groups: int

    minimum_families_per_group: int
    mean_families_per_group: float
    median_families_per_group: float
    maximum_families_per_group: int

    minimum_children_per_group: int
    mean_children_per_group: float
    median_children_per_group: float

    p75_children_per_group: float
    p90_children_per_group: float
    p95_children_per_group: float
    p99_children_per_group: float

    maximum_children_per_group: int

    most_families_group_person_id: str | None
    most_families_group_person_name: str | None
    most_families_group_family_count: int
    most_families_group_child_count: int

    most_children_group_person_id: str | None
    most_children_group_person_name: str | None
    most_children_group_family_count: int
    most_children_group_child_count: int

    family_count_distribution: tuple[
        DistributionEntry,
        ...,
    ]

    child_count_distribution: tuple[
        DistributionEntry,
        ...,
    ]

@dataclass(frozen=True)
class FamilyGeometryStatistics:
    """
    Aggregate predicted geometry statistics for all
    Families under one supplied geometry configuration.

    These statistics describe Family Unit requirements
    only. They do not perform placement, page allocation,
    related-Family packing, or routing.
    """

    total_families: int

    child_row_capacity: int

    families_fitting_single_chart_chunk: int
    families_not_fitting_single_chart_chunk: int

    minimum_required_height: float
    mean_required_height: float
    median_required_height: float

    p75_required_height: float
    p90_required_height: float
    p95_required_height: float
    p99_required_height: float

    maximum_required_height: float

    tallest_family_id: str | None
    tallest_family_height: float

    child_row_count_distribution: tuple[
        DistributionEntry,
        ...,
    ]

@dataclass(frozen=True)
class LayoutProfile:
    """
    Version 1 Layout Analysis result.

    The profile contains factual Publication statistics.

    Later versions may add:

    - Theme geometry;
    - Chart Area geometry;
    - predicted child-row counts;
    - predicted Family Unit dimensions;
    - scenario simulation results.

    Those concerns are intentionally outside Version 1.
    """

    family_statistics: FamilyStatistics

    multiple_family_person_statistics: (
        MultipleFamilyPersonStatistics
    )

    related_family_group_statistics: (
        RelatedFamilyGroupStatistics
    )
    
    family_geometry_statistics: (
        FamilyGeometryStatistics
    )