#!/usr/bin/env python3

"""
Geometry Configuration Verification.

Verifies construction of the immutable geometry
configuration used by layout analysis.
"""

from familybook.layout.analysis.geometry_configuration import (
    GeometryConfiguration,
)


def separator():
    print("=" * 70)


def main():

    configuration = GeometryConfiguration(
        chart_width=240.0,
        chart_height=138.0,
        box_width=40.0,
        box_height=25.0,
        spouse_gap=12.0,
        sibling_gap=8.0,
        generation_gap=15.0,
        child_row_gap=10.0,
    )

    separator()
    print("GEOMETRY CONFIGURATION VERIFICATION")
    separator()

    print()
    print(
        f"Chart Area      : "
        f"{configuration.chart_width} × "
        f"{configuration.chart_height} mm"
    )

    print(
        f"Person Box      : "
        f"{configuration.box_width} × "
        f"{configuration.box_height} mm"
    )

    print(
        f"Spouse Gap      : "
        f"{configuration.spouse_gap} mm"
    )

    print(
        f"Sibling Gap     : "
        f"{configuration.sibling_gap} mm"
    )

    print(
        f"Generation Gap  : "
        f"{configuration.generation_gap} mm"
    )

    print(
        f"Child Row Gap   : "
        f"{configuration.child_row_gap} mm"
    )

    assert configuration.chart_width == 240.0
    assert configuration.chart_height == 138.0
    assert configuration.box_width == 40.0
    assert configuration.box_height == 25.0
    assert configuration.spouse_gap == 12.0
    assert configuration.sibling_gap == 8.0
    assert configuration.generation_gap == 15.0
    assert configuration.child_row_gap == 10.0

    print()
    separator()
    print(
        "[PASS] Geometry Configuration created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()