"""Controlled retention and registration of generated Production PDFs."""

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
from uuid import uuid4

from familybook.db.contracts import RegisterProductionArtifactRequest
from familybook.db.operations import Operations


class ProductionArtifactRegistrationService:
    """Register independently retained PDFs for one Family Book project."""

    def __init__(self, operations: Operations, project_directory: Path) -> None:
        self._operations = operations
        self._project_directory = Path(project_directory).resolve()

    def register_pdf(
        self,
        *,
        publication_id: int,
        source_pdf: Path,
        artifact_purpose: str,
        renderer_name: str,
        renderer_version: str,
        generation_state_version: int,
        generation_state: str,
    ):
        """Retain a unique PDF copy, then register its provenance in SQLite.

        A retained file is deliberately preserved if database registration
        fails, so recovery can reconcile uncertain transaction outcomes.
        """
        if type(publication_id) is not int or publication_id <= 0:
            raise ValueError("publication_id must be a positive integer")
        if artifact_purpose not in ("PREVIEW", "DEVELOPMENT", "FINAL"):
            raise ValueError("Unsupported artifact_purpose")
        if type(generation_state_version) is not int or generation_state_version < 1:
            raise ValueError("generation_state_version must be positive")
        for label, value in (
            ("renderer_name", renderer_name),
            ("renderer_version", renderer_version),
            ("generation_state", generation_state),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{label} must be nonempty")
        try:
            snapshot = json.loads(generation_state)
        except json.JSONDecodeError as exc:
            raise ValueError("generation_state must be valid JSON") from exc
        if not isinstance(snapshot, dict):
            raise ValueError("generation_state must be a JSON object")

        source = Path(source_pdf).resolve(strict=True)
        if not source.is_file() or source.suffix.lower() != ".pdf":
            raise ValueError("source_pdf must be an existing PDF file")
        with source.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                raise ValueError("source_pdf lacks a PDF header")

        artifacts = self._project_directory / "production" / "artifacts"
        artifacts.mkdir(parents=True, exist_ok=True)
        filename = f"publication-{publication_id}-{uuid4().hex}.pdf"
        destination = artifacts / filename
        checksum = hashlib.sha256()
        file_size = 0
        staging_path = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="wb", prefix=".staging-", suffix=".pdf",
                dir=artifacts, delete=False,
            ) as staged:
                staging_path = Path(staged.name)
                with source.open("rb") as stream:
                    while block := stream.read(1024 * 1024):
                        staged.write(block)
                        checksum.update(block)
                        file_size += len(block)
                staged.flush()
                os.fsync(staged.fileno())
            if file_size <= 5:
                raise ValueError("PDF file is empty or incomplete")
            # Hard-link creation is atomic and fails rather than overwriting.
            os.link(staging_path, destination)
        finally:
            if staging_path is not None:
                staging_path.unlink(missing_ok=True)

        # Keep the retained file on any registration failure. This avoids
        # destroying evidence when a commit's outcome cannot be determined.
        request = RegisterProductionArtifactRequest(
            publication_id=publication_id,
            artifact_type="PDF",
            artifact_purpose=artifact_purpose,
            file_reference=destination.relative_to(self._project_directory).as_posix(),
            filename=filename,
            checksum=checksum.hexdigest(),
            file_size_bytes=file_size,
            generated_at=datetime.now(timezone.utc).isoformat(),
            renderer_name=renderer_name,
            renderer_version=renderer_version,
            generation_state_version=generation_state_version,
            generation_state=generation_state,
        )
        return self._operations.execute(request)
