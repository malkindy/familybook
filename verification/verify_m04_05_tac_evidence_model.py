#!/usr/bin/env python3
"""FB-M04-05B1 — TAC evidence model and backward compatibility."""

from dataclasses import FrozenInstanceError, fields

from familybook.production.artifact_inspection import (
    ArtifactInspection,
    TotalInkCoverageEvidence,
)


def main():
    field = next(
        f for f in fields(ArtifactInspection)
        if f.name == "total_ink_coverage_evidence"
    )
    assert field.default is None, "Existing artifact inspections must remain compatible"

    unknown = TotalInkCoverageEvidence(
        artifact_sha256="a" * 64,
        source="unverified probe",
        tool_version="0",
        configuration="none",
        output_condition="unknown",
        created_at="2026-10-17T00:00:00Z",
        limit_percent=300.0,
    )
    assert unknown.observed_max_percent is None
    assert unknown.authoritative is False
    assert unknown.coverage_complete is False
    assert unknown.unsupported_features == ()

    observed = TotalInkCoverageEvidence(
        artifact_sha256="b" * 64,
        source="synthetic verification fixture",
        tool_version="test",
        configuration="CMYK output",
        output_condition="test-condition",
        created_at="2026-10-17T00:00:00Z",
        limit_percent=300.0,
        observed_max_percent=290.0,
        uncertainty_percent=1.0,
        worst_page=2,
        worst_location=(24.0, 42.0),
        measurement_precision_percent=0.1,
        coverage_complete=True,
        authoritative=True,
        evidence_integrity_reference="synthetic-only",
    )
    assert observed.worst_page == 2
    assert observed.observed_max_percent == 290.0
    try:
        observed.coverage_complete = False
    except FrozenInstanceError:
        pass
    else:
        raise AssertionError("Evidence must be immutable")
    print("[PASS] M04-05B1 TAC evidence model and legacy compatibility")


if __name__ == "__main__":
    main()
