#!/usr/bin/env python3
"""M03-05C — permanent verification of read-only evaluation history retrieval."""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from familybook.db.contracts import GetArtifactEvaluationHistoryRequest
from familybook.db.persistence import Persistence


def check(condition, label):
    assert condition, label
    print(f'[PASS] {label}')


def main():
    db = sqlite3.connect(':memory:')
    db.executescript('''
        CREATE TABLE production_artifact (production_artifact_id INTEGER PRIMARY KEY);
        CREATE TABLE production_evaluation (
            production_evaluation_id INTEGER PRIMARY KEY,
            production_artifact_id INTEGER NOT NULL,
            evaluation_result TEXT NOT NULL,
            evaluator_name TEXT NOT NULL,
            evaluator_version TEXT NOT NULL,
            evaluated_at TEXT NOT NULL,
            requirements_reference TEXT NOT NULL,
            evidence_reference TEXT
        );
        CREATE TABLE production_finding (
            production_finding_id INTEGER PRIMARY KEY,
            production_evaluation_id INTEGER NOT NULL,
            requirement_code TEXT NOT NULL,
            evaluation_result TEXT NOT NULL,
            severity TEXT NOT NULL,
            is_blocking INTEGER NOT NULL,
            expected_condition TEXT,
            observed_condition TEXT,
            evidence_reference TEXT,
            evidence_provenance TEXT NOT NULL,
            page_or_location TEXT,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        INSERT INTO production_artifact VALUES (1), (2);
        -- Deliberately insert later evaluation first, and use tied finding timestamps.
        INSERT INTO production_evaluation VALUES
            (20,1,'PASS','engine','2','2026-10-02T00:00:00','spec-v2',NULL),
            (10,1,'FAIL','engine','1','2026-10-01T00:00:00','spec-v1','proof-1'),
            (30,1,'PASS','engine','3','2026-10-02T00:00:00','spec-v3',NULL);
        INSERT INTO production_finding VALUES
            (12,10,'F-12','FAIL','ERROR',1,'yes','no','proof-12','inspector','page 2','second','2026-10-01T10:00:00'),
            (11,10,'F-11','FAIL','WARNING',0,'yes','no',NULL,'inspector','page 1','first','2026-10-01T10:00:00'),
            (21,20,'F-21','PASS','INFO',0,NULL,'yes',NULL,'inspector',NULL,'third','2026-10-02T10:00:00');
    ''')
    persistence = Persistence()
    persistence._connection = db

    def read(artifact_id):
        return persistence.execute(GetArtifactEvaluationHistoryRequest(artifact_id))

    empty = read(2)
    check(empty.success and empty.evaluations == (), 'Existing artifact has successful empty history')
    missing = read(999)
    check(not missing.success and missing.evaluations == (), 'Missing artifact reports failure')
    before = tuple(db.iterdump())
    result = read(1)
    check(result.success and result.production_artifact_id == 1, 'Retrieval succeeds for registered artifact')
    evaluations = result.evaluations
    check(tuple(e.production_evaluation_id for e in evaluations) == (10, 20, 30),
          'Evaluations ordered chronologically with ID tie-break')
    check(tuple(f.production_finding_id for f in evaluations[0].findings) == (11, 12),
          'Findings ordered deterministically and associated with first evaluation')
    check(tuple(f.production_finding_id for f in evaluations[1].findings) == (21,) and
          evaluations[2].findings == (), 'Findings isolated by evaluation; zero-finding evaluation retained')
    check(evaluations[0].evaluation_result == 'FAIL' and
          evaluations[0].findings[0].is_blocking is False and
          evaluations[0].findings[1].is_blocking is True,
          'Historical outcomes and blocking flags retained')
    check(evaluations[0].requirements_reference == 'spec-v1' and
          evaluations[1].requirements_reference == 'spec-v2',
          'Evaluation provenance preserved')
    check(tuple(db.iterdump()) == before, 'Retrieval does not modify stored records')
    check(read(1).evaluations[0].production_evaluation_id == 10,
          'Repeated retrieval is stable')
    db.close()
    print('M03 historical evaluation retrieval verification: PASS')


if __name__ == '__main__':
    main()
