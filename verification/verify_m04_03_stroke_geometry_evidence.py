#!/usr/bin/env python3
"""M04-03B1: Verify immutable artifact-bound source stroke evidence."""

import sys
from dataclasses import FrozenInstanceError
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from familybook.production.stroke_geometry_evidence import (
    STROKE_KINDS, StrokeGeometryEvidence, StrokeMeasurement,
)


def rejects(action, exception=ValueError):
    try:
        action()
    except exception:
        return
    raise AssertionError(f"Expected {exception.__name__}")


def main():
    measurements = tuple(
        StrokeMeasurement(kind, 0.5, True) for kind in sorted(STROKE_KINDS)
    )
    artifact_hash = "a" * 64
    evidence = StrokeGeometryEvidence(
        artifact_hash, "FAMILYBOOK_RENDER_GEOMETRY", measurements
    )
    assert evidence.artifact_sha256 == artifact_hash
    print("[PASS] Evidence identifies exact PDF checksum")
    assert len(evidence.measurements) == 4
    print("[PASS] All four generated stroke categories recorded")
    rejects(lambda: setattr(evidence, "artifact_sha256", "b" * 64), FrozenInstanceError)
    rejects(lambda: setattr(measurements[0], "width_pt", 1), FrozenInstanceError)
    print("[PASS] Evidence and measurements are immutable")
    rejects(lambda: StrokeGeometryEvidence("invalid", evidence.source, measurements))
    rejects(lambda: StrokeGeometryEvidence(artifact_hash, "CURRENT_THEME", measurements))
    print("[PASS] Artifact identity and evidence provenance validated")
    rejects(lambda: StrokeGeometryEvidence(artifact_hash, evidence.source, measurements[:-1]))
    rejects(lambda: StrokeGeometryEvidence(artifact_hash, evidence.source, measurements[:-1] + measurements[:1]))
    print("[PASS] Incomplete and duplicate stroke categories rejected")
    for width in (float("nan"), float("inf"), -0.1, 0):
        rejects(lambda w=width: StrokeMeasurement("SPOUSE", w, True))
    rejects(lambda: StrokeMeasurement("UNKNOWN", 1, True))
    print("[PASS] Invalid stroke measurements rejected")
    assert StrokeMeasurement("MALE_BOX_BORDER", 0, False).present is False
    print("[PASS] Absent optional borders can be represented")
    print("M04-03B1 geometry evidence contract: PASS")


if __name__ == "__main__":
    main()
