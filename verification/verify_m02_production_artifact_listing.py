"""M02-06: verify read-only Production Artifact listing using a temporary project."""

from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import sqlite3

from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.production.artifact_registration_service import (
    ProductionArtifactRegistrationService,
)
from familybook.production.manager import ProductionManager


def main() -> None:
    with TemporaryDirectory(prefix="familybook-m02-list-") as directory:
        project = Path(directory)
        database = project / "listing.fbk"
        with sqlite3.connect(database) as connection:
            connection.executescript("""
                PRAGMA foreign_keys = ON;
                CREATE TABLE publication (publication_id INTEGER PRIMARY KEY);
                INSERT INTO publication (publication_id) VALUES (1), (2);
                CREATE TABLE production_artifact (
                    production_artifact_id INTEGER PRIMARY KEY,
                    publication_id INTEGER NOT NULL,
                    artifact_type TEXT NOT NULL CHECK (artifact_type = 'PDF'),
                    artifact_purpose TEXT NOT NULL CHECK (artifact_purpose IN ('PREVIEW', 'DEVELOPMENT', 'FINAL')),
                    file_reference TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    checksum TEXT NOT NULL CHECK (length(checksum) = 64 AND checksum NOT GLOB '*[^0-9a-fA-F]*'),
                    file_size_bytes INTEGER NOT NULL CHECK (file_size_bytes > 0),
                    generated_at TEXT NOT NULL,
                    renderer_name TEXT NOT NULL,
                    renderer_version TEXT NOT NULL,
                    generation_state_version INTEGER NOT NULL CHECK (generation_state_version >= 1),
                    generation_state TEXT NOT NULL,
                    FOREIGN KEY (publication_id) REFERENCES publication(publication_id) ON DELETE RESTRICT
                );
            """)

        source = project / "fixture.pdf"
        pdf_bytes = b"%PDF-1.4\n% Family Book listing verification\n%%EOF\n"
        source.write_bytes(pdf_bytes)
        operations = Operations(Persistence())
        operations.connect(database)
        operations._persistence._connection.execute("PRAGMA foreign_keys = ON")
        registration = ProductionArtifactRegistrationService(operations, project)
        manager = ProductionManager(operations)
        try:
            empty = manager.list_artifacts()
            assert empty.success and empty.artifacts == ()
            print("[PASS] Empty artifact listing")

            def register(publication_id: int, purpose: str):
                result = registration.register_pdf(
                    publication_id=publication_id,
                    source_pdf=source,
                    artifact_purpose=purpose,
                    renderer_name="Listing Verification Renderer",
                    renderer_version="1.0",
                    generation_state_version=1,
                    generation_state=json.dumps({"publication_id": publication_id}),
                )
                assert result.success
                return result.production_artifact_id

            first_id = register(1, "PREVIEW")
            second_id = register(2, "FINAL")
            third_id = register(1, "DEVELOPMENT")

            all_result = manager.list_artifacts()
            assert all_result.success and len(all_result.artifacts) == 3
            assert [item.production_artifact_id for item in all_result.artifacts] == [
                third_id, second_id, first_id
            ]
            print("[PASS] All artifacts listed newest ID first")

            publication_one = manager.list_artifacts(publication_id=1)
            publication_two = manager.list_artifacts(publication_id=2)
            assert publication_one.success and publication_two.success
            assert [item.production_artifact_id for item in publication_one.artifacts] == [
                third_id, first_id
            ]
            assert [item.production_artifact_id for item in publication_two.artifacts] == [
                second_id
            ]
            print("[PASS] Publication filtering")

            record = publication_one.artifacts[0]
            assert record.publication_id == 1
            assert record.artifact_type == "PDF"
            assert record.artifact_purpose == "DEVELOPMENT"
            assert record.filename.endswith(".pdf")
            assert record.file_reference.startswith("production/artifacts/")
            assert record.checksum == hashlib.sha256(pdf_bytes).hexdigest()
            assert record.file_size_bytes == len(pdf_bytes)
            assert record.renderer_name == "Listing Verification Renderer"
            assert record.renderer_version == "1.0"
            assert record.generation_state_version == 1
            assert record.generated_at
            print("[PASS] Artifact listing metadata")

            with sqlite3.connect(database) as connection:
                before = connection.execute(
                    "SELECT COUNT(*), SUM(file_size_bytes) FROM production_artifact"
                ).fetchone()
            manager.list_artifacts()
            manager.list_artifacts(publication_id=1)
            with sqlite3.connect(database) as connection:
                after = connection.execute(
                    "SELECT COUNT(*), SUM(file_size_bytes) FROM production_artifact"
                ).fetchone()
            assert before == after
            print("[PASS] Listing does not modify artifact records")
        finally:
            operations.disconnect()
    print("M02-06 artifact listing verification: PASS")


if __name__ == "__main__":
    main()
