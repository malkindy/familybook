"""M02-08: read-only reconciliation of retained Production PDFs and records.

This service never repairs, registers, renames, or deletes an artifact.
"""

from dataclasses import dataclass
import hashlib
from pathlib import Path, PurePosixPath
import stat

from familybook.production.manager import ProductionManager


@dataclass(frozen=True)
class ArtifactReconciliationFinding:
    status: str
    file_reference: str
    production_artifact_id: int | None = None
    detail: str = ""


@dataclass(frozen=True)
class ArtifactReconciliationResult:
    findings: tuple[ArtifactReconciliationFinding, ...]

    def by_status(self, status: str) -> tuple[ArtifactReconciliationFinding, ...]:
        return tuple(finding for finding in self.findings if finding.status == status)


class ProductionArtifactReconciliationService:
    """Inspect one project's retained artifacts without changing storage."""

    ARTIFACT_PREFIX = PurePosixPath("production/artifacts")

    def __init__(self, manager: ProductionManager, project_directory: Path) -> None:
        self._manager = manager
        self._project_directory = Path(project_directory).resolve()

    @staticmethod
    def _fingerprint(path: Path) -> tuple[int, str]:
        digest = hashlib.sha256()
        size = 0
        with path.open("rb") as stream:
            while block := stream.read(1024 * 1024):
                size += len(block)
                digest.update(block)
        return size, digest.hexdigest()

    def inspect(self) -> ArtifactReconciliationResult:
        listing = self._manager.list_artifacts()
        if not listing.success:
            raise RuntimeError(listing.message or "Artifact listing failed")

        artifact_dir = self._project_directory / "production" / "artifacts"
        findings = []
        referenced = set()

        for record in listing.artifacts:
            reference = record.file_reference
            pure = PurePosixPath(reference)
            # Only direct children of the controlled artifact directory qualify.
            if (pure.parent != self.ARTIFACT_PREFIX or
                    pure.name in ("", ".", "..") or
                    "\\" in reference or
                    pure.is_absolute() or
                    reference != pure.as_posix()):
                findings.append(ArtifactReconciliationFinding(
                    "INTEGRITY_MISMATCH", reference,
                    record.production_artifact_id, "Unsafe or unexpected file reference"))
                continue

            referenced.add(pure.name)
            path = artifact_dir / pure.name
            try:
                metadata = path.lstat()
            except FileNotFoundError:
                findings.append(ArtifactReconciliationFinding(
                    "MISSING_FILE", reference, record.production_artifact_id,
                    "Registered file is absent"))
                continue
            except OSError as exc:
                findings.append(ArtifactReconciliationFinding(
                    "INTEGRITY_MISMATCH", reference, record.production_artifact_id,
                    f"Cannot inspect registered file: {exc}"))
                continue

            if not stat.S_ISREG(metadata.st_mode) or path.suffix.lower() != ".pdf":
                findings.append(ArtifactReconciliationFinding(
                    "INTEGRITY_MISMATCH", reference, record.production_artifact_id,
                    "Registered path is not a regular PDF file"))
                continue
            try:
                size, checksum = self._fingerprint(path)
            except OSError as exc:
                findings.append(ArtifactReconciliationFinding(
                    "INTEGRITY_MISMATCH", reference, record.production_artifact_id,
                    f"Cannot read registered file: {exc}"))
                continue
            if (size != record.file_size_bytes or
                    checksum.lower() != record.checksum.lower() or
                    record.filename != pure.name):
                findings.append(ArtifactReconciliationFinding(
                    "INTEGRITY_MISMATCH", reference, record.production_artifact_id,
                    "File size, checksum, or filename differs from registration"))
            else:
                findings.append(ArtifactReconciliationFinding(
                    "REGISTERED", reference, record.production_artifact_id))

        if artifact_dir.exists():
            if artifact_dir.is_symlink() or not artifact_dir.is_dir():
                raise RuntimeError("Artifact directory is not a regular directory")
            for path in sorted(artifact_dir.iterdir()):
                if (path.name in referenced or path.name.startswith(".staging-")
                        or path.suffix.lower() != ".pdf"):
                    continue
                # Symlinks are never followed or treated as recoverable PDFs.
                if path.is_symlink():
                    findings.append(ArtifactReconciliationFinding(
                        "INTEGRITY_MISMATCH",
                        (self.ARTIFACT_PREFIX / path.name).as_posix(),
                        detail="Unregistered symbolic link requires investigation"))
                elif path.is_file():
                    findings.append(ArtifactReconciliationFinding(
                        "UNREGISTERED",
                        (self.ARTIFACT_PREFIX / path.name).as_posix(),
                        detail="Retained PDF has no database record; provenance unknown"))

        return ArtifactReconciliationResult(tuple(findings))
