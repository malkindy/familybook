#!/usr/bin/env python3
"""FB-M04-06B2: synthetic printer-mark evaluation acceptance cases."""

from dataclasses import replace

from familybook.production.printer_marks import (
    PrinterMarkObservation as Observation,
    PrinterMarkRequirement as Requirement,
    PrinterMarksEvidence as Evidence,
)
from familybook.production.printer_marks_evaluator import evaluate_printer_marks

SHA = "a" * 64
REQ = (Requirement("CROP", "REQUIRED"), Requirement("REGISTRATION", "PROHIBITED"))
OBS = (
    Observation(1, "CROP", True, True, True),
    Observation(1, "REGISTRATION", False, None, True),
    Observation(2, "CROP", True, True, True),
    Observation(2, "REGISTRATION", False, None, True),
)
GOOD = Evidence(SHA, OBS, (1, 2), True, True)


def check(expected, evidence=GOOD, requirements=REQ, sha=SHA, pages=2):
    status, message = evaluate_printer_marks(requirements, evidence, artifact_sha256=sha, page_count=pages)
    assert status == expected, (expected, status, message)


def main():
    check("PASS")
    check("NOT_EVALUATED", sha="b" * 64)
    check("NOT_EVALUATED", evidence=None)
    check("NOT_EVALUATED", evidence=replace(GOOD, artifact_coverage_complete=False))
    check("NOT_EVALUATED", evidence=replace(GOOD, inspected_pages=(1,)))
    check("NOT_EVALUATED", evidence=replace(GOOD, inspection_supported=False))
    check("NOT_EVALUATED", evidence=replace(GOOD, unsupported_configurations=("CUSTOM_BAR",)))
    check("NOT_EVALUATED", evidence=replace(GOOD, observations=OBS[:2]))
    check("NOT_EVALUATED", evidence=replace(GOOD, observations=(replace(OBS[0], present=None),) + OBS[1:]))
    check("NOT_EVALUATED", evidence=replace(GOOD, observations=(replace(OBS[0], present=False, inspection_complete=False),) + OBS[1:]))
    check("FAIL", evidence=replace(GOOD, observations=(replace(OBS[0], present=False),) + OBS[1:]))
    check("FAIL", evidence=replace(GOOD, observations=(replace(OBS[1], present=True, configuration_verified=True),) + OBS[2:]))
    check("FAIL", evidence=replace(GOOD, observations=(replace(OBS[0], configuration_verified=False),) + OBS[1:]))
    # Conclusive violations survive unrelated incomplete coverage.
    check("FAIL", evidence=replace(GOOD, artifact_coverage_complete=False, observations=(replace(OBS[1], present=True, configuration_verified=True),)))
    check("NOT_EVALUATED", evidence=replace(GOOD, observations=OBS + (OBS[0],)))
    check("NOT_EVALUATED", requirements=(Requirement("CROP", "REQUIRED"), Requirement("CROP", "PROHIBITED")))
    check("NOT_EVALUATED", requirements=(Requirement("CUSTOM", "REQUIRED"),))
    check("NOT_EVALUATED", requirements=())
    check("NOT_EVALUATED", evidence=replace(GOOD, observations=(replace(OBS[1], present=True, configuration_verified=None),) + OBS[2:]))
    print("[PASS] M04-06B2 conservative printer-mark evidence evaluator")


if __name__ == "__main__":
    main()
