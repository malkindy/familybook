#!/usr/bin/env python3
"""FB-M04-06B3: explicit printer-mark requirements and artifact-bound findings."""
from dataclasses import replace
from types import SimpleNamespace

from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition
from familybook.production.printer_marks import (
    PrinterMarkRequirement, PrinterMarkObservation, PrinterMarksEvidence,
)


def main():
    sha = "a" * 64
    profile = ProductionProfileDefinition(
        name="Marks synthetic fixture", description="Verification only",
        printer_name="Synthetic printer", properties=(),
    )
    box = (0.0, 0.0, 600.0, 800.0)
    inspection = SimpleNamespace(
        pdfx_version=None, encrypted=False, has_embedded_files=False,
        has_acroform=False, has_javascript=False, has_open_action=False,
        has_additional_actions=False, has_collection=False,
        three_d_annotation_count=0, movie_annotation_count=0,
        sound_annotation_count=0, screen_annotation_count=0,
        live_transparency_count=0, transfer_function_count=0,
        alternate_image_count=0, output_intent_count=1,
        embedded_icc=True, embedded_icc_sha256="b" * 64,
        page_count=1, media_boxes=(box,), trim_boxes=(box,),
        bleed_boxes=(box,), fonts=(), images=(),
    )
    requirements = (PrinterMarkRequirement("CROP", "REQUIRED"),)
    observation = PrinterMarkObservation(
        page_number=1, kind="CROP", present=True,
        configuration_verified=True, inspection_complete=True,
    )
    evidence = PrinterMarksEvidence(
        artifact_sha256=sha, observations=(observation,),
        inspected_pages=(1,), artifact_coverage_complete=True,
        inspection_supported=True, inspector_name="synthetic",
    )
    checker = ProductionComplianceChecker()

    def finding(ev, digest=sha):
        result = checker.check(
            profile, inspection, artifact_sha256=digest,
            printer_mark_requirements=requirements,
            printer_marks_evidence=ev,
        )
        matches = [f for f in result.findings if f.requirement_code == "PRINTER_MARKS"]
        assert len(matches) == 1
        return matches[0]

    assert finding(None).status == "NOT_EVALUATED"
    assert finding(evidence, "c" * 64).status == "NOT_EVALUATED"
    assert finding(replace(evidence, artifact_coverage_complete=False)).status == "NOT_EVALUATED"
    passed = finding(evidence)
    assert passed.status == "PASS" and not passed.blocks_approval
    missing = replace(observation, present=False, configuration_verified=None)
    failed = finding(replace(evidence, observations=(missing,)))
    assert failed.status == "FAIL" and failed.blocks_approval
    assert finding(replace(evidence, inspection_supported=False)).status == "NOT_EVALUATED"
    baseline = checker.check(profile, inspection, artifact_sha256=sha)
    assert not any(f.requirement_code == "PRINTER_MARKS" for f in baseline.findings)
    configured = replace(profile, properties=(SimpleNamespace(code="PRINTER_MARKS", value="NONE"),))
    result = checker.check(configured, inspection, artifact_sha256=sha)
    row = next(f for f in result.findings if f.requirement_code == "PRINTER_MARKS")
    assert row.status == "NOT_EVALUATED" and row.blocks_approval
    try:
        checker.check(configured, inspection, printer_mark_requirements=())
    except ValueError as exc:
        assert "conflict" in str(exc)
    else:
        raise AssertionError("Configured requirements bypassed")
    print("[PASS] Direct checker respects configured marks without evidence")
    print("[PASS] M04-06B3 printer marks compliance integration")


if __name__ == "__main__":
    main()
