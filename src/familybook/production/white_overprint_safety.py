"""FB-M04-04B3 — Independent, conservative white-overprint assessment.

This evaluator never infers actual painting from PDF overprint flags.
"""


def evaluate_white_overprint_safety(
    observations, *, artifact_bound=False, artifact_coverage_complete=False,
    overprint_absence_outcome=None, overprint_absence_issues=None
):
    """Return (status, explanation), with conclusive FAIL precedence.

    artifact_bound must be established by the caller for the exact PDF
    under evaluation. Absence evidence is independent of painting coverage.
    """
    if not artifact_bound or observations is None:
        return (
            "NOT_EVALUATED",
            "Exact-artifact binding or inspection evidence is unavailable.",
        )

    observations = tuple(observations)
    for item in observations:
        if (
            item.overprint is True
            and item.paints is True
            and item.white_ink is True
            and item.color_interpretation_supported is True
            and item.exception_verified is False
        ):
            return (
                "FAIL",
                "Conclusive effective white-overprint paint without a verified exception.",
            )

    if overprint_absence_outcome == "ABSENT":
        if any(item.overprint is True for item in observations):
            return "NOT_EVALUATED", "Contradictory overprint absence and painting evidence."
        if overprint_absence_issues == ():
            return "PASS", "Artifact-bound inventory found no enabled overprint settings."

    if not all(
        item.operation_coverage_complete is True
        and item.paints is not None
        and item.color_interpretation_supported is True
        and item.white_ink is not None
        and (item.exception_verified is True or item.white_ink is False
             or item.overprint is False or item.paints is False)
        for item in observations
    ):
        return (
            "NOT_EVALUATED",
            "Painting behavior, color interpretation, exception or operation coverage is incomplete.",
        )

    # An empty observation set is not proof that all applicable painting
    # operations were inspected; a separate artifact-wide coverage proof
    # is needed in the subsequent implementation stage.
    if not observations:
        return "NOT_EVALUATED", "No artifact-wide painting coverage proof."

    if not artifact_coverage_complete:
        return "NOT_EVALUATED", "Artifact-wide painting coverage is not established."

    return "PASS", "All applicable painting operations are covered and safe."
