"""FB-M04-06B2: conservative, independent printer-mark evaluation."""

import re

from familybook.production.printer_marks import (
    PrinterMarkRequirement,
    PrinterMarksEvidence,
)

MARK_KINDS = frozenset(("CROP", "REGISTRATION", "COLOR_BAR"))
REQUIREMENT_MODES = frozenset(("REQUIRED", "PROHIBITED", "OPTIONAL"))


def evaluate_printer_marks(
    requirements: tuple[PrinterMarkRequirement, ...],
    evidence: PrinterMarksEvidence | None,
    *,
    artifact_sha256: str | None,
    page_count: int,
) -> tuple[str, str]:
    """Return (status, explanation), without trusting renderer settings.

    A verified presence can establish a prohibited-mark violation without
    global coverage. Absence needs complete inspection of the relevant page.
    PASS requires complete artifact coverage and page/kind observations.
    """
    if (
        evidence is None
        or not isinstance(artifact_sha256, str)
        or re.fullmatch(r"[0-9a-fA-F]{64}", artifact_sha256) is None
        or evidence.artifact_sha256.lower() != artifact_sha256.lower()
    ):
        return "NOT_EVALUATED", "Missing or mismatched final-PDF identity."
    if not isinstance(page_count, int) or isinstance(page_count, bool) or page_count < 1:
        return "NOT_EVALUATED", "Page count is not established."
    if not evidence.inspection_supported or evidence.unsupported_configurations:
        return "NOT_EVALUATED", "Printer-mark inspection or configuration is unsupported."
    if not requirements:
        return "NOT_EVALUATED", "No printer-mark requirements were supplied."

    by_kind = {}
    for requirement in requirements:
        if requirement.kind not in MARK_KINDS or requirement.requirement not in REQUIREMENT_MODES:
            return "NOT_EVALUATED", "Unknown printer-mark requirement."
        if requirement.kind in by_kind:
            return "NOT_EVALUATED", "Duplicate printer-mark requirement."
        by_kind[requirement.kind] = requirement.requirement

    observations = {}
    for item in evidence.observations:
        if (
            not isinstance(item.page_number, int)
            or isinstance(item.page_number, bool)
            or not 1 <= item.page_number <= page_count
            or item.kind not in MARK_KINDS
        ):
            return "NOT_EVALUATED", "Invalid page or mark classification in evidence."
        key = (item.page_number, item.kind)
        if key in observations:
            return "NOT_EVALUATED", "Conflicting or duplicate mark observations."
        observations[key] = item

    # Only independently conclusive violations may short-circuit coverage.
    for (page, kind), item in observations.items():
        mode = by_kind.get(kind)
        if mode == "PROHIBITED" and item.present is True and item.configuration_verified is True:
            return "FAIL", f"Verified prohibited {kind} mark on page {page}."
        if mode == "REQUIRED" and item.present is True and item.configuration_verified is False:
            return "FAIL", f"Verified incorrect {kind} mark configuration on page {page}."
        if mode == "REQUIRED" and item.present is False and item.inspection_complete is True:
            return "FAIL", f"Verified missing required {kind} mark on page {page}."

    expected_pages = set(range(1, page_count + 1))
    if (
        not evidence.artifact_coverage_complete
        or len(evidence.inspected_pages) != page_count
        or set(evidence.inspected_pages) != expected_pages
    ):
        return "NOT_EVALUATED", "Complete final-PDF page coverage is not established."

    for page in expected_pages:
        for kind, mode in by_kind.items():
            item = observations.get((page, kind))
            if item is None or not item.inspection_complete or item.present is None:
                return "NOT_EVALUATED", "Required page/mark inspection evidence is incomplete."
            if mode == "REQUIRED" and not (item.present is True and item.configuration_verified is True):
                return "NOT_EVALUATED", "Required mark placement or appearance is not verified."
            if mode == "PROHIBITED" and item.present is True:
                return "NOT_EVALUATED", "Prohibited mark presence is not conclusively classified."
            if mode == "OPTIONAL" and item.present is True and item.configuration_verified is not True:
                return "NOT_EVALUATED", "Optional mark configuration is not verified."
    return "PASS", "All required printer marks are verified across the finished PDF."
