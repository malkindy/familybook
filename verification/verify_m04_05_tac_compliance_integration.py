#!/usr/bin/env python3
"""FB-M04-05B3: TAC findings require artifact-bound authoritative evidence."""
from dataclasses import replace
from types import SimpleNamespace

from familybook.production.artifact_inspection import TotalInkCoverageEvidence
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord


def main():
    sha = "a" * 64
    profile = ProductionProfileDefinition(
        name="TAC synthetic fixture", description="Verification only",
        printer_name="Synthetic printer",
        properties=(ProductionPropertyRecord(
            code="MAXIMUM_TOTAL_INK_COVERAGE", property_group="COLOR",
            data_type="DECIMAL", value=300.0, unit="percent",
        ),),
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
    evidence = TotalInkCoverageEvidence(
        artifact_sha256=sha, source="synthetic fixture", tool_version="test",
        configuration="synthetic CMYK", output_condition="synthetic output",
        created_at="2026-10-17T00:00:00Z", limit_percent=300.0,
        observed_max_percent=290.0, uncertainty_percent=1.0,
        coverage_complete=True, authoritative=True,
        evidence_integrity_reference="synthetic-only",
    )
    checker = ProductionComplianceChecker()

    def finding(e, digest=sha):
        inspection.total_ink_coverage_evidence = e
        result = checker.check(profile, inspection, artifact_sha256=digest)
        matches = [f for f in result.findings if f.requirement_code == "MAXIMUM_TOTAL_INK_COVERAGE"]
        assert len(matches) == 1
        return matches[0]

    assert finding(None).status == "NOT_EVALUATED"
    assert finding(evidence, "c" * 64).status == "NOT_EVALUATED"
    assert finding(replace(evidence, coverage_complete=False)).status == "NOT_EVALUATED"
    safe = finding(evidence)
    assert safe.status == "PASS" and not safe.blocks_approval
    unsafe = finding(replace(evidence, observed_max_percent=320.0, coverage_complete=False))
    assert unsafe.status == "FAIL" and unsafe.blocks_approval
    assert finding(replace(evidence, observed_max_percent=300.0, uncertainty_percent=2.0)).status == "NOT_EVALUATED"
    assert finding(replace(evidence, authoritative=False)).status == "NOT_EVALUATED"
    assert finding(replace(evidence, limit_percent=290.0)).status == "NOT_EVALUATED"
    assert finding(replace(evidence, unsupported_features=("spot color",))).status == "NOT_EVALUATED"
    assert finding(replace(evidence, unsupported_features=("spot color",), observed_max_percent=320.0)).status == "FAIL"
    print("[PASS] M04-05B3 TAC compliance checker integration")


if __name__ == "__main__":
    main()
