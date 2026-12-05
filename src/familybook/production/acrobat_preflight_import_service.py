"""Coordinate manual Acrobat evidence import; not authoritative PDF identity proof.

The caller must confirm the selected artifact corresponds to the Acrobat report.
That confirmation is procedural, not a cryptographic match to the source PDF.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from familybook.db.contracts import (
    CreatePreflightRunRequest,
    TransitionPreflightRunRequest,
    RecordPreflightFindingsRequest,
    GetProductionArtifactRequest,
    GetPublicationConfigurationRequest,
    GetProductionProfileByIdRequest,
)
from familybook.production.acrobat_preflight_report_parser import (
    parse_acrobat_preflight_report,
)
from familybook.production.acrobat_preflight_evidence_storage import (
    AcrobatPreflightEvidenceStorage,
)
from familybook.production.registered_artifact_integrity import (
    verify_registered_artifact,
)


class AcrobatPreflightImportError(RuntimeError):
    """Persistence failed; retained evidence may require manual reconciliation."""


@dataclass(frozen=True)
class AcrobatPreflightImportResult:
    preflight_run_id: int
    report_reference: str
    report_checksum: str
    outcome: str
    finding_count: int
    identity_basis: str = "OPERATOR_CONFIRMATION_ONLY"


class AcrobatPreflightImportService:
    def __init__(self, project_directory: Path, operations) -> None:
        self._project_directory = Path(project_directory)
        self._storage = AcrobatPreflightEvidenceStorage(project_directory)
        self._operations = operations

    def import_report(
        self,
        production_artifact_id: int,
        report_path: Path,
        *,
        operator_confirmed: bool,
        known_wrong_document: bool = False,
        filename_difference_confirmed: bool = False,
        filename_difference_explanation: str | None = None,
    ) -> AcrobatPreflightImportResult:
        """Retain report, register run, record findings, then finalize.

        On persistence failure, original evidence remains in managed storage.
        A partially created run remains visible for investigation/recovery.
        No internal compliance or production approval is changed.
        """
        if type(production_artifact_id) is not int or production_artifact_id <= 0:
            raise ValueError("production_artifact_id must be positive")
        if operator_confirmed is not True:
            raise ValueError("Explicit operator confirmation of artifact association required")

        if type(known_wrong_document) is not bool:
            raise ValueError("known_wrong_document must be a boolean")
        if known_wrong_document:
            raise ValueError("Known wrong-document association must be rejected")

        verify_registered_artifact(
            operations=self._operations,
            project_directory=self._project_directory,
            production_artifact_id=production_artifact_id,
        )

        # Parse before retaining evidence: a rejected discrepancy must not
        # create a report copy or preflight run.
        report_preview = parse_acrobat_preflight_report(report_path)
        artifact_result = self._operations.execute(
            GetProductionArtifactRequest(production_artifact_id)
        )
        if not artifact_result.success or artifact_result.artifact is None:
            raise ValueError("Registered artifact metadata unavailable")
        registered_name = artifact_result.artifact.filename
        reported_name = report_preview.document_name
        mismatch = reported_name != registered_name  # Exact, case-sensitive.
        if mismatch:
            if filename_difference_confirmed is not True:
                raise ValueError(
                    f"Filename difference requires separate confirmation: "
                    f"registered={registered_name!r}; Acrobat={reported_name!r}"
                )
            if (
                not isinstance(filename_difference_explanation, str)
                or not filename_difference_explanation.strip()
            ):
                raise ValueError("Filename difference requires a written explanation")
        # Snapshot the publication's configured profile at import time.
        # Never reinterpret historical evidence using a later configuration.
        publication_result = self._operations.execute(
            GetPublicationConfigurationRequest(artifact_result.artifact.publication_id)
        )
        if not publication_result.success or publication_result.production_profile_id is None:
            raise ValueError("Publication production profile unavailable")
        profile_result = self._operations.execute(
            GetProductionProfileByIdRequest(publication_result.production_profile_id)
        )
        if not profile_result.success:
            raise ValueError("Installed production profile unavailable")
        configured_profile = next(
            (value.value_text.strip() for value in profile_result.values
             if value.code == "PREFLIGHT_PROFILE_REFERENCE"
             and isinstance(value.value_text, str) and value.value_text.strip()),
            None,
        )
        reported_profile = report_preview.profile
        if not configured_profile:
            profile_comparison = "NOT_CONFIGURED"
        elif not reported_profile:
            profile_comparison = "NOT_REPORTED"
        elif configured_profile == reported_profile:
            profile_comparison = "MATCH"
        else:
            profile_comparison = "MISMATCH"
        attestation = {
            "identity_basis": "OPERATOR_CONFIRMATION_ONLY",
            "configured_preflight_profile": configured_profile,
            "acrobat_reported_profile": reported_profile,
            "profile_comparison": profile_comparison,
            "registered_filename": registered_name,
            "acrobat_reported_document_name": reported_name,
            "filename_difference": mismatch,
            "operator_confirmed": True,
            "filename_difference_confirmed": mismatch,
            "filename_difference_explanation": (
                filename_difference_explanation.strip() if mismatch else None
            ),
        }
        evidence = self._storage.retain(report_path, attestation=attestation)
        report = evidence.report
        run_id = None

        def execute(request, action):
            try:
                result = self._operations.execute(request)
            except Exception as exc:
                raise AcrobatPreflightImportError(
                    f"{action} raised an error; retained report: "
                    f"{evidence.file_reference}; run: {run_id}"
                ) from exc
            if not result.success:
                raise AcrobatPreflightImportError(
                    f"{action} failed; retained report: {evidence.file_reference}; "
                    f"run: {run_id}; reason: {result.message}"
                )
            return result

        created = execute(CreatePreflightRunRequest(
            production_artifact_id,
            provider="Adobe Acrobat Pro",
            provider_version=report.acrobat_version,
            preflight_profile_reference=report.profile,
        ), "Create preflight run")
        run_id = created.production_preflight_run_id
        now = datetime.now(timezone.utc).isoformat()
        execute(TransitionPreflightRunRequest(
            run_id, "PENDING", "RUNNING", executed_at=now,
        ), "Start preflight run")
        findings = tuple(
            (item.severity, item.message, ",".join(map(str, item.pages)) or None)
            for item in report.findings
        )
        execute(RecordPreflightFindingsRequest(run_id, findings), "Record findings")
        execute(TransitionPreflightRunRequest(
            run_id, "RUNNING", "COMPLETED", preflight_result=report.outcome,
            report_reference=evidence.file_reference,
            report_checksum=evidence.checksum,
        ), "Finalize preflight run")
        return AcrobatPreflightImportResult(
            preflight_run_id=run_id,
            report_reference=evidence.file_reference,
            report_checksum=evidence.checksum,
            outcome=report.outcome,
            finding_count=len(findings),
        )
