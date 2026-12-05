#!/usr/bin/env python3
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import replace
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.requirement_coverage import verify_requirement_coverage

profile = ProductionProfileDefinition('Test', None, None, (
    ProductionPropertyRecord('PDF_STANDARD', 'PDF', 'ENUM', None, 'PDF/X-4'),
))
artifact = NS(production_artifact_id=5, file_reference='production/artifacts/test.pdf')
structural = ('PDF_ENCRYPTION', 'PDF_EMBEDDED_FILES', 'PDF_ACROFORM', 'PDF_JAVASCRIPT',
              'PDF_DOCUMENT_ACTIONS', 'PDF_COLLECTION', 'PDF_MULTIMEDIA', 'PDF_TRANSFER_FUNCTIONS',
              'PDF_ALTERNATE_IMAGES', 'PDF_OUTPUT_INTENT', 'PDF_EMBEDDED_ICC', 'PDF_PAGE_BOX_RELATIONSHIPS')
rows = tuple(NS(requirement_code=c, production_evaluation_id=15, evaluation_result='PASS',
                evidence_reference=artifact.file_reference,
                evidence_provenance='VALIDATION' if c in structural else 'PREFLIGHT')
             for c in structural + ('WHITE_OVERPRINT_SAFETY', 'PDF_STANDARD'))
evaluation = NS(production_artifact_id=5, production_evaluation_id=15,
                evidence_reference=artifact.file_reference, findings=rows)

def check(label, expected, **changes):
    args = dict(artifact=artifact, profile=profile, evaluation=evaluation,
                artifact_verified=True, profile_verified=True)
    args.update(changes)
    assert verify_requirement_coverage(**args) is expected, label
    print('[PASS]', label)

def findings(items):
    return NS(**(vars(evaluation) | {'findings': items}))

check('Complete checklist; optional requirements omitted', True)
check('Missing configured finding', False, evaluation=findings(rows[:-1]))
check('Missing mandatory structural finding', False, evaluation=findings(rows[1:]))
check('Duplicate finding', False, evaluation=findings(rows + rows[:1]))
check('Unknown configured property', False, profile=replace(profile, properties=profile.properties + (
    ProductionPropertyRecord('UNKNOWN', 'PDF', 'TEXT', None, 'x'),)))
check('Artifact integrity unverified', False, artifact_verified=False)
check('Profile identity unverified', False, profile_verified=False)
check('Wrong artifact', False, evaluation=NS(**(vars(evaluation) | {'production_artifact_id': 6})))
for field, value in [('production_evaluation_id', 16), ('evidence_reference', 'wrong.pdf'),
                     ('evidence_provenance', 'OTHER'), ('evaluation_result', 'NOT_EVALUATED')]:
    check('Invalid finding: ' + field, False, evaluation=findings(rows[:-1] + (NS(**(vars(rows[-1]) | {field: value})),)))
check('Conclusive failure still covered', True, evaluation=findings(rows[:-1] + (NS(**(vars(rows[-1]) | {'evaluation_result': 'FAIL'})),)))
print('[PASS] PD-07I1 requirement coverage')
