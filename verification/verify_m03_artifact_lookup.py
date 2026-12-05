"""M03-06A: verify read-only lookup of one registered Production Artifact."""

from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3

from familybook.db.contracts import GetProductionArtifactRequest, ProductionArtifactSummaryRecord
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence


def main() -> None:
    with TemporaryDirectory(prefix="familybook-m03-artifact-lookup-") as folder:
        database = Path(folder) / "lookup.fbk"
        with sqlite3.connect(database) as connection:
            connection.executescript("""
                CREATE TABLE production_artifact (
                    production_artifact_id INTEGER PRIMARY KEY,
                    publication_id INTEGER NOT NULL,
                    artifact_type TEXT NOT NULL,
                    artifact_purpose TEXT NOT NULL,
                    file_reference TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    checksum TEXT NOT NULL,
                    file_size_bytes INTEGER NOT NULL,
                    generated_at TEXT NOT NULL,
                    renderer_name TEXT NOT NULL,
                    renderer_version TEXT NOT NULL,
                    generation_state_version INTEGER NOT NULL,
                    generation_state TEXT NOT NULL
                );
                INSERT INTO production_artifact VALUES (
                    11, 7, 'PDF', 'FINAL', 'production/artifacts/11.pdf',
                    '11.pdf', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
                    1234, '2026-10-14T10:00:00+00:00', 'Prince', '16', 3, '{}'
                );
                INSERT INTO production_artifact VALUES (
                    12, 8, 'PDF', 'PREVIEW', 'production/artifacts/12.pdf',
                    '12.pdf', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
                    5678, '2026-10-14T11:00:00+00:00', 'Prince', '16', 4, '{}'
                );
            """)

        operations = Operations(Persistence())
        operations.connect(database)
        try:
            request = GetProductionArtifactRequest(11)
            assert request.production_artifact_id == 11
            print('[PASS] Lookup request exposes artifact ID')

            result = operations.execute(request)
            assert result.success and isinstance(result.artifact, ProductionArtifactSummaryRecord)
            assert result.artifact.production_artifact_id == 11
            print('[PASS] Existing artifact retrieved through Operations')

            record = result.artifact
            expected = {
                'publication_id': 7,
                'artifact_type': 'PDF',
                'artifact_purpose': 'FINAL',
                'file_reference': 'production/artifacts/11.pdf',
                'filename': '11.pdf',
                'checksum': 'a' * 64,
                'file_size_bytes': 1234,
                'generated_at': '2026-10-14T10:00:00+00:00',
                'renderer_name': 'Prince',
                'renderer_version': '16',
                'generation_state_version': 3,
            }
            assert all(getattr(record, key) == value for key, value in expected.items())
            print('[PASS] Registered metadata preserved exactly')

            second = operations.execute(GetProductionArtifactRequest(12))
            assert second.success and second.artifact.production_artifact_id == 12
            assert second.artifact.publication_id == 8
            print('[PASS] Lookup isolates the requested artifact')

            missing = operations.execute(GetProductionArtifactRequest(999))
            assert not missing.success and missing.artifact is None
            print('[PASS] Missing artifact returns failure without metadata')

            for invalid in (0, -1, True, '11', None):
                try:
                    GetProductionArtifactRequest(invalid)
                except ValueError:
                    pass
                else:
                    raise AssertionError(f'Invalid artifact ID accepted: {invalid!r}')
            print('[PASS] Invalid artifact identifiers rejected')

            with sqlite3.connect(database) as connection:
                before = connection.execute(
                    'SELECT * FROM production_artifact ORDER BY production_artifact_id'
                ).fetchall()
            operations.execute(GetProductionArtifactRequest(11))
            operations.execute(GetProductionArtifactRequest(999))
            with sqlite3.connect(database) as connection:
                after = connection.execute(
                    'SELECT * FROM production_artifact ORDER BY production_artifact_id'
                ).fetchall()
            assert before == after
            print('[PASS] Lookups do not modify registered artifacts')
        finally:
            operations.disconnect()
    print('M03-06A artifact lookup verification: PASS')


if __name__ == '__main__':
    main()
