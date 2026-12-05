#!/usr/bin/env python3

"""
Layout Analysis Service Verification.

Verifies that LayoutService.analyze_layout() produces
the consolidated real development Layout Analysis Report.

The verification checks:

- current Theme geometry;
- factual Family statistics;
- current Chart Chunk packing;
- oversized Family identification;
- optional scenario analysis.

This is the production-facing consolidated report path.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.geometry_scenario import (
    GeometryScenario,
)


def separator():
    print("=" * 70)


def main():

    service = LayoutService()

    optimization_scenario = GeometryScenario(
        name="Chart Height 142",
        chart_width=240.0,
        chart_height=142.0,
        box_width=40.0,
        box_height=25.0,
        spouse_gap=12.0,
        sibling_gap=8.0,
        generation_gap=15.0,
        child_row_gap=10.0,
        family_gap=12.0,
    )

    report = service.analyze_layout(
        "demo",
        page_side="RIGHT",
        scenarios=(
            optimization_scenario,
        ),
    )

    family = (
        report.layout_profile
        .family_statistics
    )

    geometry = (
        report.layout_profile
        .family_geometry_statistics
    )

    packing = (
        report.current_packing
    )

    separator()
    print("CONSOLIDATED LAYOUT ANALYSIS VERIFICATION")
    separator()

    print()
    print("CURRENT GEOMETRY")
    print("-" * 70)

    print(
        f"Chart Area          : "
        f"{report.current_geometry.chart_width:.1f} × "
        f"{report.current_geometry.chart_height:.1f} mm"
    )

    print(
        f"Person Box          : "
        f"{report.current_geometry.box_width:.1f} × "
        f"{report.current_geometry.box_height:.1f} mm"
    )

    print(
        f"Family Gap          : "
        f"{report.current_geometry.family_gap:.1f} mm"
    )

    print()
    print("FAMILY STRUCTURE")
    print("-" * 70)

    print(
        f"Families            : "
        f"{family.total_families}"
    )

    print(
        f"Without children    : "
        f"{family.families_without_children}"
    )

    print(
        f"With children       : "
        f"{family.families_with_children}"
    )

    print(
        f"Maximum children    : "
        f"{family.maximum_children}"
    )

    print()
    print("FAMILY GEOMETRY")
    print("-" * 70)

    print(
        f"Child row capacity  : "
        f"{geometry.child_row_capacity}"
    )

    print(
        f"Fit one chunk       : "
        f"{geometry.families_fitting_single_chart_chunk}"
    )

    print(
        f"Do not fit          : "
        f"{geometry.families_not_fitting_single_chart_chunk}"
    )

    print()
    print("CURRENT PACKING")
    print("-" * 70)

    print(
        f"Chart Chunks        : "
        f"{packing.total_chart_chunks}"
    )

    print(
        f"Single-Family       : "
        f"{packing.single_family_chunks}"
    )

    print(
        f"Multi-Family        : "
        f"{packing.multi_family_chunks}"
    )

    print(
        f"Families / Chunk    : "
        f"{packing.mean_families_per_chunk:.2f}"
    )

    print(
        f"Total Rows          : "
        f"{packing.total_rows}"
    )

    print(
        f"Mean Remaining W    : "
        f"{packing.mean_remaining_width:.2f} mm"
    )

    print(
        f"Mean Remaining H    : "
        f"{packing.mean_remaining_height:.2f} mm"
    )

    print()
    print("OVERSIZED FAMILIES")
    print("-" * 70)

    print(
        f"Count               : "
        f"{len(report.oversized_families)}"
    )

    for oversized in report.oversized_families:

        print()

        print(
            f"Family              : "
            f"{oversized.family_id}"
        )

        print(
            f"Spouses             : "
            f"{oversized.spouse_1_name} / "
            f"{oversized.spouse_2_name}"
        )

        print(
            f"Children            : "
            f"{oversized.child_count}"
        )

        print(
            f"Required            : "
            f"{oversized.required_width:.1f} × "
            f"{oversized.required_height:.1f} mm"
        )

    print()
    print("SCENARIO RESULTS")
    print("-" * 70)

    for result in report.scenario_results:

        chunk_delta = (
            result.total_chart_chunks
            - packing.total_chart_chunks
        )

        chunk_percent = (
            chunk_delta
            / packing.total_chart_chunks
            * 100.0
        )

        print()

        print(
            f"Scenario            : "
            f"{result.scenario_name}"
        )

        print(
            f"Chart Chunks        : "
            f"{result.total_chart_chunks}"
        )

        print(
            f"Change              : "
            f"{chunk_delta} "
            f"({chunk_percent:.2f}%)"
        )

        print(
            f"Families / Chunk    : "
            f"{result.mean_families_per_chunk:.2f}"
        )

    # ==========================================================
    # Established real baseline.
    # ==========================================================

    assert (
        report.current_geometry.chart_width
        == 240.0
    )

    assert (
        report.current_geometry.chart_height
        == 138.0
    )

    assert (
        report.current_geometry.box_width
        == 40.0
    )

    assert (
        report.current_geometry.box_height
        == 25.0
    )

    assert (
        family.total_families
        == 31
    )

    assert (
        geometry.families_not_fitting_single_chart_chunk
        == 1
    )

    assert (
        packing.total_chart_chunks
        == 566
    )

    assert (
        packing.single_family_chunks
        == 323
    )

    assert (
        packing.multi_family_chunks
        == 243
    )

    assert (
        packing.total_rows
        == 654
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
        "[PASS] LayoutService.analyze_layout() produced "
        "the complete consolidated Layout Analysis Report."
    )
    separator()
    print()


if __name__ == "__main__":
    main()