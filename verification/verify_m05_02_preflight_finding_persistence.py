#!/usr/bin/env python3
"""Verify ordered external findings through Operations, isolated from internal findings."""
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from familybook.db.contracts import (CreatePreflightRunRequest, TransitionPreflightRunRequest,
    RecordPreflightFindingsRequest, ListPreflightFindingsRequest)
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence

ROOT = Path(__file__).resolve().parent.parent
SQL = (ROOT / 'resources/database/schema.sql').read_text(encoding='utf-8')

def ddl(name):
    start = SQL.index('CREATE TABLE ' + name + ' (')
    return SQL[start:SQL.index(';', start) + 1]

def main():
    with TemporaryDirectory() as folder:
        db = Path(folder) / 'findings.fbk'
        with sqlite3.connect(db) as con:
            con.execute('PRAGMA foreign_keys = ON')
            con.execute('CREATE TABLE production_artifact (production_artifact_id INTEGER PRIMARY KEY)')
            con.executescript(ddl('production_preflight_run'))
            con.executescript(ddl('production_preflight_finding'))
            con.execute('INSERT INTO production_artifact VALUES (1)')
        ops = Operations(Persistence())
        ops.connect(db)
        try:
            run = ops.execute(CreatePreflightRunRequest(1, provider='Test'))
            assert run.success
            rid = run.production_preflight_run_id
            req = RecordPreflightFindingsRequest(rid, (
                ('ERROR', 'OutputIntent missing', None),
                ('WARNING', 'Page box missing', '1,2'),
            ))
            assert not ops.execute(req).success  # PENDING is not writable
            assert ops.execute(TransitionPreflightRunRequest(
                rid, 'PENDING', 'RUNNING', executed_at='2026-10-19T10:00:00Z')).success
            assert ops.execute(req).success
            assert not ops.execute(req).success  # no accidental duplicate
            result = ops.execute(ListPreflightFindingsRequest(rid))
            assert result.success and len(result.findings) == 2
            assert [(x.finding_order, x.original_message, x.affected_pages) for x in result.findings] == [
                (1, 'OutputIntent missing', None), (2, 'Page box missing', '1,2')]
            assert not ops.execute(ListPreflightFindingsRequest(99999)).success
            assert ops.execute(TransitionPreflightRunRequest(
                rid, 'RUNNING', 'COMPLETED', preflight_result='FAIL',
                report_reference='reports/test.pdf', report_checksum='a' * 64)).success
            assert not ops.execute(RecordPreflightFindingsRequest(rid, ())).success
        finally:
            ops.disconnect()
    print('[PASS] External preflight findings persistence, ordering, lifecycle and isolation')

if __name__ == '__main__':
    main()
