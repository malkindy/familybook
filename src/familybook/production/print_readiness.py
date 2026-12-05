"""Conservative readiness policy; evidence verification belongs to the caller."""
from dataclasses import dataclass

from familybook.db.contracts import (
    ProductionEvaluationHistoryRecord,
    ProductionPreflightRunHistoryRecord,
)
from familybook.production.model import ProductionProfileDefinition


@dataclass(frozen=True)
class PrintReadiness:
    status: str
    reasons: tuple[str, ...]


def assess_print_readiness(
    *, artifact_id: int, profile: ProductionProfileDefinition | None,
    evaluation: ProductionEvaluationHistoryRecord | None = None,
    external_run: ProductionPreflightRunHistoryRecord | None = None,
    artifact_verified: bool = False,
    evaluation_profile_verified: bool = False,
    external_evidence_verified: bool = False,
    standard_compliance_verified: bool = False,
    coverage_verified: bool = False,
) -> PrintReadiness:
    """Assess technical readiness, not human print approval.

    Verification flags must come from independent checks, never from a PASS
    label or operator confirmation alone. Defaults deliberately prevent READY.
    The caller selects the latest records for the artifact.
    """
    failures = []
    incomplete = []
    if not artifact_verified:
        incomplete.append("Registered PDF integrity not verified")
    properties = {p.code: p.value for p in profile.properties} if profile else {}
    if profile is None:
        incomplete.append("Production profile unavailable")
    if not coverage_verified:
        incomplete.append("Complete technical requirement coverage not verified")
    if evaluation is None or evaluation.production_artifact_id != artifact_id:
        incomplete.append("Internal evaluation for this artifact unavailable")
    else:
        if not evaluation_profile_verified:
            incomplete.append("Internal evaluation profile currency not verified")
        if evaluation.evaluation_result == "FAIL":
            failures.append("Recorded internal evaluation failed")
        elif evaluation.evaluation_result != "PASS":
            incomplete.append("Internal evaluation incomplete")
        if not evaluation.findings:
            incomplete.append("Internal findings unavailable")
        for finding in evaluation.findings:
            if finding.production_evaluation_id != evaluation.production_evaluation_id:
                incomplete.append("Finding belongs to another evaluation")
            elif finding.evaluation_result == "FAIL":
                failures.append(finding.requirement_code + ": FAIL")
            elif finding.evaluation_result != "PASS":
                incomplete.append(finding.requirement_code + ": not evaluated")
    required_profile = properties.get("PREFLIGHT_PROFILE_REFERENCE")
    standard_required = bool(properties.get("PDF_STANDARD"))
    external_required = bool(required_profile)
    if standard_required and not standard_compliance_verified:
        incomplete.append("Full required PDF standard compliance not verified")
    if external_run is None or external_run.production_artifact_id != artifact_id:
        if external_required:
            incomplete.append("Required external evidence for this artifact unavailable")
    elif external_run.execution_status != "COMPLETED":
        if external_required:
            incomplete.append("External preflight not completed")
    else:
        if external_run.preflight_result == "FAIL":
            failures.append("Recorded external preflight failed")
        elif external_required and external_run.preflight_result != "PASS":
            incomplete.append("External preflight inconclusive")
        if external_required or external_run.preflight_result == "PASS":
            if not external_evidence_verified:
                incomplete.append("External evidence identity and integrity not verified")
            if required_profile and external_run.preflight_profile_reference != required_profile:
                incomplete.append("External preflight profile mismatch")

    return PrintReadiness(
        "NOT_READY" if failures else "INCOMPLETE" if incomplete else "READY",
        tuple(failures + incomplete),
    )
