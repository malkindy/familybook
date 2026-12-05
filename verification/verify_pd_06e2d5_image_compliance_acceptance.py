#!/usr/bin/env python3
"""Verify minimum image DPI decisions using actual saved PDF fixtures."""
import hashlib
import tempfile
from pathlib import Path
from types import SimpleNamespace

import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker


def main():
    profile = SimpleNamespace(properties=(SimpleNamespace(
        code='MINIMUM_IMAGE_DPI', value=300),))
    checker = ProductionComplianceChecker()

    def finding(inspection, digest):
        result = checker.check(profile, inspection, artifact_sha256=digest)
        return next(f for f in result.findings
                    if f.requirement_code == 'MINIMUM_IMAGE_DPI')

    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'acceptance.pdf'
        cases = (
            ('Blank pages', None, False, True, 'PASS'),
            ('Image above threshold', 36, False, True, 'PASS'),
            ('Image at threshold', 72, False, True, 'PASS'),
            ('Image below threshold', 144, False, True, 'FAIL'),
            ('Low DPI with incomplete coverage', 144, True, False, 'FAIL'),
            ('Compliant image with incomplete coverage', 72, True, False, 'NOT_EVALUATED'),
            ('No measured images with incomplete coverage', None, True, False, 'NOT_EVALUATED'),
        )
        for label, size, incomplete, complete, expected in cases:
            with pikepdf.Pdf.new() as pdf:
                first = pdf.add_blank_page()
                second = pdf.add_blank_page()
                if size is not None:
                    image = pdf.make_stream(bytes(300 * 300))
                    for key, value in pikepdf.Dictionary(
                        Type=pikepdf.Name('/XObject'),
                        Subtype=pikepdf.Name('/Image'), Width=300, Height=300,
                        ColorSpace=pikepdf.Name('/DeviceGray'), BitsPerComponent=8,
                    ).items():
                        image[key] = value
                    first.obj['/Resources'] = pikepdf.Dictionary(
                        XObject=pikepdf.Dictionary(Im=image))
                    first.obj['/Contents'] = pdf.make_stream(
                        f'q {size} 0 0 {size} 0 0 cm /Im Do Q'.encode('ascii'))
                if incomplete:
                    second.obj['/Contents'] = pdf.make_stream(b'Q')
                pdf.save(path)
            inspection = PdfArtifactInspector().inspect(path)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            assert inspection.image_artifact_sha256 == digest, label
            assert inspection.image_coverage_complete == complete, label
            assert bool(inspection.image_inspection_issues) == incomplete, label
            assert len(inspection.images) == int(size is not None), label
            if size is not None:
                image = inspection.images[0]
                assert image.page_number == 1, label
                assert image.effective_dpi_x == image.effective_dpi_y == 300 * 72 / size, label
            decision = finding(inspection, digest)
            assert decision.status == expected, (label, decision.status, decision.message)
            print(f'[PASS] {label}: {expected}')
            for invalid_digest in (None, '0' * 64):
                assert finding(inspection, invalid_digest).status == 'NOT_EVALUATED', label
        print('[PASS] Missing and mismatched digest rejected for every scenario')
    print('PD-06E2D5 image compliance acceptance verification: PASS')


if __name__ == '__main__':
    main()
