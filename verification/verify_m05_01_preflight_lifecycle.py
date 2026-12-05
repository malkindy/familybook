#!/usr/bin/env python3
"""FB-M05-01: end-to-end preflight persistence lifecycle verification."""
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

    with TemporaryDirectory(prefix='fb-m05-lifecycle-') as folder:
        db = Path(folder) / 'lifecycle.fbk'
        with sqlite3.connect(db) as conn:
            conn.execute('PRAGMA foreign_keys = ON')
            conn.execute('CREATE TABLE production_artifact (production_artifact_id INTEGER PRIMARY KEY)')
            conn.executescript(ddl)
            conn.executemany('INSERT INTO production_artifact VALUES (?)', [(1,), (2,)])

        ops = Operations(Persistence())
        ops.connect(db)
        try:
            def history(artifact_id):
                return ops.execute(ListArtifactPreflightRunsRequest(artifact_id))

            assert history(1).success and history(1).runs == ()
            print('[PASS] Existing artifact begins with empty preflight history')

            first = ops.execute(CreatePreflightRunRequest(
                1, provider='Lifecycle Provider', provider_version='2.0',
                preflight_profile_reference='profiles/lifecycle',
            ))
            assert first.success and first.production_preflight_run_id > 0
            first_id = first.production_preflight_run_id
            initial = history(1)
            assert initial.success and len(initial.runs) == 1
            assert initial.runs[0].execution_status == 'PENDING'
            assert initial.runs[0].preflight_result == 'NOT_EVALUATED'
            print('[PASS] Create operation is visible as PENDING through history')

            assert ops.execute(TransitionPreflightRunRequest(
                first_id, 'PENDING', 'RUNNING', executed_at='2026-10-18T10:00:00Z',
            )).success
            assert not ops.execute(TransitionPreflightRunRequest(
                first_id, 'PENDING', 'RUNNING', executed_at='2026-10-18T10:01:00Z',
            )).success
            running = history(1).runs[0]
            assert running.execution_status == 'RUNNING'
            assert running.executed_at == '2026-10-18T10:00:00Z'
            print('[PASS] Atomic RUNNING claim is reflected in history; stale replay rejected')

            checksum = 'b' * 64
            assert ops.execute(TransitionPreflightRunRequest(
                first_id, 'RUNNING', 'COMPLETED', preflight_result='PASS',
                report_reference='reports/lifecycle-pass.pdf', report_checksum=checksum,
            )).success
            completed = history(1).runs[0]
            assert completed.execution_status == 'COMPLETED'
            assert completed.preflight_result == 'PASS'
            assert completed.report_reference == 'reports/lifecycle-pass.pdf'
            assert completed.report_checksum == checksum
            assert completed.preflight_provider == 'Lifecycle Provider'
            assert completed.preflight_version == '2.0'
            assert completed.preflight_profile_reference == 'profiles/lifecycle'
            assert not ops.execute(TransitionPreflightRunRequest(
                first_id, 'RUNNING', 'FAILED',
            )).success
            print('[PASS] Completion evidence and provider metadata survive retrieval; terminal run protected')

            second = ops.execute(CreatePreflightRunRequest(1, provider='Lifecycle Provider'))
            assert second.success and second.production_preflight_run_id != first_id
            second_id = second.production_preflight_run_id
            assert ops.execute(TransitionPreflightRunRequest(
                second_id, 'PENDING', 'RUNNING', executed_at='2026-10-18T11:00:00Z',
            )).success
            assert ops.execute(TransitionPreflightRunRequest(
                second_id, 'RUNNING', 'FAILED',
                report_reference='reports/lifecycle-failure.json', report_checksum='c' * 64,
            )).success
            runs = history(1).runs
            assert [r.production_preflight_run_id for r in runs] == [first_id, second_id]
            assert [r.execution_status for r in runs] == ['COMPLETED', 'FAILED']
            assert runs[1].preflight_result == 'NOT_EVALUATED'
            assert runs[1].report_reference == 'reports/lifecycle-failure.json'
            assert runs[1].report_checksum == 'c' * 64
            assert runs[0].report_checksum == checksum
            print('[PASS] Failed second execution preserves NOT_EVALUATED and immutable first-run history')

            other = ops.execute(CreatePreflightRunRequest(2, provider='Other Provider'))
            assert other.success
            assert len(history(2).runs) == 1
            assert len(history(1).runs) == 2
            assert [r.production_preflight_run_id for r in history(1).runs] == [first_id, second_id]
            with sqlite3.connect(db) as conn:
                before = conn.execute('SELECT * FROM production_preflight_run ORDER BY production_preflight_run_id').fetchall()
            history(1)
            history(2)
            with sqlite3.connect(db) as conn:
                after = conn.execute('SELECT * FROM production_preflight_run ORDER BY production_preflight_run_id').fetchall()
            assert before == after
            print('[PASS] Multiple artifacts remain isolated and history reads do not modify records')
        finally:
            ops.disconnect()

    print('FB-M05-01 integrated preflight lifecycle: PASS')


if __name__ == '__main__':
    main()
