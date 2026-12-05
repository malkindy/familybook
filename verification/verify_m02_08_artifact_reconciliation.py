"""M02-08: verify read-only Production Artifact reconciliation."""

from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
from types import SimpleNamespace

from familybook.production.artifact_reconciliation_service import (
    ProductionArtifactReconciliationService,
)


class StubManager:
    def __init__(self, records):
        self.records = records

    def list_artifacts(self):
        return SimpleNamespace(success=True, artifacts=tuple(self.records))


def record(number, filename, content):
    return SimpleNamespace(
        production_artifact_id=number,
        file_reference=f"production/artifacts/{filename}",
        filename=filename,
        file_size_bytes=len(content),
        checksum=hashlib.sha256(content).hexdigest(),
    )


def main():
    with TemporaryDirectory(prefix="familybook-m02-reconcile-") as directory:
        project = Path(directory)
        artifacts = project / "production" / "artifacts"
        artifacts.mkdir(parents=True)
        good = b"%PDF-1.4\ngood\n%%EOF"
        bad = b"%PDF-1.4\nchanged\n%%EOF"
        (artifacts / "good.pdf").write_bytes(good)
        (artifacts / "changed.pdf").write_bytes(bad)
        (artifacts / "orphan.pdf").write_bytes(good)
        (artifacts / ".staging-test.pdf").write_bytes(good)
        (artifacts / "notes.txt").write_text("not an artifact")
        (artifacts / "linked.pdf").symlink_to(project / "outside.pdf")

        records = [
            record(1, "good.pdf", good),
            record(2, "changed.pdf", good),
            record(3, "missing.pdf", good),
            record(4, "../../outside.pdf", good),
        ]
        service = ProductionArtifactReconciliationService(StubManager(records), project)
        before = sorted((p.name, p.lstat().st_size) for p in artifacts.iterdir())
        result = service.inspect()
        after = sorted((p.name, p.lstat().st_size) for p in artifacts.iterdir())
        assert before == after
        assert [f.production_artifact_id for f in result.by_status("REGISTERED")] == [1]
        assert [f.production_artifact_id for f in result.by_status("MISSING_FILE")] == [3]
        assert {f.production_artifact_id for f in result.by_status("INTEGRITY_MISMATCH")} == {2, 4, None}
        assert {f.file_reference for f in result.by_status("UNREGISTERED")} == {
            "production/artifacts/orphan.pdf",
        }
        print("[PASS] Registered, missing, mismatched, and unregistered classification")
        print("[PASS] Unsafe reference and symbolic link not followed")
        print("[PASS] Inspection leaves files unchanged")

        empty = project / "empty"
        empty.mkdir()
        assert ProductionArtifactReconciliationService(StubManager([]), empty).inspect().findings == ()
        print("[PASS] Empty project inspection")

        class FailedManager:
            def list_artifacts(self):
                return SimpleNamespace(success=False, message="database unavailable")

        try:
            ProductionArtifactReconciliationService(FailedManager(), project).inspect()
        except RuntimeError as exc:
            assert "database unavailable" in str(exc)
        else:
            raise AssertionError("Database failure must not be reported as an empty listing")
        print("[PASS] Database errors fail closed")

    print("M02-08 artifact reconciliation verification: PASS")


if __name__ == "__main__":
    main()
