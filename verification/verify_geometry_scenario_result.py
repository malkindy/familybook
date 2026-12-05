#!/usr/bin/env python3

"""
Geometry Scenario Result Verification.

Verifies the immutable GeometryScenarioResult model
using measurements from the current Layout geometry.

No Family analysis or packing is performed.
"""

from familybook.layout.analysis.geometry_scenario_result import (
    GeometryScenarioResult,
)


def separator():
    print("=" * 70)


def main():

    result = GeometryScenarioResult(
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

    separator()
    print("GEOMETRY SCENARIO RESULT VERIFICATION")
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

    assert result.scenario_name == "Current Geometry"
    assert result.total_families == 902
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
        "[PASS] Geometry Scenario Result model "
        "created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()