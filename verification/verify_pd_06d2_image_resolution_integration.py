#!/usr/bin/env python3
"""Verify nested image placement and conservative compliance decisions."""
import hashlib
import tempfile
from pathlib import Path
from dataclasses import replace
from types import SimpleNamespace

import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker


def main():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'images.pdf'
        with pikepdf.Pdf.new() as pdf:
            page = pdf.add_blank_page()
            image = pdf.make_stream(bytes(300 * 300))
            for key, value in pikepdf.Dictionary(Type=pikepdf.Name('/XObject'),
                Subtype=pikepdf.Name('/Image'), Width=300, Height=300,
                ColorSpace=pikepdf.Name('/DeviceGray'), BitsPerComponent=8).items():
                image[key] = value
            form = pdf.make_stream(b'72 0 0 72 0 0 cm /Im Do')
            form['/Subtype'] = pikepdf.Name('/Form')
            form['/BBox'] = pikepdf.Array([0, 0, 72, 72])
            form['/Resources'] = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Im=image))
            page.obj['/Resources'] = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Fm=form))
            page.obj['/Contents'] = pdf.make_stream(b'/Fm Do q 2 0 0 2 0 0 cm /Fm Do Q')
            pdf.save(path)
        inspection = PdfArtifactInspector().inspect(path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert inspection.image_artifact_sha256 == digest
        assert len(inspection.images) == 2
        assert [i.effective_dpi_x for i in inspection.images] == [300, 150]
        assert inspection.images[1].page_number == 1
        assert inspection.images[1].resource_path == ('page', '/Fm', '/Im')
        print('[PASS] Bound nested and repeated image placements')
        profile = SimpleNamespace(properties=(SimpleNamespace(code='MINIMUM_IMAGE_DPI', value=300),))
        def finding(evidence, sha=digest):
            result = ProductionComplianceChecker().check(profile, evidence, artifact_sha256=sha)
            return next(f for f in result.findings if f.requirement_code == 'MINIMUM_IMAGE_DPI')
        fail = finding(inspection)
        assert fail.status == 'FAIL' and 'page 1' in fail.message and '150.00' in fail.message
        print('[PASS] Low DPI failure with placement diagnostics')
        assert finding(inspection, 'b' * 64).status == 'NOT_EVALUATED'
        print('[PASS] Mismatched digest rejected')
        for images in ((), inspection.images[:1]):
            partial = replace(inspection, images=images, image_coverage_complete=False)
            assert finding(partial).status == 'NOT_EVALUATED'
            complete = replace(partial, image_coverage_complete=True, image_inspection_issues=())
            assert finding(complete).status == 'PASS'
        print('[PASS] Incomplete coverage blocks PASS; synthetic complete evidence permits PASS')
    print('PD-06D2 image resolution integration verification: PASS')


if __name__ == '__main__':
    main()
