"""Read-only extraction of Acrobat PDF Preflight summary reports.

This parser does not establish source-PDF identity or production compliance.
"""

from dataclasses import dataclass
from pathlib import Path
import re

import pymupdf as fitz


class AcrobatPreflightReportError(ValueError):
    """The supplied PDF is not a supported Acrobat summary report."""


@dataclass(frozen=True)
class AcrobatPreflightFinding:
    severity: str
    message: str
    pages: tuple[int, ...]


@dataclass(frozen=True)
class AcrobatPreflightReport:
    document_name: str
    profile: str
    pages_checked: int
    outcome: str
    findings: tuple[AcrobatPreflightFinding, ...]
    processed_at: str
    acrobat_version: str | None


def parse_acrobat_preflight_report(path: str | Path) -> AcrobatPreflightReport:
    """Extract only explicitly reported facts from a supported PDF summary page.

    Raises on unfamiliar summaries rather than guessing PASS or FAIL.
    Does not persist evidence or authenticate the checked source PDF.
    """
    try:
        with fitz.open(str(path)) as pdf:
            if not pdf.is_pdf or pdf.page_count < 1:
                raise AcrobatPreflightReportError("Not a PDF report")
            summary = pdf[0].get_text(sort=False)
    except (OSError, RuntimeError, ValueError) as exc:
        raise AcrobatPreflightReportError("Cannot read PDF report") from exc

    header = re.search(r'^Preflight Summary Report for: (.+)$', summary, re.M)
    profile = re.search(
        r'^Profile: (.+?) \(Processed pages 1 to (\d+)\)$', summary, re.M
    )
    processed = re.search(r'^Processed by .+?, Date: (.+)$', summary, re.M)
    result = re.search(
        r'^Results \(Summary\)\s*\n(.*?)(?=^Document information\s*$)',
        summary, re.M | re.S
    )
    if not all((header, profile, processed, result)):
        raise AcrobatPreflightReportError("Unrecognized Acrobat Preflight summary")

    lines = [line.strip() for line in result.group(1).splitlines() if line.strip()]
    if lines == ["No problems found"]:
        outcome = "PASS"
        findings = ()
    elif lines and lines[0] == "Error" and len(lines) > 1:
        outcome = "FAIL"
        extracted = []
        for message in lines[1:]:
            pages = ()
            page_match = re.search(r'\(\d+ match(?:es)? on \d+ pages?\) - ([\d, ]+)$', message)
            if page_match:
                pages = tuple(int(number.strip()) for number in page_match.group(1).split(','))
                message = message[:page_match.start()].strip()
            extracted.append(AcrobatPreflightFinding("ERROR", message, pages))
        findings = tuple(extracted)
    else:
        raise AcrobatPreflightReportError("Unsupported Preflight result structure")

    version = re.search(r'^Acrobat version: (.+)$', summary, re.M)
    return AcrobatPreflightReport(
        document_name=header.group(1).strip(),
        profile=profile.group(1).strip(),
        pages_checked=int(profile.group(2)),
        outcome=outcome,
        findings=findings,
        processed_at=processed.group(1).strip(),
        acrobat_version=version.group(1).strip() if version else None,
    )
