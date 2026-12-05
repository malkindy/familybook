#!/usr/bin/env python3
"""Printer marks finding, actual dashboard row and isolated readiness policy."""
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from jinja2 import Environment, StrictUndefined
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.printer_marks import PrinterMarkObservation, PrinterMarksEvidence
from familybook.production.print_readiness import assess_print_readiness
from familybook.db.contracts import ProductionFindingHistoryRecord, ProductionEvaluationHistoryRecord


def main():
    root = Path(__file__).resolve().parents[1]
    template = (root / 'web/templates/publication/index.html').read_text(encoding='utf-8')
    start = template.index("{% for finding in findings|sort(attribute='is_blocking', reverse=true) %}")
    end = template.index('{% endfor %}', start) + len('{% endfor %}')
    fragment = Environment(autoescape=True, undefined=StrictUndefined).from_string(template[start:end])
    sha = 'a' * 64
    box = (0., 0., 600., 800.)
    inspection = SimpleNamespace(pdfx_version=None, encrypted=False, has_embedded_files=False,
        has_acroform=False, has_javascript=False, has_open_action=False, has_additional_actions=False,
        has_collection=False, three_d_annotation_count=0, movie_annotation_count=0,
        sound_annotation_count=0, screen_annotation_count=0, live_transparency_count=0,
        transfer_function_count=0, alternate_image_count=0, output_intent_count=1,
        embedded_icc=True, embedded_icc_sha256='b'*64, page_count=1,
        media_boxes=(box,), trim_boxes=(box,), bleed_boxes=(box,), fonts=(), images=())
    checker = ProductionComplianceChecker()

    def evidence(crop, registration):
        return PrinterMarksEvidence(sha, tuple(PrinterMarkObservation(1, kind, present,
            True if present else None, True) for kind, present in
            (('CROP', crop), ('REGISTRATION', registration))), (1,), True, True)

    def check(label, mode, ev, status):
        profile = ProductionProfileDefinition('Marks acceptance', None, None, (
            ProductionPropertyRecord('PRINTER_MARKS', 'FINISHING', 'ENUM', None, mode),))
        result = checker.check(profile, inspection, artifact_sha256=sha, printer_marks_evidence=ev)
        rows = [f for f in result.findings if f.requirement_code == 'PRINTER_MARKS']
        assert len(rows) == 1, rows
        f = rows[0]
        assert f.status == status, (label, f.status, f.message)
        assert f.blocks_approval == (status != 'PASS')
        record = ProductionFindingHistoryRecord(1, 1, f.requirement_code, f.status,
            f.severity, f.blocks_approval, None, None, None, 'PREFLIGHT', None, f.message, 'now')
        html = fragment.render(findings=(record,))
        assert 'Printer Marks' in html
        assert '>' + status.replace('_', ' ') + '</strong>' in html
        assert ('<strong>Blocking</strong>' in html) == f.blocks_approval
        evaluation = ProductionEvaluationHistoryRecord(1, 3, 'PASS', 'Test', '1', 'now', 'profile', None, (record,))
        readiness = assess_print_readiness(artifact_id=3, profile=profile, evaluation=evaluation,
            artifact_verified=True, evaluation_profile_verified=True, coverage_verified=True)
        wanted = {'PASS':'READY', 'FAIL':'NOT_READY', 'NOT_EVALUATED':'INCOMPLETE'}[status]
        assert readiness.status == wanted, (label, readiness)
        print(f'[PASS] {label}: {status} / {wanted}')

    for mode, crop, registration in (('NONE', False, False), ('CROP_MARKS', True, False),
        ('REGISTRATION_MARKS', False, True), ('CROP_AND_REGISTRATION_MARKS', True, True)):
        check(mode, mode, evidence(crop, registration), 'PASS')
    check('Missing required crop', 'CROP_MARKS', evidence(False, False), 'FAIL')
    check('Missing required registration', 'REGISTRATION_MARKS', evidence(False, False), 'FAIL')
    check('Prohibited crop', 'NONE', evidence(True, False), 'FAIL')
    check('Prohibited registration', 'CROP_MARKS', evidence(True, True), 'FAIL')
    good = evidence(True, False)
    check('Unsupported geometry', 'CROP_MARKS', replace(good, inspection_supported=False), 'NOT_EVALUATED')
    check('Missing evidence', 'CROP_MARKS', None, 'NOT_EVALUATED')
    check('Incomplete coverage', 'CROP_MARKS', replace(good, artifact_coverage_complete=False), 'NOT_EVALUATED')
    check('Wrong artifact', 'CROP_MARKS', replace(good, artifact_sha256='c'*64), 'NOT_EVALUATED')
    print('[PASS] PD-06E5-E5E printer marks dashboard and readiness policy acceptance')


if __name__ == '__main__':
    main()
