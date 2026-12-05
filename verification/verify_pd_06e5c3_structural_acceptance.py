#!/usr/bin/env python3
"""Saved PDF structural acceptance; actual publication is read-only."""
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import hashlib
import sys
import pikepdf
from pikepdf import Dictionary, Array, Name, String
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker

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
    inspector = PdfArtifactInspector()
    checker = ProductionComplianceChecker()
    profile = SimpleNamespace(properties=())

    def check(label, inspection, digest, expected):
        result = checker.check(profile, inspection, artifact_sha256=digest)
        findings = {f.requirement_code: f for f in result.findings}
        for code, status in expected.items():
            finding = findings[code]
            assert finding.status == status, (label, code, finding.status, finding.message)
            assert finding.blocks_approval == (status != 'PASS'), (label, code)
        print(f'[PASS] {label}: ' + ', '.join(f'{k}={v}' for k, v in expected.items()))

    def read(path):
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        inspection = inspector.inspect(path)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
        return inspection, digest

    with TemporaryDirectory() as directory:
        path = Path(directory) / 'structural.pdf'
        for target in (None, *FIELDS):
            with pikepdf.Pdf.new() as pdf:
                page = pdf.add_blank_page()
                if target == 'PDF_EMBEDDED_FILES':
                    page.obj.AF = Array([Dictionary(Type=Name('/Filespec'), EF=Dictionary())])
                elif target == 'PDF_JAVASCRIPT':
                    pdf.Root.Names = Dictionary(JavaScript=Dictionary(Names=Array([String('test'), Dictionary(S=Name('/JavaScript'), JS=String(''))])))
                elif target == 'PDF_DOCUMENT_ACTIONS':
                    page.obj.AA = Dictionary(O=Dictionary(S=Name('/Named'), N=Name('/NextPage')))
                elif target in ('PDF_TRANSFER_FUNCTIONS', 'PDF_ALTERNATE_IMAGES'):
                    form = pdf.make_stream(b'')
                    form.Type = Name('/XObject')
                    form.Subtype = Name('/Form')
                    form.BBox = Array([0, 0, 10, 10])
                    form.Resources = Dictionary()
                    if target == 'PDF_TRANSFER_FUNCTIONS':
                        form.Resources.ExtGState = Dictionary(GS=Dictionary(TR2=Name('/Default')))
                    else:
                        im = pdf.make_stream(b'\x00')
                        im.Type = Name('/XObject')
                        im.Subtype = Name('/Image')
                        im.Width = im.Height = 1
                        im.ColorSpace = Name('/DeviceGray')
                        im.BitsPerComponent = 8
                        im.Alternates = Array()
                        form.Resources.XObject = Dictionary(Im=im)
                    page.obj.Resources = Dictionary(XObject=Dictionary(Fm=form))
                elif target == 'PDF_MULTIMEDIA':
                    page.obj.Annots = Array([Dictionary(Type=Name('/Annot'), Subtype=Name('/RichMedia'), Rect=Array([0, 0, 10, 10]))])
                pdf.save(path)
            inspection, digest = read(path)
            assert inspection.structural_inspection_issues == (), inspection.structural_inspection_issues
            expected = {code: 'FAIL' if code == target else 'PASS' for code in FIELDS}
            check(target or 'Clean PDF', inspection, digest, expected)
            incomplete = {code: 'FAIL' if code == target else 'NOT_EVALUATED' for code in FIELDS}
            check('Injected incomplete coverage: ' + str(target), replace(inspection, structural_inspection_issues=('Injected coverage gap',)), digest, incomplete)
            if target is None:
                check('Missing coverage evidence', replace(inspection, structural_inspection_issues=None), digest, incomplete)
                for code, fields in FIELDS.items():
                    check('Missing property: ' + code, replace(inspection, **{fields[0]: None}), digest, {code: 'NOT_EVALUATED'})

    root = Path(__file__).resolve().parents[1]
    publication = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'projects/output/demo/publication-1.pdf'
    inspection, digest = read(publication)
    print('Publication structural coverage issues:', inspection.structural_inspection_issues)
    expected = {}
    for code, fields in FIELDS.items():
        values = [getattr(inspection, field) for field in fields]
        print(code, values)
        expected[code] = ('FAIL' if any(v is True or (type(v) is int and v > 0) for v in values) else
                          'NOT_EVALUATED' if inspection.structural_inspection_issues != () or any(v is None for v in values) else 'PASS')
    check('Actual publication policy consistency', inspection, digest, expected)
    print('[PASS] PD-06E5-C3 PDF-to-structural-compliance acceptance')


if __name__ == '__main__':
    main()
