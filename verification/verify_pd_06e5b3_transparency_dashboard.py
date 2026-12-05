#!/usr/bin/env python3
"""Synthetic transparency evidence, dashboard row and readiness policy acceptance."""
from dataclasses import replace
from pathlib import Path
from jinja2 import Environment, StrictUndefined
from familybook.production.artifact_inspection import ArtifactInspection
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.print_readiness import assess_print_readiness
from familybook.db.contracts import ProductionFindingHistoryRecord, ProductionEvaluationHistoryRecord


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
        live_transparency_count=0, images=(), overprint_evidence=())
    checker = ProductionComplianceChecker()
    template = (root / 'web/templates/publication/index.html').read_text(encoding='utf-8')
    start = template.index("{% for finding in findings|sort(attribute='is_blocking', reverse=true) %}")
    end = template.index('{% endfor %}', start) + len('{% endfor %}')
    fragment = Environment(autoescape=True, undefined=StrictUndefined).from_string(template[start:end])

    def check(label, policy, inspected, expected, readiness_expected):
        profile = ProductionProfileDefinition("Transparency acceptance", None, None, (
            ProductionPropertyRecord("TRANSPARENCY_POLICY", "TRANSPARENCY", "ENUM", None, policy),))
        result = checker.check(profile, inspected, artifact_sha256=digest)
        finding = next(f for f in result.findings if f.requirement_code == 'TRANSPARENCY_POLICY')
        assert finding.status == expected, (label, finding.status, finding.message)
        assert finding.blocks_approval == (expected != 'PASS')
        record = ProductionFindingHistoryRecord(1, 1, finding.requirement_code, finding.status,
            finding.severity, finding.blocks_approval, None, None, None, 'PREFLIGHT', None, finding.message, 'now')
        html = fragment.render(findings=(record,))
        assert '>' + expected.replace('_', ' ') + '</strong>' in html, html
        assert ('<strong>Blocking</strong>' in html) == finding.blocks_approval
        # Deliberately optimistic aggregate and verification flags: the individual
        # finding must still prevent readiness when incomplete or failed.
        evaluation = ProductionEvaluationHistoryRecord(1, 3, 'PASS', 'Test', '1', 'now', 'profile', None, (record,))
        readiness = assess_print_readiness(artifact_id=3, profile=profile, evaluation=evaluation,
            artifact_verified=True, evaluation_profile_verified=True, coverage_verified=True)
        assert readiness.status == readiness_expected, (label, readiness)
        print(f'[PASS] {label}: {expected}; readiness policy: {readiness.status}')

    incomplete = replace(inspection, transparency_inspection_issues=('Test coverage gap',))
    transparent = replace(inspection, live_transparency_count=1)
    missing = replace(inspection, live_transparency_count=None)
    check('Opaque', 'PROHIBIT', inspection, 'PASS', 'READY')
    check('Transparent', 'PROHIBIT', transparent, 'FAIL', 'NOT_READY')
    check('Incomplete', 'PROHIBIT', incomplete, 'NOT_EVALUATED', 'INCOMPLETE')
    check('Failure precedence', 'PROHIBIT', replace(incomplete, live_transparency_count=1), 'FAIL', 'NOT_READY')
    check('Missing evidence', 'PROHIBIT', missing, 'NOT_EVALUATED', 'INCOMPLETE')
    for label, evidence in (('Opaque', inspection), ('Transparent', transparent),
                            ('Incomplete', incomplete), ('Missing evidence', missing)):
        check('ALLOW_LIVE ' + label, 'ALLOW_LIVE', evidence, 'PASS', 'READY')
    print('[PASS] PD-06E5-B3 transparency dashboard row and readiness policy acceptance')


if __name__ == '__main__':
    main()
