"""FB-M04-05B2: conservative evaluation of final-output TAC evidence."""

import math
from hmac import compare_digest

from familybook.production.artifact_inspection import TotalInkCoverageEvidence


def evaluate_total_ink_coverage(
    evidence: TotalInkCoverageEvidence | None,
    *,
    artifact_sha256: str | None,
    configured_limit_percent: float | None,
) -> tuple[str, str]:
    """Return status and reason; never infer coverage from a sampled maximum.

    A conclusive exceedance can FAIL without full coverage. PASS requires
    authoritative complete coverage, including measurement uncertainty.
    """
    if not isinstance(evidence, TotalInkCoverageEvidence):
        return "NOT_EVALUATED", "Authoritative TAC evidence is unavailable."
    if not (
        isinstance(artifact_sha256, str)
        and len(artifact_sha256) == 64
        and isinstance(evidence.artifact_sha256, str)
        and compare_digest(evidence.artifact_sha256, artifact_sha256)
    ):
        return "NOT_EVALUATED", "TAC evidence does not match the evaluated PDF artifact."
    if not evidence.authoritative or not evidence.evidence_integrity_reference:
        return "NOT_EVALUATED", "TAC measurement authority or evidence integrity is unverified."
    limit = configured_limit_percent
    observed = evidence.observed_max_percent
    uncertainty = evidence.uncertainty_percent
    if not all(
        isinstance(v, (int, float)) and not isinstance(v, bool)
        and math.isfinite(v)
        for v in (limit, evidence.limit_percent, observed, uncertainty)
    ):
        return "NOT_EVALUATED", "TAC limit, observation or uncertainty is missing or invalid."
    if not (0 <= limit <= 400 and 0 <= observed <= 400 and uncertainty >= 0):
        return "NOT_EVALUATED", "TAC measurement or limit is outside its valid range."
    if evidence.limit_percent != limit:
        return "NOT_EVALUATED", "Evidence was evaluated against a different TAC limit."
    if not evidence.output_condition or not evidence.configuration or not evidence.source:
        return "NOT_EVALUATED", "TAC measurement provenance or output condition is missing."
    if observed - uncertainty > limit:
        return "FAIL", "Authoritative final-output TAC exceeds the configured limit."
    if (
        evidence.coverage_complete
        and not evidence.unsupported_features
        and observed + uncertainty <= limit
    ):
        return "PASS", "Complete authoritative TAC evidence is within the configured limit."
    return "NOT_EVALUATED", "TAC coverage, supported interpretation or uncertainty is insufficient."
