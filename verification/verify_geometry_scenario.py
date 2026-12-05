#!/usr/bin/env python3

"""
Geometry Scenario Verification.

Verifies the immutable GeometryScenario model using
the current Layout geometry values.

No Family analysis or packing is performed.
"""

from familybook.layout.analysis.geometry_scenario import (
    GeometryScenario,
)


def separator():
    print("=" * 70)


def main():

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

    separator()
    print("GEOMETRY SCENARIO VERIFICATION")
    separator()

    print()
    print(
        f"Scenario        : "
        f"{scenario.name}"
    )

    print(
        f"Chart Area      : "
        f"{scenario.chart_width:.1f} × "
        f"{scenario.chart_height:.1f} mm"
    )

    print(
        f"Person Box      : "
        f"{scenario.box_width:.1f} × "
        f"{scenario.box_height:.1f} mm"
    )

    print(
        f"Spouse Gap      : "
        f"{scenario.spouse_gap:.1f} mm"
    )

    print(
        f"Sibling Gap     : "
        f"{scenario.sibling_gap:.1f} mm"
    )

    print(
        f"Generation Gap  : "
        f"{scenario.generation_gap:.1f} mm"
    )

    print(
        f"Child Row Gap   : "
        f"{scenario.child_row_gap:.1f} mm"
    )

    print(
        f"Family Gap      : "
        f"{scenario.family_gap:.1f} mm"
    )

    assert scenario.name == "Current Geometry"
    assert scenario.chart_width == 240.0
    assert scenario.chart_height == 138.0
    assert scenario.box_width == 40.0
    assert scenario.box_height == 25.0
    assert scenario.family_gap == 12.0

    print()
    separator()
    print(
        "[PASS] Geometry Scenario model created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()