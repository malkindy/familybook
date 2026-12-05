#!/usr/bin/env python3
"""Exercise the real Publication index with controlled persistence fixtures."""
from pathlib import Path
from types import SimpleNamespace as NS
from tempfile import TemporaryDirectory
from unittest.mock import patch
from dataclasses import replace
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'src')]
from flask import Flask
from web.routes import publication as route
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.profile_identity import profile_requirements_reference
from familybook.db.contracts import GetProductionArtifactRequest, GetArtifactEvaluationHistoryRequest, ListPreflightFindingsRequest

app = Flask(__name__)
app.secret_key = 'controlled-test-only'
profile = ProductionProfileDefinition('Test', None, 'Printer', (
    ProductionPropertyRecord('PDF_STANDARD', 'PDF', 'TEXT', None, 'PDF/X-4'),
))
original = profile_requirements_reference(1, profile)
with TemporaryDirectory() as directory:
    root = Path(directory)
    project = root / 'output' / 'fixture'
    pdf = project / 'production/artifacts/test.pdf'
    pdf.parent.mkdir(parents=True)
    data = b'%PDF-1.6\nfixture'
    pdf.write_bytes(data)
    artifact = NS(publication_id=1, production_artifact_id=3, artifact_type='PDF',
                  filename=pdf.name, file_reference=pdf.relative_to(project).as_posix(),
                  file_size_bytes=len(data), checksum=hashlib.sha256(data).hexdigest())
    report = project / 'production/preflight' / ('acrobat-' + 'a'*32 + '.pdf')
    report.parent.mkdir()
    report.write_bytes(data)
    ref = report.relative_to(project).as_posix()
    digest = hashlib.sha256(data).hexdigest()
    report.with_suffix('.attestation.json').write_text(json.dumps(dict(
        retained_report_reference=ref, retained_report_sha256=digest, profile_comparison='MATCH')))
    run = NS(production_preflight_run_id=1, production_artifact_id=3, execution_status='COMPLETED',
             preflight_result='PASS', preflight_profile_reference='X4', report_reference=ref, report_checksum=digest)
    evaluation = NS(production_evaluation_id=1, production_artifact_id=3, evaluated_at='now',
                    requirements_reference=original, evaluation_result='PASS', findings=(
                        NS(production_evaluation_id=1, requirement_code='TEST', evaluation_result='PASS'),))
    def execute(req):
        assert opened[0], 'Database already closed'
        if isinstance(req, GetProductionArtifactRequest): return NS(success=True, artifact=artifact)
        if isinstance(req, GetArtifactEvaluationHistoryRequest): return NS(success=True, evaluations=(evaluation,))
        if isinstance(req, ListPreflightFindingsRequest): return NS(success=True, findings=())
        raise AssertionError(req)
    opened = [False]
    db = NS(_operations=NS(execute=execute), open_project=lambda _: opened.__setitem__(0, True),
            close_project=lambda: opened.__setitem__(0, False),
            get_publication_configuration=lambda _: NS(success=True, production_profile_id=1),
            get_publication_content=lambda _: NS(contents=()))
    service = NS(_project=db, list_publications=lambda: NS(publications=(NS(publication_id=1),)),
                 list_production_profiles=lambda: NS(profiles=()),
                 list_production_artifacts=lambda: NS(success=True, artifacts=(artifact,)),
                 list_artifact_preflight_runs=lambda _: NS(success=True, runs=(run,)))
    manager = NS(get_profile_by_id=lambda _: NS(success=True, production_profile_id=1), to_definition=lambda _: profile)
    def check(label, artifact_ok=True, profile_ok=True, report_ok=True):
        with app.test_request_context('/publication/?publication_id=1'):
            route.session['current_project'] = 'fixture'
            with patch.multiple(route, PublisherService=lambda: service, ProductionManager=lambda _: manager,
                                PROJECT_DIRECTORY=root, PRODUCTION_RESOURCE_DIRECTORY=root/'absent',
                                render_template=lambda _, **kw: kw):
                result = route.index()
        assert not opened[0]
        readiness = result['print_readiness']
        assert readiness.status == 'INCOMPLETE', readiness
        assert ('Registered PDF integrity not verified' not in readiness.reasons) == artifact_ok, readiness
        assert ('Internal evaluation profile currency not verified' not in readiness.reasons) == profile_ok, readiness
        assert bool(result['preflight_profile_comparisons']) == report_ok, result['preflight_profile_comparisons']
        assert 'External evidence identity and integrity not verified' in readiness.reasons
        assert 'Full required PDF standard compliance not verified' in readiness.reasons
        print('[PASS]', label)
    check('Valid artifact and matching profile; external PASS cannot approve')
    pdf.write_bytes(data+b'changed')
    check('Modified artifact rejected', artifact_ok=False)
    pdf.unlink()
    check('Missing artifact rejected', artifact_ok=False)
    pdf.write_bytes(data)
    profile = replace(profile, printer_name='Changed')
    check('Changed profile rejected', profile_ok=False)
    profile = replace(profile, printer_name='Printer')
    evaluation.requirements_reference = 'legacy'
    check('Historical profile reference rejected', profile_ok=False)
    evaluation.requirements_reference = original
    report.write_bytes(data+b'changed')
    check('Modified report comparison suppressed', report_ok=False)
    report.unlink()
    check('Missing report comparison suppressed', report_ok=False)
print('[PASS] PD-07 Package 1 Publication route acceptance')
