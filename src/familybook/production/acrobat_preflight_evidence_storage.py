"""Immutable project-local retention of manually supplied Acrobat reports.

Storage alone does not authenticate the PDF examined by Acrobat or register a
preflight run. Callers must complete those steps through approved contracts.
"""

from dataclasses import dataclass
import hashlib
import json
import os
import stat
import re
from contextlib import ExitStack
from pathlib import Path, PurePosixPath
import tempfile
from uuid import uuid4

from familybook.production.acrobat_preflight_report_parser import (
    AcrobatPreflightReport,
    parse_acrobat_preflight_report,
)


@dataclass(frozen=True)
class RetainedAcrobatPreflightEvidence:
    file_reference: str
    checksum: str
    file_size_bytes: int
    report: AcrobatPreflightReport


def verify_retained_report_integrity(
    project_directory: Path, report_reference: str, report_checksum: str | None
) -> bool:
    """Verify retained bytes, not the identity of the PDF examined by Acrobat."""
    if not isinstance(report_reference, str) or not isinstance(report_checksum, str):
        return False
    reference = PurePosixPath(report_reference)
    if (reference.parent != PurePosixPath("production/preflight")
        or reference.as_posix() != report_reference
        or not re.fullmatch(r"acrobat-[0-9a-f]{32}\.pdf", reference.name)
        or not re.fullmatch(r"[0-9a-fA-F]{64}", report_checksum)):
        return False
    try:
        with ExitStack() as stack:
            flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
            fd = os.open(Path(project_directory).resolve(strict=True), flags)
            stack.callback(os.close, fd)
            for name in ("production", "preflight"):
                fd = os.open(name, flags, dir_fd=fd)
                stack.callback(os.close, fd)
            report_fd = os.open(reference.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
            with os.fdopen(report_fd, "rb") as stream:
                if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                    return False
                if stream.read(5) != b"%PDF-":
                    return False
                stream.seek(0)
                digest = hashlib.sha256()
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(block)
                return digest.hexdigest() == report_checksum.lower()
    except (OSError, ValueError, TypeError):
        return False


def read_profile_comparison_attestation(
    project_directory: Path, report_reference: str, report_checksum: str | None
) -> dict | None:
    """Read the immutable import-time comparison, never current profile values.

    Legacy runs without an attestation return None. Invalid or inconsistent
    evidence is not presented as an authenticated historical comparison.
    """
    if not verify_retained_report_integrity(project_directory, report_reference, report_checksum):
        return None
    try:
        root = Path(project_directory).resolve(strict=True)
        reference = Path(report_reference)
        if reference.is_absolute() or reference.suffix.lower() != ".pdf":
            return None
        report = (root / reference).resolve(strict=True)
        evidence_dir = (root / "production" / "preflight").resolve(strict=True)
        if report.parent != evidence_dir or not report.name.startswith("acrobat-"):
            return None
        attestation_path = report.with_suffix(".attestation.json")
        if attestation_path.is_symlink():
            return None
        with attestation_path.open("r", encoding="utf-8") as stream:
            record = json.load(stream)
        if not isinstance(record, dict):
            return None
        if record.get("retained_report_reference") != reference.as_posix():
            return None
        if not report_checksum or record.get("retained_report_sha256") != report_checksum:
            return None
        if record.get("profile_comparison") not in (
            "MATCH", "MISMATCH", "NOT_CONFIGURED", "NOT_REPORTED"
        ):
            return None
        return {
            "configured_preflight_profile": record.get("configured_preflight_profile"),
            "acrobat_reported_profile": record.get("acrobat_reported_profile"),
            "profile_comparison": record["profile_comparison"],
        }
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return None


class AcrobatPreflightEvidenceStorage:
    def __init__(self, project_directory: Path) -> None:
        self._project_directory = Path(project_directory).resolve(strict=True)
        if not self._project_directory.is_dir():
            raise ValueError("project_directory must be an existing directory")

    def retain(
        self, source_report: Path, *, attestation: dict | None = None
    ) -> RetainedAcrobatPreflightEvidence:
        """Validate, retain without overwrite, and parse the retained bytes.

        If parsing fails, the new copy is removed. If a later persistence
        operation fails, callers must retain the returned evidence for recovery.
        """
        source = Path(source_report).resolve(strict=True)
        if not source.is_file() or source.suffix.lower() != ".pdf":
            raise ValueError("source_report must be an existing PDF file")
        storage = self._project_directory / "production" / "preflight"
        storage.mkdir(parents=True, exist_ok=True)
        destination = storage / f"acrobat-{uuid4().hex}.pdf"
        attestation_path = destination.with_suffix(".attestation.json")
        staging_path = None
        digest = hashlib.sha256()
        size = 0
        try:
            with tempfile.NamedTemporaryFile(
                mode="wb", prefix=".staging-", suffix=".pdf",
                dir=storage, delete=False,
            ) as staged:
                staging_path = Path(staged.name)
                with source.open("rb") as stream:
                    while block := stream.read(1024 * 1024):
                        staged.write(block)
                        digest.update(block)
                        size += len(block)
                staged.flush()
                os.fsync(staged.fileno())
            if size <= 5:
                raise ValueError("PDF report is empty or incomplete")
            os.link(staging_path, destination)
            try:
                report = parse_acrobat_preflight_report(destination)
                if attestation is not None:
                    record = dict(attestation)
                    record["retained_report_sha256"] = digest.hexdigest()
                    record["retained_report_reference"] = (
                        destination.relative_to(self._project_directory).as_posix()
                    )
                    # Exclusive creation; never replace a prior audit record.
                    with attestation_path.open("x", encoding="utf-8") as output:
                        json.dump(record, output, ensure_ascii=False, indent=2)
                        output.write("\n")
                        output.flush()
                        os.fsync(output.fileno())
            except Exception:
                attestation_path.unlink(missing_ok=True)
                destination.unlink(missing_ok=True)
                raise
        finally:
            if staging_path is not None:
                staging_path.unlink(missing_ok=True)
        return RetainedAcrobatPreflightEvidence(
            file_reference=destination.relative_to(self._project_directory).as_posix(),
            checksum=digest.hexdigest(),
            file_size_bytes=size,
            report=report,
        )
