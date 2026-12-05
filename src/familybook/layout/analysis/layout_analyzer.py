"""
Family Book Layout Subsystem

Layout Analyzer.

Calculates factual Publication Family statistics and
predicted per-Family geometry statistics.

Geometry analysis uses an explicitly supplied
GeometryConfiguration.

It does not perform Theme loading, page allocation,
placement, related-Family packing, or routing.
"""

from collections import Counter
from statistics import mean, median

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.analysis.geometry_configuration import (
    GeometryConfiguration,
)

from familybook.layout.analysis.layout_profile import (
    DistributionEntry,
    FamilyGeometryStatistics,
    FamilyStatistics,
    LayoutProfile,
    MultipleFamilyPersonStatistics,
    RelatedFamilyGroupStatistics,
)

from familybook.layout.publication.model import (
    Publication,
)


class LayoutAnalyzer:
    """
    Calculates factual and predicted geometry statistics
    from a Publication.
    """

    def __init__(
        self,
        family_geometry_analyzer: (
            FamilyGeometryAnalyzer | None
        ) = None,
    ) -> None:

        self._family_geometry_analyzer = (
            family_geometry_analyzer
            if family_geometry_analyzer is not None
            else FamilyGeometryAnalyzer()
        )

    def analyze(
        self,
        publication: Publication,
        geometry_configuration: GeometryConfiguration,
    ) -> LayoutProfile:

        family_statistics = (
            self._analyze_families(
                publication
            )
        )

        multiple_family_statistics = (
            self._analyze_multiple_family_persons(
                publication
            )
        )

        related_family_group_statistics = (
            self._analyze_related_family_groups(
                publication
            )
        )

        family_geometry_statistics = (
            self._analyze_family_geometry(
                publication,
                geometry_configuration,
            )
        )

        return LayoutProfile(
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

    def _analyze_families(
        self,
        publication: Publication,
    ) -> FamilyStatistics:

        families = list(
            publication.families.values()
        )

        child_counts = [
            len(family.children)
            for family in families
        ]

        total_families = len(families)

        families_without_children = sum(
            1
            for count in child_counts
            if count == 0
        )

        families_with_children = (
            total_families
            - families_without_children
        )

        if not child_counts:

            return FamilyStatistics(
                total_families=0,
                families_without_children=0,
                families_with_children=0,
                minimum_children=0,
                mean_children=0.0,
                median_children=0.0,
                p75_children=0.0,
                p90_children=0.0,
                p95_children=0.0,
                p99_children=0.0,
                maximum_children=0,
                largest_family_id=None,
                largest_family_child_count=0,
                child_count_distribution=(),
            )

        minimum_children = min(
            child_counts
        )

        maximum_children = max(
            child_counts
        )

        largest_family = max(
            families,
            key=lambda family:
                len(family.children),
        )

        child_distribution_counter = Counter(
            child_counts
        )

        child_distribution = tuple(
            DistributionEntry(
                value=value,
                count=child_distribution_counter[
                    value
                ],
            )
            for value in sorted(
                child_distribution_counter
            )
        )

        return FamilyStatistics(
            total_families=total_families,
            families_without_children=(
                families_without_children
            ),
            families_with_children=(
                families_with_children
            ),
            minimum_children=minimum_children,
            mean_children=mean(
                child_counts
            ),
            median_children=median(
                child_counts
            ),
            p75_children=self._percentile(
                child_counts,
                75,
            ),
            p90_children=self._percentile(
                child_counts,
                90,
            ),
            p95_children=self._percentile(
                child_counts,
                95,
            ),
            p99_children=self._percentile(
                child_counts,
                99,
            ),
            maximum_children=maximum_children,
            largest_family_id=(
                largest_family.publication_id
            ),
            largest_family_child_count=(
                len(
                    largest_family.children
                )
            ),
            child_count_distribution=(
                child_distribution
            ),
        )

    def _analyze_multiple_family_persons(
        self,
        publication: Publication,
    ) -> MultipleFamilyPersonStatistics:

        persons = list(
            publication.persons.values()
        )

        participating_persons = [
            person
            for person in persons
            if person.spouse_families
        ]

        family_counts = [
            len(person.spouse_families)
            for person in participating_persons
        ]

        persons_participating = len(
            participating_persons
        )

        persons_with_one_family = sum(
            1
            for count in family_counts
            if count == 1
        )

        persons_with_multiple_families = sum(
            1
            for count in family_counts
            if count > 1
        )

        if not family_counts:

            return MultipleFamilyPersonStatistics(
                persons_participating_in_families=0,
                persons_with_one_family=0,
                persons_with_multiple_families=0,
                maximum_families_per_person=0,
                most_connected_person_id=None,
                most_connected_person_name=None,
                most_connected_person_family_count=0,
                family_count_distribution=(),
            )

        maximum_families = max(
            family_counts
        )

        most_connected_person = max(
            participating_persons,
            key=lambda person:
                len(person.spouse_families),
        )

        family_distribution_counter = Counter(
            family_counts
        )

        family_distribution = tuple(
            DistributionEntry(
                value=value,
                count=family_distribution_counter[
                    value
                ],
            )
            for value in sorted(
                family_distribution_counter
            )
        )

        return MultipleFamilyPersonStatistics(
            persons_participating_in_families=(
                persons_participating
            ),
            persons_with_one_family=(
                persons_with_one_family
            ),
            persons_with_multiple_families=(
                persons_with_multiple_families
            ),
            maximum_families_per_person=(
                maximum_families
            ),
            most_connected_person_id=(
                most_connected_person.publication_id
            ),
            most_connected_person_name=(
                most_connected_person.display_name
            ),
            most_connected_person_family_count=(
                len(
                    most_connected_person.spouse_families
                )
            ),
            family_count_distribution=(
                family_distribution
            ),
        )

    def _analyze_related_family_groups(
        self,
        publication: Publication,
    ) -> RelatedFamilyGroupStatistics:

        related_persons = [
            person
            for person in publication.persons.values()
            if len(person.spouse_families) > 1
        ]

        if not related_persons:

            return RelatedFamilyGroupStatistics(
                persons_with_related_family_groups=0,

                minimum_families_per_group=0,
                mean_families_per_group=0.0,
                median_families_per_group=0.0,
                maximum_families_per_group=0,

                minimum_children_per_group=0,
                mean_children_per_group=0.0,
                median_children_per_group=0.0,

                p75_children_per_group=0.0,
                p90_children_per_group=0.0,
                p95_children_per_group=0.0,
                p99_children_per_group=0.0,

                maximum_children_per_group=0,

                most_families_group_person_id=None,
                most_families_group_person_name=None,
                most_families_group_family_count=0,
                most_families_group_child_count=0,

                most_children_group_person_id=None,
                most_children_group_person_name=None,
                most_children_group_family_count=0,
                most_children_group_child_count=0,

                family_count_distribution=(),
                child_count_distribution=(),
            )

        family_counts = [
            len(person.spouse_families)
            for person in related_persons
        ]

        child_counts = [
            sum(
                len(family.children)
                for family
                in person.spouse_families
            )
            for person in related_persons
        ]

        family_distribution_counter = Counter(
            family_counts
        )

        child_distribution_counter = Counter(
            child_counts
        )

        family_distribution = tuple(
            DistributionEntry(
                value=value,
                count=family_distribution_counter[
                    value
                ],
            )
            for value in sorted(
                family_distribution_counter
            )
        )

        child_distribution = tuple(
            DistributionEntry(
                value=value,
                count=child_distribution_counter[
                    value
                ],
            )
            for value in sorted(
                child_distribution_counter
            )
        )

        most_families_group_person = max(
            related_persons,
            key=lambda person: (
                len(
                    person.spouse_families
                ),
                sum(
                    len(family.children)
                    for family
                    in person.spouse_families
                ),
            ),
        )

        most_children_group_person = max(
            related_persons,
            key=lambda person: (
                sum(
                    len(family.children)
                    for family
                    in person.spouse_families
                ),
                len(
                    person.spouse_families
                ),
            ),
        )

        most_families_group_child_count = sum(
            len(family.children)
            for family
            in most_families_group_person.spouse_families
        )

        most_children_group_child_count = sum(
            len(family.children)
            for family
            in most_children_group_person.spouse_families
        )

        return RelatedFamilyGroupStatistics(
            persons_with_related_family_groups=(
                len(related_persons)
            ),

            minimum_families_per_group=min(
                family_counts
            ),
            mean_families_per_group=mean(
                family_counts
            ),
            median_families_per_group=median(
                family_counts
            ),
            maximum_families_per_group=max(
                family_counts
            ),

            minimum_children_per_group=min(
                child_counts
            ),
            mean_children_per_group=mean(
                child_counts
            ),
            median_children_per_group=median(
                child_counts
            ),

            p75_children_per_group=self._percentile(
                child_counts,
                75,
            ),
            p90_children_per_group=self._percentile(
                child_counts,
                90,
            ),
            p95_children_per_group=self._percentile(
                child_counts,
                95,
            ),
            p99_children_per_group=self._percentile(
                child_counts,
                99,
            ),

            maximum_children_per_group=max(
                child_counts
            ),

            most_families_group_person_id=(
                most_families_group_person.publication_id
            ),
            most_families_group_person_name=(
                most_families_group_person.display_name
            ),
            most_families_group_family_count=(
                len(
                    most_families_group_person.spouse_families
                )
            ),
            most_families_group_child_count=(
                most_families_group_child_count
            ),

            most_children_group_person_id=(
                most_children_group_person.publication_id
            ),
            most_children_group_person_name=(
                most_children_group_person.display_name
            ),
            most_children_group_family_count=(
                len(
                    most_children_group_person.spouse_families
                )
            ),
            most_children_group_child_count=(
                most_children_group_child_count
            ),

            family_count_distribution=(
                family_distribution
            ),
            child_count_distribution=(
                child_distribution
            ),
        )

    def _analyze_family_geometry(
        self,
        publication: Publication,
        geometry_configuration: GeometryConfiguration,
    ) -> FamilyGeometryStatistics:
        """
        Calculate aggregate predicted Family Unit geometry
        statistics for the Publication.
        """

        families = list(
            publication.families.values()
        )

        if not families:

            return FamilyGeometryStatistics(
                total_families=0,
                child_row_capacity=0,
                families_fitting_single_chart_chunk=0,
                families_not_fitting_single_chart_chunk=0,
                minimum_required_height=0.0,
                mean_required_height=0.0,
                median_required_height=0.0,
                p75_required_height=0.0,
                p90_required_height=0.0,
                p95_required_height=0.0,
                p99_required_height=0.0,
                maximum_required_height=0.0,
                tallest_family_id=None,
                tallest_family_height=0.0,
                child_row_count_distribution=(),
            )

        profiles = [
            self._family_geometry_analyzer.analyze(
                family=family,
                chart_width=(
                    geometry_configuration.chart_width
                ),
                chart_height=(
                    geometry_configuration.chart_height
                ),
                box_width=(
                    geometry_configuration.box_width
                ),
                box_height=(
                    geometry_configuration.box_height
                ),
                spouse_gap=(
                    geometry_configuration.spouse_gap
                ),
                sibling_gap=(
                    geometry_configuration.sibling_gap
                ),
                generation_gap=(
                    geometry_configuration.generation_gap
                ),
                child_row_gap=(
                    geometry_configuration.child_row_gap
                ),
                child_row_routing_corridor=(
                    geometry_configuration
                    .child_row_routing_corridor
                ),
            )
            for family in families
        ]

        required_heights = [
            profile.required_height
            for profile in profiles
        ]

        child_row_counts = [
            profile.child_row_count
            for profile in profiles
        ]

        fitting_count = sum(
            1
            for profile in profiles
            if profile.fits_single_chart_chunk
        )

        not_fitting_count = (
            len(profiles)
            - fitting_count
        )

        tallest_profile = max(
            profiles,
            key=lambda profile:
                profile.required_height,
        )

        row_distribution_counter = Counter(
            child_row_counts
        )

        row_distribution = tuple(
            DistributionEntry(
                value=value,
                count=row_distribution_counter[
                    value
                ],
            )
            for value in sorted(
                row_distribution_counter
            )
        )

        return FamilyGeometryStatistics(
            total_families=len(profiles),

            child_row_capacity=(
                profiles[0].child_row_capacity
            ),

            families_fitting_single_chart_chunk=(
                fitting_count
            ),
            families_not_fitting_single_chart_chunk=(
                not_fitting_count
            ),

            minimum_required_height=min(
                required_heights
            ),
            mean_required_height=mean(
                required_heights
            ),
            median_required_height=median(
                required_heights
            ),

            p75_required_height=self._percentile(
                required_heights,
                75,
            ),
            p90_required_height=self._percentile(
                required_heights,
                90,
            ),
            p95_required_height=self._percentile(
                required_heights,
                95,
            ),
            p99_required_height=self._percentile(
                required_heights,
                99,
            ),

            maximum_required_height=max(
                required_heights
            ),

            tallest_family_id=(
                tallest_profile.family_id
            ),
            tallest_family_height=(
                tallest_profile.required_height
            ),

            child_row_count_distribution=(
                row_distribution
            ),
        )

    def _percentile(
        self,
        values: list[int] | list[float],
        percentile: int,
    ) -> float:
        """
        Calculate percentile using linear interpolation
        between adjacent ordered observations.
        """

        ordered = sorted(
            values
        )

        if not ordered:
            return 0.0

        if len(ordered) == 1:

            return float(
                ordered[0]
            )

        position = (
            percentile
            / 100
            * (
                len(ordered)
                - 1
            )
        )

        lower_index = int(
            position
        )

        upper_index = min(
            lower_index + 1,
            len(ordered) - 1,
        )

        fraction = (
            position
            - lower_index
        )

        lower_value = ordered[
            lower_index
        ]

        upper_value = ordered[
            upper_index
        ]

        return (
            lower_value
            + (
                upper_value
                - lower_value
            )
            * fraction
        )