"""M04-03C2: PDF-bound stroke evidence reaches persisted internal findings."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import sqlite3

from familybook.db.contracts import GetArtifactEvaluationHistoryRequest
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.production.compliance_result import ProductionComplianceResult, ProductionFinding
from familybook.production.internal_evaluation_service import ProductionInternalEvaluationService
from familybook.production.stroke_geometry_evidence import StrokeGeometryEvidence, StrokeMeasurement
from verify_m03_internal_evaluation import SCHEMA, Inspector


class Checker:
    def __init__(self):
        self.calls = []

    def check(self, profile, inspection, **kwargs):
        self.calls.append(kwargs)
        evidence = kwargs.get('stroke_evidence')
        digest = kwargs.get('artifact_sha256')
        status = ('PASS' if evidence is not None and evidence.artifact_sha256 == digest
                  else 'NOT_EVALUATED')
        finding = ProductionFinding(
            source='VALIDATION', requirement_code='MINIMUM_LINE_WIDTH',
            severity='INFO' if status == 'PASS' else 'WARNING',
            status=status, message='Family Book stroke geometry evidence',
            blocks_approval=status != 'PASS',
        )
        return ProductionComplianceResult(
            findings=(finding,), passed=status == 'PASS',
        )


def main():
    with TemporaryDirectory(prefix='familybook-m04-03c2-') as folder:
        root = Path(folder)
        db = root / 'test.fbk'
        with sqlite3.connect(db) as conn:
            conn.executescript(SCHEMA)
        path = root / 'production' / 'artifacts' / 'test.pdf'
        path.parent.mkdir(parents=True)
        pdf = b'%PDF-1.4\n% controlled evidence test\n%%EOF\n'
        path.write_bytes(pdf)
        sha = hashlib.sha256(pdf).hexdigest()
        with sqlite3.connect(db) as conn:
            conn.execute('''INSERT INTO production_artifact VALUES
                (1, 7, 'PDF', 'FINAL', ?, 'test.pdf', ?, ?, ?, 'Prince', '16', 1, '{}')''',
                ('production/artifacts/test.pdf', sha, len(pdf),
                 '2026-10-16T10:00:00+00:00'))
        operations = Operations(Persistence())
        operations.connect(db)
        checker = Checker()
        service = ProductionInternalEvaluationService(
            operations, root, inspector=Inspector(), checker=checker)
        kinds = ('PARENT_CHILD', 'SPOUSE', 'MALE_BOX_BORDER', 'FEMALE_BOX_BORDER')
        def evidence(digest):
            return StrokeGeometryEvidence(
                artifact_sha256=digest, source='FAMILYBOOK_RENDER_GEOMETRY',
                measurements=tuple(StrokeMeasurement(k, 0.5, True) for k in kinds),
            )
        def evaluate(stroke_evidence):
            return service.evaluate_artifact(
                production_artifact_id=1, production_profile=object(),
                requirements_reference='M04-03C2', stroke_evidence=stroke_evidence)
        def last():
            result = operations.execute(GetArtifactEvaluationHistoryRequest(1))
            assert result.success
            return result.evaluations[-1]
        try:
            assert evaluate(evidence(sha)).success
            assert checker.calls[-1]['artifact_sha256'] == sha
            assert last().evaluation_result == 'PASS'
            assert last().findings[0].requirement_code == 'MINIMUM_LINE_WIDTH'
            print('[PASS] Verified PDF digest and evidence transported into persisted finding')

            assert evaluate(evidence('0' * 64)).success
            assert last().evaluation_result == 'NOT_EVALUATED'
            print('[PASS] Mismatched evidence cannot yield production PASS')

            assert evaluate(None).success
            assert checker.calls[-1] == {'artifact_sha256': sha}
            print('[PASS] Verified PDF digest transported without optional evidence')

            path.write_bytes(pdf + b'tampered')
            before = len(operations.execute(GetArtifactEvaluationHistoryRequest(1)).evaluations)
            try:
                evaluate(evidence(sha))
            except ValueError:
                pass
            else:
                raise AssertionError('Tampered retained PDF was accepted')
            assert len(operations.execute(GetArtifactEvaluationHistoryRequest(1)).evaluations) == before
            print('[PASS] Tampered registered PDF rejected before compliance and persistence')
        finally:
            operations.disconnect()
    print('M04-03C2 internal evaluation integration: PASS')


if __name__ == '__main__':
    main()
