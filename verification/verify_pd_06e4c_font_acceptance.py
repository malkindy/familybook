#!/usr/bin/env python3
"""Verify saved PDF font inventory through the production compliance checker."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import pikepdf
from pikepdf import Dictionary, Name, Array
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker


def main():
    profile = SimpleNamespace(properties=(SimpleNamespace(
        code='FONT_EMBEDDING_POLICY', value='ALL_FONTS_EMBEDDED'),))
    checker = ProductionComplianceChecker()
    cases = (
        ('Embedded font', 'embedded', False, 'PASS'),
        ('Unembedded font', 'missing', False, 'FAIL'),
        ('Composite nested font', 'nested', False, 'PASS'),
        ('Incomplete coverage', 'embedded', True, 'NOT_EVALUATED'),
        ('Failure precedence', 'missing', True, 'FAIL'),
        ('No font evidence', 'empty', False, 'NOT_EVALUATED'),
    )
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'font-acceptance.pdf'
        for label, mode, incomplete, expected in cases:
            with pikepdf.Pdf.new() as pdf:
                page = pdf.add_blank_page()
                resources = Dictionary()
                descriptor = Dictionary(FontFile2=pdf.make_stream(b'synthetic font program'))
                embedded = Dictionary(Type=Name('/Font'), Subtype=Name('/TrueType'),
                                      BaseFont=Name('/Embedded'), FontDescriptor=descriptor)
                missing = Dictionary(Type=Name('/Font'), Subtype=Name('/Type1'),
                                     BaseFont=Name('/Helvetica'))
                if mode in ('embedded', 'missing'):
                    resources.Font = Dictionary(F1=embedded if mode == 'embedded' else missing)
                elif mode == 'nested':
                    composite = Dictionary(Type=Name('/Font'), Subtype=Name('/Type0'),
                        BaseFont=Name('/Composite'), DescendantFonts=Array([
                            Dictionary(Subtype=Name('/CIDFontType2'), FontDescriptor=descriptor)]))
                    form = pdf.make_stream(b'')
                    form.Type = Name('/XObject')
                    form.Subtype = Name('/Form')
                    form.BBox = Array([0, 0, 10, 10])
                    form.Resources = Dictionary(Font=Dictionary(F1=composite))
                    resources.XObject = Dictionary(Fm=form)
                if incomplete:
                    resources.Font['/F2'] = Dictionary(Type=Name('/Font'), Subtype=Name('/Type3'))
                page.obj.Resources = resources
                pdf.save(path)
            inspection = PdfArtifactInspector().inspect(path)
            assert bool(inspection.font_inspection_issues) == incomplete, (label, inspection.font_inspection_issues)
            assert len(inspection.fonts) == int(mode != 'empty'), label
            result = checker.check(profile, inspection, artifact_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            finding = next(f for f in result.findings if f.requirement_code == 'FONT_EMBEDDING_POLICY')
            assert finding.status == expected, (label, finding.status, finding.message)
            assert finding.blocks_approval == (expected != 'PASS'), label
            print(f'[PASS] {label}: {expected}')
    print('[PASS] PD-06E4-C PDF-to-compliance acceptance')


if __name__ == '__main__':
    main()
