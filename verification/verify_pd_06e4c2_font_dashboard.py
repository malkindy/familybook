#!/usr/bin/env python3
"""Read-only publication inspection, dashboard row and readiness policy acceptance."""
from dataclasses import replace
from pathlib import Path
import hashlib
import sys
from jinja2 import Environment, StrictUndefined
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.print_readiness import assess_print_readiness
from familybook.db.contracts import ProductionFindingHistoryRecord, ProductionEvaluationHistoryRecord


def main():
    root = Path(__file__).resolve().parents[1]
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'projects/output/demo/publication-1.pdf'
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    inspection = PdfArtifactInspector().inspect(path)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    profile = ProductionProfileDefinition('Font acceptance', None, None, (
        ProductionPropertyRecord('FONT_EMBEDDING_POLICY', 'PDF', 'TEXT', None, 'ALL_FONTS_EMBEDDED'),))
    checker = ProductionComplianceChecker()
    template = (root / 'web/templates/publication/index.html').read_text(encoding='utf-8')
    start = template.index("{% for finding in findings|sort(attribute='is_blocking', reverse=true) %}")
    end = template.index('{% endfor %}', start) + len('{% endfor %}')
    fragment = Environment(autoescape=True, undefined=StrictUndefined).from_string(template[start:end])

    def check(label, inspected, expected, readiness_expected):
        result = checker.check(profile, inspected, artifact_sha256=digest)
        finding = next(f for f in result.findings if f.requirement_code == 'FONT_EMBEDDING_POLICY')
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

    assert inspection.fonts, 'Publication contains no observed fonts'
    check('Actual publication', inspection, 'PASS', 'READY')
    check('Injected incomplete coverage', replace(inspection, font_inspection_issues=('Test coverage gap',)),
          'NOT_EVALUATED', 'INCOMPLETE')
    check('Injected unembedded font', replace(inspection, fonts=(replace(inspection.fonts[0], embedded=False),)),
          'FAIL', 'NOT_READY')
    print('[PASS] PD-06E4-C2 publication, dashboard row and readiness policy acceptance')


if __name__ == '__main__':
    main()
