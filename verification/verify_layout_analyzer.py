#!/usr/bin/env python3

"""
============================================================
Layout Analyzer Verification

Runs the permanent Layout Analyzer against the real
demo Publication and prints:

- factual Family statistics;
- multiple-Family Person statistics;
- related Family group statistics; and
- aggregate Family geometry statistics.

Verification only.
============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.geometry_configuration import (
    GeometryConfiguration,
)

from familybook.layout.analysis.layout_analyzer import (
    LayoutAnalyzer,
)


def separator():
    print("=" * 70)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    geometry_configuration = GeometryConfiguration(
        chart_width=240.0,
        chart_height=138.0,
        box_width=40.0,
        box_height=25.0,
        spouse_gap=12.0,
        sibling_gap=8.0,
        generation_gap=15.0,
        child_row_gap=10.0,
    )

    analyzer = LayoutAnalyzer()

    profile = analyzer.analyze(
        publication,
        geometry_configuration,
    )

    family = profile.family_statistics

    multiple = (
        profile.multiple_family_person_statistics
    )

    related = (
        profile.related_family_group_statistics
    )

    geometry = (
        profile.family_geometry_statistics
    )

    # ==========================================================
    # Family Statistics
    # ==========================================================

    separator()
    print("LAYOUT ANALYZER VERIFICATION")
    separator()

    print()
    print("FAMILY STATISTICS")
    print("-" * 70)

    print(
        f"Total Families             : "
        f"{family.total_families}"
    )

    print(
        f"Families without children  : "
        f"{family.families_without_children}"
    )

    print(
        f"Families with children     : "
        f"{family.families_with_children}"
    )

    print()
    print("Children per Family")
    print("-" * 70)

    print(
        f"Minimum                    : "
        f"{family.minimum_children}"
    )

    print(
        f"Mean                       : "
        f"{family.mean_children:.2f}"
    )

    print(
        f"Median                     : "
        f"{family.median_children:.2f}"
    )

    print(
        f"P75                        : "
        f"{family.p75_children:.2f}"
    )

    print(
        f"P90                        : "
        f"{family.p90_children:.2f}"
    )

    print(
        f"P95                        : "
        f"{family.p95_children:.2f}"
    )

    print(
        f"P99                        : "
        f"{family.p99_children:.2f}"
    )

    print(
        f"Maximum                    : "
        f"{family.maximum_children}"
    )

    print()
    print(
        f"Largest Family             : "
        f"{family.largest_family_id}"
    )

    print(
        f"Largest Family child count : "
        f"{family.largest_family_child_count}"
    )

    print()
    print("Child Count Distribution")
    print("-" * 70)

    for entry in family.child_count_distribution:

        print(
            f"{entry.value:>2} children : "
            f"{entry.count}"
        )

    # ==========================================================
    # Multiple-Family Person Statistics
    # ==========================================================

    print()
    separator()
    print("MULTIPLE-FAMILY PERSON STATISTICS")
    separator()

    print()
    print(
        f"Persons participating      : "
        f"{multiple.persons_participating_in_families}"
    )

    print(
        f"Persons with one Family    : "
        f"{multiple.persons_with_one_family}"
    )

    print(
        f"Persons with >1 Family     : "
        f"{multiple.persons_with_multiple_families}"
    )

    print(
        f"Maximum Families / Person  : "
        f"{multiple.maximum_families_per_person}"
    )

    print()
    print(
        f"Most-connected Person      : "
        f"{multiple.most_connected_person_id}"
    )

    print(
        f"Name                       : "
        f"{multiple.most_connected_person_name}"
    )

    print(
        f"Family count               : "
        f"{multiple.most_connected_person_family_count}"
    )

    print()
    print("Families per Person Distribution")
    print("-" * 70)

    for entry in multiple.family_count_distribution:

        print(
            f"{entry.value:>2} Families : "
            f"{entry.count}"
        )

    # ==========================================================
    # Related Family Group Statistics
    # ==========================================================

    print()
    separator()
    print("RELATED FAMILY GROUP STATISTICS")
    separator()

    print()
    print(
        f"Persons with related groups : "
        f"{related.persons_with_related_family_groups}"
    )

    print()
    print("Families per Related Group")
    print("-" * 70)

    print(
        f"Minimum                    : "
        f"{related.minimum_families_per_group}"
    )

    print(
        f"Mean                       : "
        f"{related.mean_families_per_group:.2f}"
    )

    print(
        f"Median                     : "
        f"{related.median_families_per_group:.2f}"
    )

    print(
        f"Maximum                    : "
        f"{related.maximum_families_per_group}"
    )

    print()
    print("Children per Related Group")
    print("-" * 70)

    print(
        f"Minimum                    : "
        f"{related.minimum_children_per_group}"
    )

    print(
        f"Mean                       : "
        f"{related.mean_children_per_group:.2f}"
    )

    print(
        f"Median                     : "
        f"{related.median_children_per_group:.2f}"
    )

    print(
        f"P75                        : "
        f"{related.p75_children_per_group:.2f}"
    )

    print(
        f"P90                        : "
        f"{related.p90_children_per_group:.2f}"
    )

    print(
        f"P95                        : "
        f"{related.p95_children_per_group:.2f}"
    )

    print(
        f"P99                        : "
        f"{related.p99_children_per_group:.2f}"
    )

    print(
        f"Maximum                    : "
        f"{related.maximum_children_per_group}"
    )

    print()
    print("MOST-FAMILIES RELATED GROUP")
    print("-" * 70)

    print(
        f"Person                     : "
        f"{related.most_families_group_person_id}"
    )

    print(
        f"Name                       : "
        f"{related.most_families_group_person_name}"
    )

    print(
        f"Families                   : "
        f"{related.most_families_group_family_count}"
    )

    print(
        f"Children across Families   : "
        f"{related.most_families_group_child_count}"
    )

    print()
    print("MOST-CHILDREN RELATED GROUP")
    print("-" * 70)

    print(
        f"Person                     : "
        f"{related.most_children_group_person_id}"
    )

    print(
        f"Name                       : "
        f"{related.most_children_group_person_name}"
    )

    print(
        f"Families                   : "
        f"{related.most_children_group_family_count}"
    )

    print(
        f"Children across Families   : "
        f"{related.most_children_group_child_count}"
    )

    print()
    print("Related Group Family-Count Distribution")
    print("-" * 70)

    for entry in related.family_count_distribution:

        print(
            f"{entry.value:>2} Families : "
            f"{entry.count}"
        )

    print()
    print("Related Group Child-Count Distribution")
    print("-" * 70)

    for entry in related.child_count_distribution:

        print(
            f"{entry.value:>2} children : "
            f"{entry.count}"
        )

    # ==========================================================
    # Family Geometry Statistics
    # ==========================================================

    print()
    separator()
    print("FAMILY GEOMETRY STATISTICS")
    separator()

    print()
    print(
        f"Chart Area                 : "
        f"{geometry_configuration.chart_width} × "
        f"{geometry_configuration.chart_height} mm"
    )

    print(
        f"Person Box                 : "
        f"{geometry_configuration.box_width} × "
        f"{geometry_configuration.box_height} mm"
    )

    print(
        f"Child Row Capacity         : "
        f"{geometry.child_row_capacity}"
    )

    print()
    print(
        f"Families fitting chunk     : "
        f"{geometry.families_fitting_single_chart_chunk}"
    )

    print(
        f"Families not fitting chunk : "
        f"{geometry.families_not_fitting_single_chart_chunk}"
    )

    print()
    print("Required Family Unit Height")
    print("-" * 70)

    print(
        f"Minimum                    : "
        f"{geometry.minimum_required_height:.2f} mm"
    )

    print(
        f"Mean                       : "
        f"{geometry.mean_required_height:.2f} mm"
    )

    print(
        f"Median                     : "
        f"{geometry.median_required_height:.2f} mm"
    )

    print(
        f"P75                        : "
        f"{geometry.p75_required_height:.2f} mm"
    )

    print(
        f"P90                        : "
        f"{geometry.p90_required_height:.2f} mm"
    )

    print(
        f"P95                        : "
        f"{geometry.p95_required_height:.2f} mm"
    )

    print(
        f"P99                        : "
        f"{geometry.p99_required_height:.2f} mm"
    )

    print(
        f"Maximum                    : "
        f"{geometry.maximum_required_height:.2f} mm"
    )

    print()
    print(
        f"Tallest Family             : "
        f"{geometry.tallest_family_id}"
    )

    print(
        f"Tallest Family Height      : "
        f"{geometry.tallest_family_height:.2f} mm"
    )

    print()
    print("Child Row Count Distribution")
    print("-" * 70)

    for entry in geometry.child_row_count_distribution:

        print(
            f"{entry.value:>2} rows     : "
            f"{entry.count}"
        )

    # ==========================================================
    # Verification Complete
    # ==========================================================

    print()
    separator()
    print(
        "[PASS] Layout Analyzer produced factual and "
        "predicted Family geometry statistics."
    )
    separator()
    print()


if __name__ == "__main__":
    main()