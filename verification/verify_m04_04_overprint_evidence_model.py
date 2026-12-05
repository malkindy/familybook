#!/usr/bin/env python3
"""FB-M04-04B1 — overprint evidence model compatibility verification."""

from familybook.production.artifact_inspection import OverprintInspection


def main():
    legacy = OverprintInspection(
        page_number=1,
        operation="Tj",
        stroking=False,
        overprint=True,
        overprint_mode=0,
        color_space="DeviceCMYK",
        color_components=(0.0, 0.0, 0.0, 0.0),
    )
    assert legacy.paints is None
    assert legacy.white_ink is None
    assert legacy.color_interpretation_supported is None
    assert legacy.operation_coverage_complete is None
    assert legacy.exception_verified is None

    assessed = OverprintInspection(
        page_number=1,
        operation="f",
        stroking=False,
        overprint=True,
        overprint_mode=0,
        color_space="DeviceCMYK",
        color_components=(0.0, 0.0, 0.0, 0.0),
        paints=True,
        white_ink=True,
        color_interpretation_supported=True,
        operation_coverage_complete=False,
        exception_verified=False,
    )
    assert assessed.paints is True
    assert assessed.white_ink is True
    assert assessed.operation_coverage_complete is False
    print("[PASS] M04-04B1 evidence model and legacy compatibility")


if __name__ == "__main__":
    main()
