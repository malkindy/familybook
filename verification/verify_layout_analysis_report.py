#!/usr/bin/env python3

"""
Layout Analysis Report Verification.

Verifies the immutable consolidated LayoutAnalysisReport
model using established development baseline values.

No new analysis or packing is performed.
"""

from familybook.layout.analysis.geometry_scenario import (
    GeometryScenario,
)

from familybook.layout.analysis.geometry_scenario_result import (
    GeometryScenarioResult,
)

from familybook.layout.analysis.layout_analysis_report import (
    LayoutAnalysisReport,
    OversizedFamily,
)

from familybook.layout.analysis.layout_profile import (
    DistributionEntry,
    FamilyGeometryStatistics,
    FamilyStatistics,
    LayoutProfile,
    MultipleFamilyPersonStatistics,
    RelatedFamilyGroupStatistics,
)


def separator():
    print("=" * 70)


def main():

    current_geometry = GeometryScenario(
        name="Current Geometry",
        chart_width=240.0,
        chart_height=138.0,
        box_width=40.0,
        box_height=25.0,
        spouse_gap=12.0,
        sibling_gap=8.0,
        generation_gap=15.0,
        child_row_gap=10.0,
        family_gap=12.0,
    )

    layout_profile = LayoutProfile(
        family_statistics=FamilyStatistics(
            total_families=902,
            families_without_children=213,
            families_with_children=689,
            minimum_children=0,
            mean_children=2.71,
            median_children=2.0,
            p75_children=4.0,
            p90_children=6.0,
            p95_children=9.0,
            p99_children=12.0,
            maximum_children=16,
            largest_family_id="F-000509",
            largest_family_child_count=16,
            child_count_distribution=(
                DistributionEntry(
                    value=0,
                    count=213,
                ),
            ),
        ),

        multiple_family_person_statistics=(
            MultipleFamilyPersonStatistics(
                persons_participating_in_families=1702,
                persons_with_one_family=1639,
                persons_with_multiple_families=63,
                maximum_families_per_person=6,
                most_connected_person_id="P-001809",
                most_connected_person_name=(
                    "سيف بن حمود بن احمد"
                ),
                most_connected_person_family_count=6,
                family_count_distribution=(
                    DistributionEntry(
                        value=1,
                        count=1639,
                    ),
                ),
            )
        ),

        related_family_group_statistics=(
            RelatedFamilyGroupStatistics(
                persons_with_related_family_groups=63,

                minimum_families_per_group=2,
                mean_families_per_group=2.62,
                median_families_per_group=2.0,
                maximum_families_per_group=6,

                minimum_children_per_group=0,
                mean_children_per_group=8.75,
                median_children_per_group=8.0,

                p75_children_per_group=13.0,
                p90_children_per_group=16.8,
                p95_children_per_group=18.0,
                p99_children_per_group=20.76,

                maximum_children_per_group=22,

                most_families_group_person_id=(
                    "P-001809"
                ),
                most_families_group_person_name=(
                    "سيف بن حمود بن احمد"
                ),
                most_families_group_family_count=6,
                most_families_group_child_count=19,

                most_children_group_person_id=(
                    "P-002652"
                ),
                most_children_group_person_name=(
                    "علي بن سالم بن مسعود"
                ),
                most_children_group_family_count=3,
                most_children_group_child_count=22,

                family_count_distribution=(
                    DistributionEntry(
                        value=2,
                        count=39,
                    ),
                ),

                child_count_distribution=(
                    DistributionEntry(
                        value=22,
                        count=1,
                    ),
                ),
            )
        ),

        family_geometry_statistics=(
            FamilyGeometryStatistics(
                total_families=902,
                child_row_capacity=5,
                families_fitting_single_chart_chunk=901,
                families_not_fitting_single_chart_chunk=1,

                minimum_required_height=25.0,
                mean_required_height=61.26,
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
                        value=4,
                        count=1,
                    ),
                ),
            )
        ),
    )

    current_packing = GeometryScenarioResult(
        scenario_name="Current Geometry",
        total_families=902,
        oversized_families=1,
        total_chart_chunks=566,
        single_family_chunks=323,
        multi_family_chunks=243,
        mean_families_per_chunk=1.59,
        median_families_per_chunk=1.0,
        maximum_families_per_chunk=6,
        total_rows=654,
        mean_rows_per_chunk=1.16,
        median_rows_per_chunk=1.0,
        maximum_rows_per_chunk=3,
        mean_used_width=190.95,
        median_used_width=196.0,
        mean_remaining_width=49.05,
        median_remaining_width=44.0,
        mean_used_height=79.16,
        median_used_height=65.0,
        mean_remaining_height=58.84,
        median_remaining_height=73.0,
    )

    oversized_family = OversizedFamily(
        family_id="F-000509",
        spouse_1_name="اسد بن ربيعة بن ماجد",
        spouse_2_name="فاطمة بنت أحمد التجريبي",
        child_count=16,
        required_width=232.0,
        required_height=170.0,
        available_width=240.0,
        available_height=138.0,
    )

    improved_scenario = GeometryScenarioResult(
        scenario_name="Chart Height 142",
        total_families=902,
        oversized_families=1,
        total_chart_chunks=394,
        single_family_chunks=142,
        multi_family_chunks=252,
        mean_families_per_chunk=2.29,
        median_families_per_chunk=2.0,
        maximum_families_per_chunk=6,
        total_rows=654,
        mean_rows_per_chunk=1.66,
        median_rows_per_chunk=2.0,
        maximum_rows_per_chunk=3,
        mean_used_width=190.95,
        median_used_width=196.0,
        mean_remaining_width=49.05,
        median_remaining_width=44.0,
        mean_used_height=118.96,
        median_used_height=142.0,
        mean_remaining_height=23.04,
        median_remaining_height=0.0,
    )

    report = LayoutAnalysisReport(
        current_geometry=current_geometry,
        layout_profile=layout_profile,
        current_packing=current_packing,
        oversized_families=(
            oversized_family,
        ),
        scenario_results=(
            improved_scenario,
        ),
    )

    separator()
    print("LAYOUT ANALYSIS REPORT VERIFICATION")
    separator()

    print()
    print(
        f"Current Geometry     : "
        f"{report.current_geometry.name}"
    )

    print(
        f"Families             : "
        f"{report.layout_profile.family_statistics.total_families}"
    )

    print(
        f"Chart Chunks         : "
        f"{report.current_packing.total_chart_chunks}"
    )

    print(
        f"Oversized Families   : "
        f"{len(report.oversized_families)}"
    )

    print(
        f"Scenario Results     : "
        f"{len(report.scenario_results)}"
    )

    print()
    print("Oversized Family")
    print("-" * 70)

    item = report.oversized_families[0]

    print(
        f"Family               : "
        f"{item.family_id}"
    )

    print(
        f"Spouses              : "
        f"{item.spouse_1_name} / "
        f"{item.spouse_2_name}"
    )

    print(
        f"Children             : "
        f"{item.child_count}"
    )

    print(
        f"Required             : "
        f"{item.required_width} × "
        f"{item.required_height} mm"
    )

    print()
    print("Optimization Scenario")
    print("-" * 70)

    scenario = report.scenario_results[0]

    print(
        f"Scenario             : "
        f"{scenario.scenario_name}"
    )

    print(
        f"Chart Chunks         : "
        f"{scenario.total_chart_chunks}"
    )

    assert (
        report.layout_profile
        .family_statistics
        .total_families
        == 902
    )

    assert (
        report.current_packing.total_chart_chunks
        == 566
    )

    assert (
        len(report.oversized_families)
        == 1
    )

    assert (
        report.oversized_families[0].family_id
        == "F-000509"
    )

    assert (
        len(report.scenario_results)
        == 1
    )

    assert (
        report.scenario_results[0]
        .total_chart_chunks
        == 394
    )

    print()
    separator()
    print(
        "[PASS] Layout Analysis Report model "
        "created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()