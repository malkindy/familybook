#!/usr/bin/env python3
"""FB-M05-01 C03-D: permanent read-only preflight history verification."""
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.db.contracts import (
    CreatePreflightRunRequest,
    ListArtifactPreflightRunsRequest,
    TransitionPreflightRunRequest,
)
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / 'resources' / 'database' / 'schema.sql'


def main():
    sql = SCHEMA.read_text(encoding='utf-8')
    start = sql.index('CREATE TABLE production_preflight_run (')
    ddl = sql[start:sql.index(';', start) + 1]

    with TemporaryDirectory(prefix='fb-m05-c03d-') as folder:
        db = Path(folder) / 'history.fbk'
        with sqlite3.connect(db) as conn:
            conn.execute('PRAGMA foreign_keys = ON')
            conn.execute('CREATE TABLE production_artifact (production_artifact_id INTEGER PRIMARY KEY)')
            conn.executescript(ddl)
            conn.executemany('INSERT INTO production_artifact VALUES (?)', [(1,), (2,)])

        operations = Operations(Persistence())
        operations.connect(db)
        try:
            def list_runs(artifact_id):
                return operations.execute(ListArtifactPreflightRunsRequest(artifact_id))

            empty = list_runs(1)
            assert empty.success and empty.production_artifact_id == 1
            assert empty.runs == ()
            print('[PASS] Existing artifact with no runs returns empty history')

            unknown = list_runs(999)
            assert not unknown.success and unknown.runs == ()
            print('[PASS] Unknown artifact distinguished from empty history')

            for invalid in (0, -1, True, '1', None):
                try:
                    ListArtifactPreflightRunsRequest(invalid)
                except ValueError:
                    pass
                else:
                    raise AssertionError(f'Invalid artifact identifier accepted: {invalid!r}')
            print('[PASS] Invalid artifact identifiers rejected')

            first = operations.execute(CreatePreflightRunRequest(
                1, provider='Provider A', provider_version='1.2',
                preflight_profile_reference='profile-A',
            ))
            second = operations.execute(CreatePreflightRunRequest(1, provider='Provider B'))
            other = operations.execute(CreatePreflightRunRequest(2, provider='Provider C'))
            assert first.success and second.success and other.success
            assert operations.execute(TransitionPreflightRunRequest(
                first.production_preflight_run_id, 'PENDING', 'RUNNING',
                executed_at='2026-10-18T12:00:00Z',
            )).success
            assert operations.execute(TransitionPreflightRunRequest(
                first.production_preflight_run_id, 'RUNNING', 'COMPLETED',
                preflight_result='PASS', report_reference='reports/first.pdf',
                report_checksum='a' * 64,
            )).success

            history = list_runs(1)
            assert history.success and len(history.runs) == 2
            assert [r.production_preflight_run_id for r in history.runs] == [
                first.production_preflight_run_id, second.production_preflight_run_id,
            ]
            assert all(r.production_artifact_id == 1 for r in history.runs)
            assert history.runs[0].execution_status == 'COMPLETED'
            assert history.runs[0].preflight_result == 'PASS'
            assert history.runs[0].preflight_provider == 'Provider A'
            assert history.runs[0].preflight_version == '1.2'
            assert history.runs[0].preflight_profile_reference == 'profile-A'
            assert history.runs[0].executed_at == '2026-10-18T12:00:00Z'
            assert history.runs[0].report_reference == 'reports/first.pdf'
            assert history.runs[0].report_checksum == 'a' * 64
            assert history.runs[1].execution_status == 'PENDING'
            assert history.runs[1].preflight_result == 'NOT_EVALUATED'
            assert history.runs[1].executed_at is None
            assert len(list_runs(2).runs) == 1
            print('[PASS] Ordered, artifact-scoped history preserves persisted metadata')

            with sqlite3.connect(db) as conn:
                before = conn.execute('SELECT * FROM production_preflight_run ORDER BY production_preflight_run_id').fetchall()
            repeat = list_runs(1)
            assert [r.production_preflight_run_id for r in repeat.runs] == [
                r.production_preflight_run_id for r in history.runs
            ]
            with sqlite3.connect(db) as conn:
                after = conn.execute('SELECT * FROM production_preflight_run ORDER BY production_preflight_run_id').fetchall()
            assert before == after
            print('[PASS] Repeated history retrieval is deterministic and read-only')
        finally:
            operations.disconnect()

    print('FB-M05-01 C03-D list artifact preflight runs: PASS')


if __name__ == '__main__':
    main()
