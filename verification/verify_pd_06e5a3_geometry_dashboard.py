#!/usr/bin/env python3
"""Geometry-only acceptance using saved PDFs and the actual dashboard row."""
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import sys
import pikepdf
from jinja2 import Environment, StrictUndefined
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.loader import ProductionProfileLoader
from familybook.production.print_readiness import assess_print_readiness
from familybook.db.contracts import ProductionFindingHistoryRecord, ProductionEvaluationHistoryRecord


def main():
    root = Path(__file__).resolve().parents[1]
    codes = {'FINISHED_WIDTH', 'FINISHED_HEIGHT', 'BLEED_TOP', 'BLEED_RIGHT', 'BLEED_BOTTOM', 'BLEED_LEFT'}
    profile_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'resources/production/testing.yaml'
    publication = Path(sys.argv[2]) if len(sys.argv) > 2 else root / 'projects/output/demo/publication-1.pdf'
    full = ProductionProfileLoader().load_definition(profile_path)
    profile = replace(full, properties=tuple(p for p in full.properties if p.code in codes | {'MIXED_ORIENTATION_ALLOWED'}))
    assert codes <= {p.code for p in profile.properties}
    template = (root / 'web/templates/publication/index.html').read_text(encoding='utf-8')
    start = template.index("{% for finding in findings|sort(attribute='is_blocking', reverse=true) %}")
    end = template.index('{% endfor %}', start) + len('{% endfor %}')
    fragment = Environment(autoescape=True, undefined=StrictUndefined).from_string(template[start:end])
    checker = ProductionComplianceChecker()

    def check(label, path, policy, expected):
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        evidence = PdfArtifactInspector().inspect(path)
        result = checker.check(policy, evidence, artifact_sha256=digest)
        findings = {f.requirement_code: f for f in result.findings if f.requirement_code in codes}
        assert set(findings) == codes, findings
        records = []
        for code, status in expected.items():
            f = findings[code]
            assert f.status == status, (label, code, f.status, f.message)
            assert f.blocks_approval == (status != 'PASS')
            record = ProductionFindingHistoryRecord(1, 1, code, f.status, f.severity, f.blocks_approval, None, None, None, 'PREFLIGHT', None, f.message, 'now')
            html = fragment.render(findings=(record,))
            assert '>' + status.replace('_', ' ') + '</strong>' in html
            assert ('<strong>Blocking</strong>' in html) == f.blocks_approval
            records.append(record)
        evaluation = ProductionEvaluationHistoryRecord(1, 3, 'PASS', 'Test', '1', 'now', 'profile', None, tuple(records))
        readiness = assess_print_readiness(artifact_id=3, profile=policy, evaluation=evaluation, artifact_verified=True, evaluation_profile_verified=True, coverage_verified=True)
        statuses = set(expected.values())
        wanted = 'NOT_READY' if 'FAIL' in statuses else 'INCOMPLETE' if 'NOT_EVALUATED' in statuses else 'READY'
        assert readiness.status == wanted, (label, readiness)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
        print(f'[PASS] {label}: {wanted}')

    # Synthetic profile deliberately uses symmetric bleed and permits rotation.
    values = {'FINISHED_WIDTH': 100, 'FINISHED_HEIGHT': 150, 'MIXED_ORIENTATION_ALLOWED': True, **{c: 3 for c in codes if c.startswith('BLEED_')}}
    synthetic = replace(profile, properties=tuple(replace(p, value=values[p.code]) for p in profile.properties))
    assert any(p.code == 'MIXED_ORIENTATION_ALLOWED' for p in synthetic.properties)
    strict = replace(synthetic, properties=tuple(replace(p, value=False) if p.code == 'MIXED_ORIENTATION_ALLOWED' else p for p in synthetic.properties))
    passing = dict.fromkeys(codes, 'PASS')
    dimensions = {'FINISHED_WIDTH': 'FAIL', 'FINISHED_HEIGHT': 'FAIL'}
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'mixed.pdf'
        for mode in ('mixed', 'wrong_size', 'missing_bleed'):
            with pikepdf.Pdf.new() as pdf:
                for i in range(2):
                    w = 110 if i == 1 and mode == 'wrong_size' else 100
                    k = 72 / 25.4
                    page = pdf.add_blank_page(page_size=((w+6)*k, 156*k))
                    page.obj.TrimBox = pikepdf.Array([3*k, 3*k, (w+3)*k, 153*k])
                    if not (i == 1 and mode == 'missing_bleed'):
                        page.obj.BleedBox = pikepdf.Array([0, 0, (w+6)*k, 156*k])
                    page.obj.Rotate = 90 if i else 0
                pdf.save(path)
            if mode == 'mixed':
                check('Mixed orientation allowed', path, synthetic, passing)
                check('Mixed orientation prohibited', path, strict, {**passing, **dimensions})
            elif mode == 'wrong_size':
                check('Wrong page dimensions', path, synthetic, {**passing, **dimensions})
            else:
                check('Missing required bleed', path, synthetic, {**passing, **{c:'NOT_EVALUATED' for c in codes if c.startswith('BLEED_')}})
    check('Actual publication against YAML geometry requirements', publication, profile, passing)
    print('[PASS] PD-06E5-A3 geometry dashboard acceptance')


if __name__ == '__main__':
    main()
