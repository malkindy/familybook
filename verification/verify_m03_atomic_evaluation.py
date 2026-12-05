"""M03: verify atomic evaluation persistence against the approved SQLite tables."""

from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3

from familybook.db.contracts import (
    EvaluationFindingInput,
    RecordEvaluationWithFindingsRequest,
)
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence


SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE production_artifact (production_artifact_id INTEGER PRIMARY KEY);
INSERT INTO production_artifact VALUES (1);
CREATE TABLE production_evaluation (
    production_evaluation_id INTEGER PRIMARY KEY,
    production_artifact_id INTEGER NOT NULL,
    evaluation_result TEXT NOT NULL CHECK (evaluation_result IN ('PASS', 'FAIL', 'NOT_EVALUATED')),
    evaluator_name TEXT NOT NULL,
    evaluator_version TEXT NOT NULL,
    evaluated_at TEXT NOT NULL,
    requirements_reference TEXT NOT NULL,
    evidence_reference TEXT,
    FOREIGN KEY (production_artifact_id) REFERENCES production_artifact(production_artifact_id) ON DELETE RESTRICT
);
CREATE TABLE production_finding (
    production_finding_id INTEGER PRIMARY KEY,
    production_evaluation_id INTEGER NOT NULL,
    requirement_code TEXT NOT NULL,
    evaluation_result TEXT NOT NULL CHECK (evaluation_result IN ('PASS', 'FAIL', 'NOT_EVALUATED')),
    severity TEXT NOT NULL CHECK (severity IN ('INFO', 'WARNING', 'ERROR')),
    is_blocking INTEGER NOT NULL CHECK (is_blocking IN (0, 1)),
    expected_condition TEXT,
    observed_condition TEXT,
    evidence_reference TEXT,
    evidence_provenance TEXT NOT NULL,
    page_or_location TEXT,
    message TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (production_evaluation_id) REFERENCES production_evaluation(production_evaluation_id) ON DELETE RESTRICT
);
"""


def finding(*, severity='ERROR', code='PDF_STANDARD'):
    return EvaluationFindingInput(
        requirement_code=code,
        evaluation_result='FAIL',
        severity=severity,
        is_blocking=True,
        evidence_provenance='PDF_INSPECTION',
        message='Test finding',
        created_at='2026-10-14T10:00:00Z',
    )


def request(*, artifact_id=1, outcome='FAIL', findings=()):
    return RecordEvaluationWithFindingsRequest(
        production_artifact_id=artifact_id,
        evaluation_result=outcome,
        evaluator_name='M03 Verification',
        evaluator_version='1.0',
        evaluated_at='2026-10-14T10:00:00Z',
        requirements_reference='M03-test',
        findings=tuple(findings),
    )


def counts(db):
    with sqlite3.connect(db) as connection:
        return tuple(connection.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
                     for table in ('production_evaluation', 'production_finding'))


def main():
    with TemporaryDirectory(prefix='familybook-m03-') as temporary:
        db = Path(temporary) / 'verification.fbk'
        with sqlite3.connect(db) as connection:
            connection.executescript(SCHEMA)
        persistence = Persistence()
        operations = Operations(persistence)
        operations.connect(db)
        persistence._connection.execute('PRAGMA foreign_keys = ON')
        try:
            first = operations.execute(request(findings=(finding(), finding(code='FONT_EMBEDDING_POLICY'))))
            assert first.success and isinstance(first.production_evaluation_id, int)
            assert counts(db) == (1, 2)
            with sqlite3.connect(db) as connection:
                ids = [r[0] for r in connection.execute('SELECT production_evaluation_id FROM production_finding')]
            assert ids == [first.production_evaluation_id] * 2
            print('[PASS] Evaluation and two findings committed with correct parent ID')

            before = counts(db)
            try:
                operations.execute(request(findings=(finding(), finding(severity='INVALID'))))
            except sqlite3.IntegrityError:
                pass
            else:
                raise AssertionError('Invalid finding must fail')
            assert counts(db) == before
            print('[PASS] Invalid second finding rolls back evaluation and first finding')

            zero = operations.execute(request(outcome='PASS', findings=()))
            assert zero.success and zero.production_evaluation_id != first.production_evaluation_id
            assert counts(db) == (2, 2)
            print('[PASS] Completed zero-finding evaluation recorded')

            again = operations.execute(request(findings=(finding(code='MINIMUM_IMAGE_DPI'),)))
            assert again.success and again.production_evaluation_id not in (
                first.production_evaluation_id, zero.production_evaluation_id
            )
            assert counts(db) == (3, 3)
            with sqlite3.connect(db) as connection:
                first_count = connection.execute(
                    'SELECT COUNT(*) FROM production_finding WHERE production_evaluation_id = ?',
                    (first.production_evaluation_id,),
                ).fetchone()[0]
            assert first_count == 2
            print('[PASS] Reevaluation appends history without altering earlier findings')

            before = counts(db)
            try:
                operations.execute(request(artifact_id=999, findings=(finding(),)))
            except sqlite3.IntegrityError:
                pass
            else:
                raise AssertionError('Missing artifact must fail')
            assert counts(db) == before
            print('[PASS] Missing parent artifact rejected without partial records')
        finally:
            operations.disconnect()
    print('M03 atomic evaluation verification: PASS')


if __name__ == '__main__':
    main()
