"""Internal technical evaluation of a registered, retained Production PDF.

Inspection and compliance remain owned by their existing components. The
service never performs direct SQL or treats an incomplete check as approval.
"""

from datetime import datetime, timezone
import hashlib
from pathlib import Path

from familybook.db.contracts import (
    EvaluationFindingInput,
    GetProductionArtifactRequest,
    RecordEvaluationWithFindingsRequest,
)
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.printer_marks_inspector import inspect_printer_marks
from familybook.production.printer_marks import resolve_printer_marks


class ProductionInternalEvaluationService:
    """Append one internal evaluation for a verified registered PDF."""

    def __init__(self, operations, project_directory: Path, *, inspector=None, checker=None, printer_marks_inspector=None):
        self._operations = operations
        self._project_directory = Path(project_directory).resolve(strict=True)
        self._inspector = inspector if inspector is not None else PdfArtifactInspector()
        self._checker = checker if checker is not None else ProductionComplianceChecker()
        self._printer_marks_inspector = (
            printer_marks_inspector if printer_marks_inspector is not None
            else inspect_printer_marks
        )

    def evaluate_artifact(
        self,
        *,
        production_artifact_id: int,
        production_profile,
        requirements_reference: str,
        evaluator_name: str = "Family Book Internal Compliance",
        evaluator_version: str = "M03-06B",
        stroke_evidence=None,
        printer_mark_requirements=None,
    ):
        """Return the database operation result; raise on unsafe/invalid evidence.

        A rejected input or inspection failure is not recorded as PASS. Database
        transaction failures are handled by the existing Operations boundary.
        """
        if type(production_artifact_id) is not int or production_artifact_id <= 0:
            raise ValueError("production_artifact_id must be a positive integer")
        if production_profile is None:
            raise ValueError("production_profile is required")
        for name, value in (
            ("requirements_reference", requirements_reference),
            ("evaluator_name", evaluator_name),
            ("evaluator_version", evaluator_version),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be nonempty")

        lookup = self._operations.execute(
            GetProductionArtifactRequest(production_artifact_id)
        )
        if not lookup.success or lookup.artifact is None:
            raise ValueError("Registered Production Artifact not found")
        artifact = lookup.artifact
        if artifact.artifact_type != "PDF":
            raise ValueError("Registered artifact is not a PDF")

        reference = Path(artifact.file_reference)
        if reference.is_absolute() or ".." in reference.parts:
            raise ValueError("Unsafe registered artifact file reference")
        path = (self._project_directory / reference).resolve(strict=True)
        if not path.is_relative_to(self._project_directory):
            raise ValueError("Registered artifact path escapes the project")
        if not path.is_file() or path.suffix.lower() != ".pdf":
            raise ValueError("Registered PDF is unavailable")

        digest = hashlib.sha256()
        size = 0
        with path.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                raise ValueError("Registered artifact lacks PDF header")
            stream.seek(0)
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
                size += len(block)
        if size != artifact.file_size_bytes or digest.hexdigest() != artifact.checksum.lower():
            raise ValueError("Registered artifact size/checksum mismatch")

        configured = resolve_printer_marks(next((
            record.value for record in getattr(production_profile, "properties", ())
            if record.code == "PRINTER_MARKS"
        ), None))
        if configured is not None:
            if (printer_mark_requirements is not None
                    and tuple(printer_mark_requirements) != configured.requirements):
                raise ValueError("Explicit printer marks requirements conflict with Production Profile")
            printer_mark_requirements = configured.requirements

        inspection = self._inspector.inspect(path)
        if printer_mark_requirements is None:
            # Always bind compliance evaluation to the verified PDF.
            if stroke_evidence is None:
                compliance = self._checker.check(
                    production_profile, inspection,
                    artifact_sha256=digest.hexdigest(),
                )
            else:
                compliance = self._checker.check(
                    production_profile, inspection,
                    stroke_evidence=stroke_evidence,
                    artifact_sha256=digest.hexdigest(),
                )
        else:
            # Explicit requirements activate the bounded, independent PDF probe.
            # Unsupported content is evidence of uncertainty, never of absence.
            marks_evidence = self._printer_marks_inspector(path)
            expected_sha = digest.hexdigest()
            if (
                getattr(inspection, "artifact_sha256", None) != expected_sha
                or getattr(marks_evidence, "artifact_sha256", None) != expected_sha
                or hashlib.sha256(path.read_bytes()).hexdigest() != expected_sha
            ):
                raise ValueError("PDF identity changed or inspection evidence mismatched")
            compliance = self._checker.check(
                production_profile, inspection,
                stroke_evidence=stroke_evidence,
                artifact_sha256=expected_sha,
                printer_mark_requirements=tuple(printer_mark_requirements),
                printer_marks_evidence=marks_evidence,
            )
        timestamp = datetime.now(timezone.utc).isoformat()
        findings = []
        for finding in compliance.findings:
            if finding.status not in ("PASS", "FAIL", "NOT_EVALUATED"):
                raise ValueError(f"Unsupported finding status: {finding.status!r}")
            if finding.severity not in ("INFO", "WARNING", "ERROR"):
                raise ValueError(f"Unsupported finding severity: {finding.severity!r}")
            if not finding.requirement_code or not finding.message:
                raise ValueError("Finding requires code and message")
            findings.append(
                EvaluationFindingInput(
                    requirement_code=finding.requirement_code,
                    evaluation_result=finding.status,
                    severity=finding.severity,
                    is_blocking=bool(finding.blocks_approval),
                    evidence_provenance=finding.source,
                    message=finding.message,
                    created_at=timestamp,
                    evidence_reference=artifact.file_reference,
                )
            )

        statuses = {finding.evaluation_result for finding in findings}

        if "FAIL" in statuses:
            outcome = "FAIL"
        elif not findings or "NOT_EVALUATED" in statuses:
            outcome = "NOT_EVALUATED"
        elif not compliance.passed:
            outcome = "FAIL"
        else:
            outcome = "PASS"

        return self._operations.execute(
            RecordEvaluationWithFindingsRequest(
                production_artifact_id=production_artifact_id,
                evaluation_result=outcome,
                evaluator_name=evaluator_name,
                evaluator_version=evaluator_version,
                evaluated_at=timestamp,
                requirements_reference=requirements_reference,
                evidence_reference=artifact.file_reference,
                findings=tuple(findings),
            )
        )
