"""M03-06C: end-to-end internal evaluation against real database Operations."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import sqlite3

from familybook.db.contracts import GetArtifactEvaluationHistoryRequest
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.production.compliance_result import ProductionComplianceResult, ProductionFinding
from familybook.production.internal_evaluation_service import ProductionInternalEvaluationService

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE production_artifact (
 production_artifact_id INTEGER PRIMARY KEY, publication_id INTEGER NOT NULL,
 artifact_type TEXT NOT NULL, artifact_purpose TEXT NOT NULL,
 file_reference TEXT NOT NULL, filename TEXT NOT NULL, checksum TEXT NOT NULL,
 file_size_bytes INTEGER NOT NULL, generated_at TEXT NOT NULL,
 renderer_name TEXT NOT NULL, renderer_version TEXT NOT NULL,
 generation_state_version INTEGER NOT NULL, generation_state TEXT NOT NULL
);
CREATE TABLE production_evaluation (
 production_evaluation_id INTEGER PRIMARY KEY,
 production_artifact_id INTEGER NOT NULL REFERENCES production_artifact(production_artifact_id),
 evaluation_result TEXT NOT NULL CHECK(evaluation_result IN ('PASS','FAIL','NOT_EVALUATED')),
 evaluator_name TEXT NOT NULL, evaluator_version TEXT NOT NULL,
 evaluated_at TEXT NOT NULL, requirements_reference TEXT NOT NULL, evidence_reference TEXT
);
CREATE TABLE production_finding (
 production_finding_id INTEGER PRIMARY KEY,
 production_evaluation_id INTEGER NOT NULL REFERENCES production_evaluation(production_evaluation_id),
 requirement_code TEXT NOT NULL,
 evaluation_result TEXT NOT NULL CHECK(evaluation_result IN ('PASS','FAIL','NOT_EVALUATED')),
 severity TEXT NOT NULL CHECK(severity IN ('INFO','WARNING','ERROR')),
 is_blocking INTEGER NOT NULL CHECK(is_blocking IN (0,1)),
 expected_condition TEXT, observed_condition TEXT, evidence_reference TEXT,
 evidence_provenance TEXT NOT NULL, page_or_location TEXT, message TEXT NOT NULL,
 created_at TEXT NOT NULL
);
"""


class Inspector:
    def __init__(self):
        self.calls = []
    def inspect(self, path):
        self.calls.append(path)
        return object()


class Checker:
    def __init__(self):
        self.result = None
        self.calls = 0
    def check(self, profile, inspection, *, artifact_sha256):
        import hashlib

        self.calls += 1
        assert profile is PROFILE
        assert artifact_sha256 == hashlib.sha256(
            b'%PDF-1.4\n% internal evaluation fixture\n%%EOF\n'
        ).hexdigest()
        return self.result


PROFILE = object()


def finding(status, code, *, blocking=False, source='PDF_INSPECTION'):
    return ProductionFinding(
        source=source, requirement_code=code, severity='ERROR' if blocking else 'INFO',
        status=status, message=f'{code}: {status}', blocks_approval=blocking,
    )


def expect_rejection(call):
    try:
        call()
    except (ValueError, FileNotFoundError):
        return
    raise AssertionError('Unsafe or invalid evaluation was accepted')


