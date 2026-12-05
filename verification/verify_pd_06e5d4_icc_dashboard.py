#!/usr/bin/env python3
"""ICC evidence, dashboard row and readiness policy acceptance."""
from dataclasses import replace
from pathlib import Path
from jinja2 import Environment, StrictUndefined
from familybook.production.artifact_inspection import ArtifactInspection
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.print_readiness import assess_print_readiness
from familybook.db.contracts import ProductionFindingHistoryRecord, ProductionEvaluationHistoryRecord


CODES = ('PDF_OUTPUT_INTENT', 'PDF_EMBEDDED_ICC', 'ICC_PROFILE_CHECKSUM')


def main():
    root = Path(__file__).resolve().parents[1]
    digest = 'a' * 64
    inspection = ArtifactInspection(
        pdf_version='1.6', page_count=1, encrypted=False, pdfx_version=None,
        trapped=None, media_boxes=((0, 0, 100, 100),),
        trim_boxes=((0, 0, 100, 100),), bleed_boxes=(None,),
        output_intent_count=1, output_condition_identifier="PSO Coated v3",
        output_intent_info=None, embedded_icc=True, embedded_icc_size=152,
        embedded_icc_sha256=digest, fonts=(), has_embedded_files=False,
        has_acroform=False, has_javascript=False, has_open_action=False,
        has_additional_actions=False, has_collection=False, annotation_types=(),
        transfer_function_count=0, alternate_image_count=0,
        three_d_annotation_count=0, movie_annotation_count=0,
        sound_annotation_count=0, screen_annotation_count=0,
        live_transparency_count=0, images=(), overprint_evidence=(),
        structural_inspection_issues=(), multimedia_object_count=0, pdfx_output_intent_count=1,
        output_intent_inspection_issues=(), icc_validation_issues=())
    checker = ProductionComplianceChecker()
    template = (root / 'web/templates/publication/index.html').read_text(encoding='utf-8')
    start = template.index("{% for finding in findings|sort(attribute='is_blocking', reverse=true) %}")
    end = template.index('{% endfor %}', start) + len('{% endfor %}')
    fragment = Environment(autoescape=True, undefined=StrictUndefined).from_string(template[start:end])

    profile = ProductionProfileDefinition("ICC acceptance", None, None, (
        ProductionPropertyRecord("ICC_PROFILE_CHECKSUM", "COLOR", "TEXT", None, digest),))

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

    cases = (
        ('Valid ICC', {}, ('PASS', 'PASS', 'PASS'), 'READY'),
        ('Checksum mismatch', {'embedded_icc_sha256': 'b' * 64}, ('PASS', 'PASS', 'FAIL'), 'NOT_READY'),
        ('Missing checksum', {'embedded_icc_sha256': None}, ('PASS', 'PASS', 'NOT_EVALUATED'), 'INCOMPLETE'),
        ('Missing validation', {'icc_validation_issues': None}, ('PASS', 'NOT_EVALUATED', 'PASS'), 'INCOMPLETE'),
        ('Invalid ICC', {'icc_validation_issues': ('Invalid envelope',)}, ('PASS', 'FAIL', 'PASS'), 'NOT_READY'),
        ('Missing intent coverage', {'output_intent_inspection_issues': None}, ('NOT_EVALUATED',)*3, 'INCOMPLETE'),
        ('Ambiguous intents', {'pdfx_output_intent_count': 2}, ('NOT_EVALUATED',)*3, 'INCOMPLETE'),
        ('Missing intent', {'pdfx_output_intent_count': 0, 'output_intent_count': 0, 'embedded_icc': False, 'embedded_icc_sha256': None}, ('FAIL', 'FAIL', 'NOT_EVALUATED'), 'NOT_READY'),
        ('Missing ICC', {'embedded_icc': False, 'embedded_icc_sha256': None}, ('PASS', 'FAIL', 'NOT_EVALUATED'), 'NOT_READY'),
        ('Failure precedence', {'output_intent_inspection_issues': ('Gap',), 'icc_validation_issues': ('Invalid envelope',)}, ('NOT_EVALUATED', 'FAIL', 'NOT_EVALUATED'), 'NOT_READY'),
        ('Checksum failure precedence', {'output_intent_inspection_issues': ('Gap',), 'embedded_icc_sha256': 'b'*64}, ('NOT_EVALUATED', 'NOT_EVALUATED', 'FAIL'), 'NOT_READY'),
    )
    for label, changes, statuses, readiness in cases:
        check(label, replace(inspection, **changes), dict(zip(CODES, statuses)), readiness)
    print('[PASS] PD-06E5-D4 ICC dashboard and readiness policy acceptance')


if __name__ == '__main__':
    main()
