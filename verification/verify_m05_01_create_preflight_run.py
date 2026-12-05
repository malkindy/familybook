#!/usr/bin/env python3
"""FB-M05-01 C03-B: verify preflight run registration via Operations."""

import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.db.contracts import CreatePreflightRunRequest
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence


ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / 'resources' / 'database' / 'schema.sql'


def main():
    # Use the repository's actual preflight table definition, not a test copy.
    sql = SCHEMA.read_text(encoding='utf-8')
    start = sql.index('CREATE TABLE production_preflight_run (')
    end = sql.index(';', start) + 1
    preflight_ddl = sql[start:end]

    with TemporaryDirectory(prefix='fb-m05-01-') as folder:
        db = Path(folder) / 'preflight-test.fbk'
        with sqlite3.connect(db) as conn:
            conn.execute('PRAGMA foreign_keys = ON')
            # Only the parent identity is needed for this isolated contract test.
            conn.execute('CREATE TABLE production_artifact (production_artifact_id INTEGER PRIMARY KEY)')
            conn.executescript(preflight_ddl)
            conn.execute('INSERT INTO production_artifact VALUES (1)')

        operations = Operations(Persistence())
        operations.connect(db)
        try:
            request = CreatePreflightRunRequest(
                production_artifact_id=1,
                provider='TestProvider',
                provider_version='1.0',
                preflight_profile_reference='test-profile',
            )
            result = operations.execute(request)
            assert result.success, result.message
            assert isinstance(result.production_preflight_run_id, int)
            first_id = result.production_preflight_run_id

            with sqlite3.connect(db) as conn:
                row = conn.execute('''
                    SELECT production_artifact_id, preflight_provider,
                           preflight_version, preflight_profile_reference,
                           execution_status, preflight_result, executed_at,
                           report_reference, report_checksum
                    FROM production_preflight_run
                    WHERE production_preflight_run_id = ?
                ''', (first_id,)).fetchone()
            assert row == (1, 'TestProvider', '1.0', 'test-profile',
                           'PENDING', 'NOT_EVALUATED', None, None, None), row
            print('[PASS] PENDING execution created and committed with metadata')

            second = operations.execute(CreatePreflightRunRequest(1))
            assert second.success
            assert second.production_preflight_run_id != first_id
            print('[PASS] Intentional new request receives a distinct run identity')

            try:
                operations.execute(CreatePreflightRunRequest(999))
            except (sqlite3.IntegrityError, ValueError):
                pass
            else:
                raise AssertionError('Unknown artifact was accepted')
            with sqlite3.connect(db) as conn:
                count = conn.execute('SELECT COUNT(*) FROM production_preflight_run').fetchone()[0]
            assert count == 2, count
            print('[PASS] Unknown artifact rejected without a partial run')

            for invalid in (0, -1, True, '1'):
                try:
                    CreatePreflightRunRequest(invalid)
                except ValueError:
                    pass
                else:
                    raise AssertionError(f'Invalid artifact identifier accepted: {invalid!r}')
            print('[PASS] Invalid request identifiers rejected')
        finally:
            operations.disconnect()

    print('FB-M05-01 C03-B create preflight run: PASS')


if __name__ == '__main__':
    main()
