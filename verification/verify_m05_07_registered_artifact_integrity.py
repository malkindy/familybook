#!/usr/bin/env python3
"""FB-M05-07: Registered Production PDF integrity regression verification."""

import hashlib
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from familybook.production.registered_artifact_integrity import (
    RegisteredArtifactIntegrityError,
    verify_registered_artifact,
)


PDF_BYTES = b"%PDF-1.6\n% Family Book integrity test\n"


class FakeOperations:
    """Isolate file integrity checks from database persistence."""

    def __init__(self, artifact):
        self.artifact = artifact

    def execute(self, request):
        return SimpleNamespace(
            success=self.artifact is not None,
            artifact=self.artifact,
        )


def expect_rejected(label, operations, project, artifact_id=1):
    try:
        verify_registered_artifact(
            operations=operations,
            project_directory=project,
            production_artifact_id=artifact_id,
        )
    except RegisteredArtifactIntegrityError:
        print(f"[PASS] {label}")
    else:
        raise AssertionError(f"{label}: invalid artifact accepted")


def main():
    with TemporaryDirectory() as folder:
        project = Path(folder)
        artifacts = project / "production" / "artifacts"
        artifacts.mkdir(parents=True)

        pdf = artifacts / "test.pdf"
        pdf.write_bytes(PDF_BYTES)

        artifact = SimpleNamespace(
            artifact_type="PDF",
            file_reference="production/artifacts/test.pdf",
            filename="test.pdf",
            checksum=hashlib.sha256(PDF_BYTES).hexdigest(),
            file_size_bytes=len(PDF_BYTES),
        )
        operations = FakeOperations(artifact)

        def verify():
            return verify_registered_artifact(
                operations=operations,
                project_directory=project,
                production_artifact_id=1,
            )

        assert verify() == artifact.checksum
        print("[PASS] Valid registered PDF")

        artifact.checksum = "0" * 64
        expect_rejected("Checksum mismatch", operations, project)
        artifact.checksum = hashlib.sha256(PDF_BYTES).hexdigest()

        artifact.file_size_bytes += 1
        expect_rejected("File size mismatch", operations, project)
        artifact.file_size_bytes = len(PDF_BYTES)

        pdf.write_bytes(b"%PDF-1.6\nModified PDF content\n")
        expect_rejected("Modified PDF bytes", operations, project)
        pdf.write_bytes(PDF_BYTES)

        pdf.write_bytes(b"NOT-A-PDF\n")
        expect_rejected("Invalid PDF header", operations, project)
        pdf.write_bytes(PDF_BYTES)

        pdf.unlink()
        expect_rejected("Missing PDF", operations, project)
        pdf.write_bytes(PDF_BYTES)

        artifact.file_reference = "../test.pdf"
        expect_rejected("Unsafe relative reference", operations, project)
        artifact.file_reference = "production/artifacts/test.pdf"

        artifact.file_reference = "/tmp/test.pdf"
        expect_rejected("Absolute reference", operations, project)
        artifact.file_reference = "production/artifacts/test.pdf"

        pdf.unlink()
        outside = project / "outside.pdf"
        outside.write_bytes(PDF_BYTES)
        pdf.symlink_to(outside)
        expect_rejected("Symbolic link PDF", operations, project)
        pdf.unlink()
        pdf.write_bytes(PDF_BYTES)

        # Reject a symbolic link replacing the artifacts directory.
        real_artifacts = project / "real-artifacts"
        artifacts.rename(real_artifacts)
        artifacts.symlink_to(real_artifacts, target_is_directory=True)

        expect_rejected(
            "Symbolic link artifacts directory",
            operations,
            project,
        )

        artifacts.unlink()
        real_artifacts.rename(artifacts)

        # Reject a symbolic link replacing the production directory.
        production = project / "production"
        real_production = project / "real-production"
        production.rename(real_production)
        production.symlink_to(real_production, target_is_directory=True)

        expect_rejected(
            "Symbolic link production directory",
            operations,
            project,
        )

        production.unlink()
        real_production.rename(production)

        operations.artifact = None
        expect_rejected("Unknown artifact", operations, project)

    print("[PASS] FB-M05-07 registered artifact integrity verification")


if __name__ == "__main__":
    main()
