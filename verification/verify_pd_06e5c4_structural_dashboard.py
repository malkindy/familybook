#!/usr/bin/env python3
"""Structural evidence, dashboard row and readiness policy acceptance."""
from dataclasses import replace
from pathlib import Path
from jinja2 import Environment, StrictUndefined
from familybook.production.artifact_inspection import ArtifactInspection
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition
from familybook.production.print_readiness import assess_print_readiness
from familybook.db.contracts import ProductionFindingHistoryRecord, ProductionEvaluationHistoryRecord


FIELDS = {
    'PDF_EMBEDDED_FILES': ('has_embedded_files',),
    'PDF_JAVASCRIPT': ('has_javascript',),
    'PDF_DOCUMENT_ACTIONS': ('has_open_action', 'has_additional_actions'),
    'PDF_TRANSFER_FUNCTIONS': ('transfer_function_count',),
    'PDF_ALTERNATE_IMAGES': ('alternate_image_count',),
    'PDF_MULTIMEDIA': ('multimedia_object_count', 'three_d_annotation_count',
                       'movie_annotation_count', 'sound_annotation_count', 'screen_annotation_count'),
}


def main():
    root = Path(__file__).resolve().parents[1]
    digest = 'a' * 64
    inspection = ArtifactInspection(
        pdf_version='1.6', page_count=1, encrypted=False, pdfx_version=None,
        trapped=None, media_boxes=((0, 0, 100, 100),),
        trim_boxes=((0, 0, 100, 100),), bleed_boxes=(None,),
        output_intent_count=0, output_condition_identifier=None,
        output_intent_info=None, embedded_icc=False, embedded_icc_size=None,
        embedded_icc_sha256=None, fonts=(), has_embedded_files=False,
        has_acroform=False, has_javascript=False, has_open_action=False,
        has_additional_actions=False, has_collection=False, annotation_types=(),
        transfer_function_count=0, alternate_image_count=0,
        three_d_annotation_count=0, movie_annotation_count=0,
        sound_annotation_count=0, screen_annotation_count=0,
        live_transparency_count=0, images=(), overprint_evidence=(),
        structural_inspection_issues=(), multimedia_object_count=0)
    checker = ProductionComplianceChecker()
    template = (root / 'web/templates/publication/index.html').read_text(encoding='utf-8')
    start = template.index("{% for finding in findings|sort(attribute='is_blocking', reverse=true) %}")
    end = template.index('{% endfor %}', start) + len('{% endfor %}')
    fragment = Environment(autoescape=True, undefined=StrictUndefined).from_string(template[start:end])

    profile = ProductionProfileDefinition("Structural acceptance", None, None, ())

    def check(label, inspected, expected, readiness_expected):
        result = checker.check(profile, inspected, artifact_sha256=digest)
        findings = {f.requirement_code: f for f in result.findings}
        records = []
        for i, (code, status) in enumerate(expected.items(), 1):
            finding = findings[code]
            assert finding.status == status, (label, code, finding.status)
            assert finding.blocks_approval == (status != 'PASS'), (label, code)
            record = ProductionFindingHistoryRecord(i, 1, code, status,
                finding.severity, finding.blocks_approval, None, None, None,
                'PREFLIGHT', None, finding.message, 'now')
            html = fragment.render(findings=(record,))
            assert code.replace('_', ' ').title() in html, html
            assert '>' + status.replace('_', ' ') + '</strong>' in html, html
            assert ('<strong>Blocking</strong>' in html) == finding.blocks_approval
            records.append(record)
        evaluation = ProductionEvaluationHistoryRecord(1, 3, 'PASS', 'Test', '1', 'now', 'profile', None, tuple(records))
        readiness = assess_print_readiness(artifact_id=3, profile=profile, evaluation=evaluation,
            artifact_verified=True, evaluation_profile_verified=True, coverage_verified=True)
        assert readiness.status == readiness_expected, (label, readiness)
        print(f'[PASS] {label}: readiness policy: {readiness.status}')

    clean = dict.fromkeys(FIELDS, 'PASS')
    unknown = dict.fromkeys(FIELDS, 'NOT_EVALUATED')
    check('Clean structural evidence', inspection, clean, 'READY')
    incomplete = replace(inspection, structural_inspection_issues=('Injected gap',))
    check('Incomplete coverage', incomplete, unknown, 'INCOMPLETE')
    check('Missing coverage', replace(inspection, structural_inspection_issues=None), unknown, 'INCOMPLETE')
    for code, fields in FIELDS.items():
        field = fields[0]
        value = True if type(getattr(inspection, field)) is bool else 1
        check(code + ' violation', replace(inspection, **{field: value}),
              dict(clean, **{code: 'FAIL'}), 'NOT_READY')
        check(code + ' failure precedence', replace(incomplete, **{field: value}),
              dict(unknown, **{code: 'FAIL'}), 'NOT_READY')
        check(code + ' missing evidence', replace(inspection, **{field: None}),
              dict(clean, **{code: 'NOT_EVALUATED'}), 'INCOMPLETE')
    print('[PASS] PD-06E5-C4 structural dashboard and readiness policy acceptance')


if __name__ == '__main__':
    main()
