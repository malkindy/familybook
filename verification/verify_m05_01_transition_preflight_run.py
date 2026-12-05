#!/usr/bin/env python3
"""FB-M05-01 C03-C: permanent expected-state transition verification."""
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.db.contracts import CreatePreflightRunRequest, TransitionPreflightRunRequest
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / 'resources' / 'database' / 'schema.sql'


def main():
    sql = SCHEMA.read_text(encoding='utf-8')
    start = sql.index('CREATE TABLE production_preflight_run (')
    ddl = sql[start:sql.index(';', start) + 1]
    with TemporaryDirectory(prefix='fb-m05-c03c-') as folder:
        db = Path(folder) / 'transition.fbk'
        with sqlite3.connect(db) as conn:
            conn.execute('PRAGMA foreign_keys = ON')
            conn.execute('CREATE TABLE production_artifact (production_artifact_id INTEGER PRIMARY KEY)')
            conn.executescript(ddl)
            conn.execute('INSERT INTO production_artifact VALUES (1)')
        ops = Operations(Persistence())
        ops.connect(db)
        try:
            run = ops.execute(CreatePreflightRunRequest(1, provider='Verifier'))
            assert run.success
            rid = run.production_preflight_run_id

            def transition(expected, target, **kwargs):
                return ops.execute(TransitionPreflightRunRequest(rid, expected, target, **kwargs))

            def state():
                with sqlite3.connect(db) as conn:
                    return conn.execute('SELECT execution_status, preflight_result, preflight_provider, executed_at, report_reference, report_checksum FROM production_preflight_run WHERE production_preflight_run_id=?', (rid,)).fetchone()

            # A RUNNING claim must include or inherit the mandatory execution timestamp.
            assert not transition('PENDING', 'RUNNING').success
            assert state()[0] == 'PENDING'
            print('[PASS] Missing mandatory execution metadata does not claim state')

            assert transition('PENDING', 'RUNNING', executed_at='2026-10-18T14:00:00Z').success
            assert state()[:4] == ('RUNNING', 'NOT_EVALUATED', 'Verifier', '2026-10-18T14:00:00Z')
            assert not transition('PENDING', 'RUNNING', executed_at='2026-10-18T14:01:00Z').success
            assert state()[3] == '2026-10-18T14:00:00Z'
            print('[PASS] Atomic expected-state claim and stale replay rejection')

            for expected, target in [('PENDING', 'COMPLETED'), ('COMPLETED', 'FAILED'), ('RUNNING', 'PENDING')]:
                try:
                    TransitionPreflightRunRequest(rid, expected, target)
                except ValueError:
                    pass
                else:
                    raise AssertionError(f'Illegal transition accepted: {expected}->{target}')
            print('[PASS] Illegal transitions rejected by contract')

            checksum = 'a' * 64
            assert transition('RUNNING', 'COMPLETED', preflight_result='PASS', report_reference='evidence/report.pdf', report_checksum=checksum).success
            assert state() == ('COMPLETED', 'PASS', 'Verifier', '2026-10-18T14:00:00Z', 'evidence/report.pdf', checksum)
            assert not transition('RUNNING', 'FAILED').success
            print('[PASS] Completion persists evidence; terminal state cannot be overwritten')

            failed_run = ops.execute(CreatePreflightRunRequest(1, provider='Verifier')).production_preflight_run_id
            assert ops.execute(TransitionPreflightRunRequest(failed_run, 'PENDING', 'RUNNING', executed_at='2026-10-18T15:00:00Z')).success
            assert ops.execute(TransitionPreflightRunRequest(failed_run, 'RUNNING', 'FAILED')).success
            with sqlite3.connect(db) as conn:
                failed = conn.execute('SELECT execution_status, preflight_result FROM production_preflight_run WHERE production_preflight_run_id=?', (failed_run,)).fetchone()
            assert failed == ('FAILED', 'NOT_EVALUATED')
            print('[PASS] Failed execution retains NOT_EVALUATED compliance result')

            assert not ops.execute(TransitionPreflightRunRequest(99999, 'PENDING', 'RUNNING', provider='Verifier', executed_at='2026-10-18T15:00:00Z')).success
            print('[PASS] Missing run does not transition')
        finally:
            ops.disconnect()
    print('FB-M05-01 C03-C transition preflight run: PASS')


if __name__ == '__main__':
    main()
