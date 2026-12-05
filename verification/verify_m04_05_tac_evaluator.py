#!/usr/bin/env python3
"""FB-M04-05B2: conservative TAC evaluator acceptance checks."""

from dataclasses import replace
from familybook.production.artifact_inspection import TotalInkCoverageEvidence
from familybook.production.total_ink_coverage import evaluate_total_ink_coverage


def main():
    sha = "a" * 64
    evidence = TotalInkCoverageEvidence(
        artifact_sha256=sha, source="synthetic test fixture", tool_version="test",
        configuration="synthetic CMYK", output_condition="synthetic output",
        created_at="2026-10-17T00:00:00Z", limit_percent=300.0,
        observed_max_percent=290.0, uncertainty_percent=1.0,
        coverage_complete=True, authoritative=True,
        evidence_integrity_reference="synthetic-only",
    )

    def status(item, *, artifact=sha, limit=300.0):
        return evaluate_total_ink_coverage(
            item, artifact_sha256=artifact, configured_limit_percent=limit,
        )[0]

    assert status(evidence) == "PASS"
    assert status(None) == "NOT_EVALUATED"
    assert status(evidence, artifact="b" * 64) == "NOT_EVALUATED"
    assert status(evidence, limit=310.0) == "NOT_EVALUATED"
    assert status(replace(evidence, authoritative=False)) == "NOT_EVALUATED"
    assert status(replace(evidence, coverage_complete=False)) == "NOT_EVALUATED"
    assert status(replace(evidence, unsupported_features=("spot ink",))) == "NOT_EVALUATED"
    assert status(replace(evidence, observed_max_percent=299.5, uncertainty_percent=1.0)) == "NOT_EVALUATED"
    assert status(replace(evidence, observed_max_percent=302.0, coverage_complete=False)) == "FAIL"
    assert status(replace(evidence, observed_max_percent=300.5, uncertainty_percent=1.0)) == "NOT_EVALUATED"
    assert status(replace(evidence, observed_max_percent=float("nan"))) == "NOT_EVALUATED"
    assert status(replace(evidence, uncertainty_percent=None)) == "NOT_EVALUATED"
    print("[PASS] M04-05B2 conservative TAC evaluator")


if __name__ == "__main__":
    main()
