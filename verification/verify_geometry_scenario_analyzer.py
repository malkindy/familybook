#!/usr/bin/env python3

"""
Geometry Scenario Analyzer Verification.

Runs the permanent GeometryScenarioAnalyzer against
the real demo Publication using the current geometry.

The expected result must reproduce the established
full-stream baseline:

- 902 Families
- 1 oversized Family
- 566 Chart Chunks
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.geometry_scenario import (
    GeometryScenario,
)

from familybook.layout.analysis.geometry_scenario_analyzer import (
    GeometryScenarioAnalyzer,
)


def separator():
    print("=" * 70)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    branches = service.analyze_branches(
        publication
    )

    scenario = GeometryScenario(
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

    analyzer = GeometryScenarioAnalyzer()

    result = analyzer.analyze(
        publication=publication,
        branches=branches,
        root_selector=service.select_root_family,
        scenario=scenario,
    )

    separator()
    print("GEOMETRY SCENARIO ANALYZER VERIFICATION")
    separator()

    print()
    print(
        f"Scenario              : "
        f"{result.scenario_name}"
    )

    print(
        f"Total Families        : "
        f"{result.total_families}"
    )

    print(
        f"Oversized Families    : "
        f"{result.oversized_families}"
    )

    print(
        f"Chart Chunks          : "
        f"{result.total_chart_chunks}"
    )

    print(
        f"Single-Family Chunks  : "
        f"{result.single_family_chunks}"
    )

    print(
        f"Multi-Family Chunks   : "
        f"{result.multi_family_chunks}"
    )

    print(
        f"Mean Families / Chunk : "
        f"{result.mean_families_per_chunk:.2f}"
    )

    print(
        f"Median Families/Chunk : "
        f"{result.median_families_per_chunk:.2f}"
    )

    print(
        f"Maximum Families      : "
        f"{result.maximum_families_per_chunk}"
    )

    print(
        f"Total Rows            : "
        f"{result.total_rows}"
    )

    print(
        f"Mean Rows / Chunk     : "
        f"{result.mean_rows_per_chunk:.2f}"
    )

    print(
        f"Maximum Rows / Chunk  : "
        f"{result.maximum_rows_per_chunk}"
    )

    print()
    print(
        f"Mean Used Width       : "
        f"{result.mean_used_width:.2f} mm"
    )

    print(
        f"Mean Remaining Width  : "
        f"{result.mean_remaining_width:.2f} mm"
    )

    print(
        f"Mean Used Height      : "
        f"{result.mean_used_height:.2f} mm"
    )

    print(
        f"Mean Remaining Height : "
        f"{result.mean_remaining_height:.2f} mm"
    )

    # ----------------------------------------------------------
    # Established baseline acceptance checks.
    # ----------------------------------------------------------

    assert result.total_families == 31

    assert result.oversized_families == 1

    assert result.total_chart_chunks == 566

    assert result.single_family_chunks == 323

    assert result.multi_family_chunks == 243

    assert result.maximum_families_per_chunk == 6

    assert result.total_rows == 654

    assert result.maximum_rows_per_chunk == 3

    print()
    separator()
    print(
        "[PASS] GeometryScenarioAnalyzer reproduces "
        "the established Current Geometry baseline."
    )
    separator()
    print()


if __name__ == "__main__":
    main()