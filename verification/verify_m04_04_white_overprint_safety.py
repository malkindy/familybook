#!/usr/bin/env python3
"""FB-M04-04B3 — White-overprint finding precedence and conservatism."""
from dataclasses import replace
from familybook.production.artifact_inspection import OverprintInspection
from familybook.production.white_overprint_safety import evaluate_white_overprint_safety as evaluate


def main():
    base = OverprintInspection(
        page_number=1, operation="f", stroking=False, overprint=True,
        overprint_mode=1, color_space="DeviceCMYK",
        color_components=(0.0, 0.0, 0.0, 0.0),
        paints=True, white_ink=True, color_interpretation_supported=True,
        operation_coverage_complete=True, exception_verified=False,
    )
    assert evaluate((base,), artifact_bound=True)[0] == "FAIL"
    assert evaluate((base, replace(base, paints=None)), artifact_bound=True)[0] == "FAIL"
    assert evaluate((base,), artifact_bound=False)[0] == "NOT_EVALUATED"
    assert evaluate((replace(base, paints=None),), artifact_bound=True)[0] == "NOT_EVALUATED"
    assert evaluate((replace(base, color_interpretation_supported=False),), artifact_bound=True)[0] == "NOT_EVALUATED"
    assert evaluate((replace(base, operation_coverage_complete=False),), artifact_bound=True)[0] == "FAIL"
    assert evaluate((replace(base, exception_verified=None),), artifact_bound=True)[0] == "NOT_EVALUATED"
    assert evaluate((replace(base, exception_verified=True),), artifact_bound=True, artifact_coverage_complete=True)[0] == "PASS"
    assert evaluate((replace(base, white_ink=False),), artifact_bound=True, artifact_coverage_complete=True)[0] == "PASS"
    assert evaluate((replace(base, paints=False),), artifact_bound=True, artifact_coverage_complete=True)[0] == "PASS"
    assert evaluate((replace(base, white_ink=False),), artifact_bound=True)[0] == "NOT_EVALUATED"
    assert evaluate((), artifact_bound=True)[0] == "NOT_EVALUATED"
    print("[PASS] M04-04B3 independent white-overprint safety evaluator")


if __name__ == "__main__":
    main()
