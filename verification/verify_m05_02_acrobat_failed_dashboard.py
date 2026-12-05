#!/usr/bin/env python3
"""FB-M05-02B3B: failed Acrobat report findings in dashboard history.

Uses an isolated temporary SQLite database; never opens an existing project.
"""
import hashlib
import sqlite3
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from jinja2 import Environment

from familybook.db.contracts import ListPreflightFindingsRequest
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.production.acrobat_preflight_import_service import AcrobatPreflightImportService

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = (ROOT / 'resources/database/schema.sql').read_text(encoding='utf-8')
TEMPLATE = (ROOT / 'web/templates/publication/index.html').read_text(encoding='utf-8')


def ddl(table):
    start = SCHEMA.index('CREATE TABLE ' + table + ' (')
    return SCHEMA[start:SCHEMA.index(';', start) + 1]


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python verification/verify_m05_02_acrobat_failed_dashboard.py FAIL_REPORT.pdf')
    report = Path(sys.argv[1]).resolve(strict=True)
    with TemporaryDirectory(prefix='fb-m05-dashboard-') as folder:
        project = Path(folder)
        db = project / 'test.fbk'
        artifact_bytes = b"%PDF-1.7\n% Family Book dashboard test artifact\n"
        artifact_dir = project / 'production' / 'artifacts'
        artifact_dir.mkdir(parents=True)
        (artifact_dir / 'test-artifact.pdf').write_bytes(artifact_bytes)
        artifact_checksum = hashlib.sha256(artifact_bytes).hexdigest()
        with sqlite3.connect(db) as connection:
            connection.execute('PRAGMA foreign_keys=ON')
            connection.execute("""CREATE TABLE production_artifact (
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
                generation_state_version INTEGER NOT NULL
            )""")
            connection.executescript(ddl('production_preflight_run'))
            connection.executescript(ddl('production_preflight_finding'))
            connection.execute(
                'INSERT INTO production_artifact VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
                (
                    1, 1, 'PDF', 'DEVELOPMENT',
                    'production/artifacts/test-artifact.pdf', 'test-artifact.pdf',
                    artifact_checksum, len(artifact_bytes),
                    '2026-10-23T00:00:00+00:00', 'M05 dashboard test', '1', 1,
                ),
            )
        operations = Operations(Persistence())
        operations.connect(db)
        try:
            imported = AcrobatPreflightImportService(project, operations).import_report(
                1, report, operator_confirmed=True,
                filename_difference_confirmed=True,
                filename_difference_explanation='Registered test PDF differs from Acrobat report filename',
            )
            assert imported.outcome == 'FAIL', 'Expected failed Acrobat report'
            result = operations.execute(ListPreflightFindingsRequest(imported.preflight_run_id))
            assert result.success, result.message
            findings = result.findings
            assert len(findings) == 7, f'Expected 7 findings; got {len(findings)}'

            # Render the actual external-findings block from the dashboard template.
            begin = TEMPLATE.index('{% set external_findings =')
            end_marker = '{% if run.report_checksum %}'
            end = TEMPLATE.index(end_marker, begin)
            fragment = TEMPLATE[begin:end]
            run = SimpleNamespace(production_preflight_run_id=imported.preflight_run_id)
            rendered = Environment(autoescape=True).from_string(fragment).render(
                run=run,
                preflight_findings={imported.preflight_run_id: findings},
            )
            assert 'External Findings (7)' in rendered
            for finding in findings:
                # Jinja escapes potentially unsafe report messages.
                from markupsafe import escape
                assert str(escape(finding.original_message)) in rendered
                if finding.affected_pages:
                    assert str(escape(finding.affected_pages)) in rendered
            assert '<li>' in rendered and rendered.count('<li>') == 7
        finally:
            operations.disconnect()
    print('[PASS] Failed Acrobat report: seven persisted findings rendered in dashboard template')


if __name__ == '__main__':
    main()
