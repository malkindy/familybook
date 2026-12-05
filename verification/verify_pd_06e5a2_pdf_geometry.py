#!/usr/bin/env python3
"""Saved PDF geometry and structural compliance integration."""
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import hashlib
import pikepdf
from pikepdf import Array
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker


def inspect(path):
    evidence = PdfArtifactInspector().inspect(path)
    result = ProductionComplianceChecker().check(
        SimpleNamespace(properties=()), evidence,
        artifact_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    finding = next(f for f in result.findings
                   if f.requirement_code == 'PDF_PAGE_BOX_RELATIONSHIPS')
    return evidence, finding


def main():
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'geometry.pdf'
        for mode in ('valid', 'absent', 'malformed', 'outside', 'missing_trim'):
            with pikepdf.Pdf.new() as pdf:
                page = pdf.add_blank_page(page_size=(120, 240))
                page.obj.UserUnit = 2
                page.obj.Parent.Rotate = 90
                if '/Rotate' in page.obj:
                    del page.obj['/Rotate']
                if mode != 'missing_trim':
                    page.obj.TrimBox = Array([10, 20, 110, 220])
                if mode in ('valid', 'outside'):
                    page.obj.BleedBox = Array([9, 18, 113 if mode == 'valid' else 130, 224])
                elif mode == 'malformed':
                    page.obj.BleedBox = Array([0, 0, 0, 10])
                pdf.save(path, min_version='1.6')
            evidence, finding = inspect(path)
            expected = {'valid':'PASS', 'absent':'PASS', 'malformed':'NOT_EVALUATED',
                        'outside':'FAIL', 'missing_trim':'NOT_EVALUATED'}[mode]
            assert evidence.media_boxes == ((0, -240, 480, 0),), evidence.media_boxes
            if mode != 'missing_trim':
                assert evidence.trim_boxes == ((40, -220, 440, -20),), evidence.trim_boxes
            assert finding.status == expected, (mode, finding.status, finding.message)
            assert finding.blocks_approval == (expected != 'PASS')
            assert bool(evidence.page_geometry_issues) == (mode == 'malformed')
            print(f'[PASS] {mode}: {expected}')
    publication = Path(__file__).resolve().parents[1] / 'projects/output/demo/publication-1.pdf'
    evidence, finding = inspect(publication)
    assert len(evidence.trim_boxes) == evidence.page_count
    assert finding.status == 'PASS', finding.message
    print('[PASS] Actual publication page box relationships')
    print('[PASS] PD-06E5-A2 PDF geometry integration')


if __name__ == '__main__':
    main()
