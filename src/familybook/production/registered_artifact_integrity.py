"""FB-M05-07: Verify the integrity of a registered Production PDF.

Read-only verification against registered artifact metadata.
This does not prove which PDF an external preflight provider examined.
"""

import hashlib
import os
import stat
from pathlib import Path, PurePosixPath

from familybook.db.contracts import GetProductionArtifactRequest


class RegisteredArtifactIntegrityError(ValueError):
    """The registered artifact cannot be verified."""


def verify_registered_artifact(
    *,
    operations,
    project_directory: Path,
    production_artifact_id: int,
) -> str:
    """Verify the managed PDF and return its registered SHA-256."""

    result = operations.execute(
        GetProductionArtifactRequest(production_artifact_id)
    )

    if not result.success or result.artifact is None:
        raise RegisteredArtifactIntegrityError(
            "Registered production artifact was not found"
        )

    artifact = result.artifact

    if artifact.artifact_type != "PDF":
        raise RegisteredArtifactIntegrityError(
            "Registered artifact is not a PDF"
        )

    reference = artifact.file_reference
    if not isinstance(reference, str):
        raise RegisteredArtifactIntegrityError(
            "Invalid artifact reference"
        )

    pure = PurePosixPath(reference)

    if (
        pure.parent != PurePosixPath("production/artifacts")
        or pure.name in ("", ".", "..")
        or "\\" in reference
        or pure.is_absolute()
        or pure.as_posix() != reference
        or not pure.name.lower().endswith(".pdf")
        or artifact.filename != pure.name
    ):
        raise RegisteredArtifactIntegrityError(
            "Unsafe registered artifact reference"
        )

    root = Path(project_directory).resolve(strict=True)

    digest = hashlib.sha256()
    size = 0

    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    file_flags = os.O_RDONLY | os.O_NOFOLLOW

    try:
        root_fd = os.open(root, directory_flags)

        try:
            production_fd = os.open(
                "production",
                directory_flags,
                dir_fd=root_fd,
            )

            try:
                artifacts_fd = os.open(
                    "artifacts",
                    directory_flags,
                    dir_fd=production_fd,
                )

                try:
                    pdf_fd = os.open(
                        pure.name,
                        file_flags,
                        dir_fd=artifacts_fd,
                    )

                    with os.fdopen(pdf_fd, "rb") as stream:
                        metadata = os.fstat(stream.fileno())

                        if not stat.S_ISREG(metadata.st_mode):
                            raise RegisteredArtifactIntegrityError(
                                "Registered artifact is not a regular file"
                            )

                        if stream.read(5) != b"%PDF-":
                            raise RegisteredArtifactIntegrityError(
                                "Registered artifact has an invalid PDF header"
                            )

                        stream.seek(0)

                        for block in iter(
                            lambda: stream.read(1024 * 1024),
                            b"",
                        ):
                            digest.update(block)
                            size += len(block)

                finally:
                    os.close(artifacts_fd)

            finally:
                os.close(production_fd)

        finally:
            os.close(root_fd)

    except OSError as exc:
        raise RegisteredArtifactIntegrityError(
            "Unable to safely open or read registered artifact"
        ) from exc

    if (
        size <= 5
        or size != artifact.file_size_bytes
        or digest.hexdigest().lower() != artifact.checksum.lower()
    ):
        raise RegisteredArtifactIntegrityError(
            "Registered artifact integrity mismatch"
        )

    return digest.hexdigest()