def main():
    with TemporaryDirectory(prefix='familybook-m03-internal-') as folder:
        project = Path(folder)
        db = project / 'test.fbk'
        with sqlite3.connect(db) as con:
            con.executescript(SCHEMA)
        retained = project / 'production' / 'artifacts' / 'test.pdf'
        retained.parent.mkdir(parents=True)
        original = b'%PDF-1.4\n% internal evaluation fixture\n%%EOF\n'
        retained.write_bytes(original)
        with sqlite3.connect(db) as con:
            con.execute('''INSERT INTO production_artifact VALUES
                (1, 7, 'PDF', 'FINAL', ?, 'test.pdf', ?, ?, ?, 'Prince', '16', 1, '{}')''',
                ('production/artifacts/test.pdf', hashlib.sha256(original).hexdigest(),
                 len(original), '2026-10-14T10:00:00+00:00'))
        operations = Operations(Persistence())
        operations.connect(db)
        operations._persistence._connection.execute('PRAGMA foreign_keys = ON')
        inspector, checker = Inspector(), Checker()
        service = ProductionInternalEvaluationService(
            operations, project, inspector=inspector, checker=checker)

        def evaluate():
            return service.evaluate_artifact(
                production_artifact_id=1, production_profile=PROFILE,
                requirements_reference='M03-06C-test', evaluator_name='Verifier',
                evaluator_version='1.0')

        def history():
            result = operations.execute(GetArtifactEvaluationHistoryRequest(1))
            assert result.success
            return result.evaluations

        try:
            checker.result = ProductionComplianceResult(
                findings=(finding('PASS', 'FONT'),), passed=True)
            first = evaluate()
            assert first.success and first.production_evaluation_id
            assert len(inspector.calls) == 1 and checker.calls == 1
            assert inspector.calls[0] == retained.resolve()
            assert history()[0].evaluation_result == 'PASS'
            print('[PASS] Registered PDF inspected and PASS evaluation persisted')

            checker.result = ProductionComplianceResult(
                findings=(finding('FAIL', 'DPI', blocking=True),), passed=False)
            second = evaluate()
            assert second.success and second.production_evaluation_id != first.production_evaluation_id
            assert history()[-1].evaluation_result == 'FAIL'
            print('[PASS] Failing requirement records FAIL')

            checker.result = ProductionComplianceResult(
                findings=(finding('NOT_EVALUATED', 'OVERPRINT'),), passed=True)
            third = evaluate()
            assert third.success and history()[-1].evaluation_result == 'NOT_EVALUATED'
            print('[PASS] NOT_EVALUATED is not silently promoted to PASS')

            checker.result = ProductionComplianceResult(findings=(), passed=True)
            fourth = evaluate()
            assert fourth.success and history()[-1].evaluation_result == 'NOT_EVALUATED'
            assert history()[-1].findings == ()
            print('[PASS] Zero findings do not imply PASS')

            checker.result = ProductionComplianceResult(
                findings=(finding('PASS', 'CHECK', blocking=True),), passed=False)
            fifth = evaluate()
            assert fifth.success and history()[-1].evaluation_result == 'FAIL'
            print('[PASS] Blocking compliance decision is not overridden by PASS findings')

            entries = history()
            assert len(entries) == 5
            assert [e.evaluation_result for e in entries] == [
                'PASS', 'FAIL', 'NOT_EVALUATED', 'NOT_EVALUATED', 'FAIL']
            assert entries[1].findings[0].requirement_code == 'DPI'
            assert entries[1].findings[0].is_blocking is True
            assert entries[2].findings[0].evidence_provenance == 'PDF_INSPECTION'
            assert all(e.evaluator_name == 'Verifier' and e.evaluator_version == '1.0'
                       and e.requirements_reference == 'M03-06C-test' for e in entries)
            print('[PASS] Finding mapping, provenance, and historical evaluations preserved')

            before = len(history())
            before_inspections = len(inspector.calls)
            retained.write_bytes(original + b'tampered')
            expect_rejection(evaluate)
            assert len(history()) == before and len(inspector.calls) == before_inspections
            retained.write_bytes(original)
            print('[PASS] Tampered PDF rejected before inspection and persistence')

            expect_rejection(lambda: service.evaluate_artifact(
                production_artifact_id=999, production_profile=PROFILE,
                requirements_reference='M03-06C-test'))
            assert len(history()) == before
            print('[PASS] Missing registered artifact rejected without evaluation')

            checker.result = ProductionComplianceResult(
                findings=(finding('UNKNOWN', 'INVALID'),), passed=True)
            expect_rejection(evaluate)
            assert len(history()) == before
            print('[PASS] Unsupported finding status rejected without persistence')

            checker.result = ProductionComplianceResult(
                findings=(finding('PASS', 'FINAL'),), passed=True)
            last = evaluate()
            assert last.success and len(history()) == before + 1
            assert history()[0].evaluation_result == 'PASS'
            print('[PASS] Reevaluation appends history without altering earlier records')
        finally:
            operations.disconnect()
    print('M03-06C internal evaluation integration verification: PASS')


if __name__ == '__main__':
    main()
