#!/usr/bin/env python3
"""PDF-to-ICC compliance acceptance; publication is inspected read-only."""
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import hashlib
import struct
import sys
import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.compliance_checker import ProductionComplianceChecker


def main():
    inspector = PdfArtifactInspector()
    checker = ProductionComplianceChecker()
    data = bytearray(152)
    struct.pack_into('>I', data, 0, len(data))
    data[8] = 4
    data[12:24] = b'prtrCMYKLab '
    data[36:40] = b'acsp'
    struct.pack_into('>I4sII', data, 128, 1, b'desc', 144, 8)
    checksum = hashlib.sha256(data).hexdigest()

    def read(path):
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        evidence = inspector.inspect(path)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
        return evidence, digest

    def check(label, evidence, digest, expected, required=None):
        properties = () if required is None else (SimpleNamespace(code='ICC_PROFILE_CHECKSUM', value=required),)
        result = checker.check(SimpleNamespace(properties=properties), evidence, artifact_sha256=digest)
        findings = {f.requirement_code: f for f in result.findings}
        codes = ('PDF_OUTPUT_INTENT', 'PDF_EMBEDDED_ICC', 'ICC_PROFILE_CHECKSUM')
        for code, status in zip(codes, expected):
            finding = findings[code]
            assert finding.status == status, (label, code, finding.status, status, finding.message)
            assert finding.blocks_approval == (status != 'PASS'), (label, code)
        print('[PASS]', label, ':', ', '.join(f'{c}={s}' for c, s in zip(codes, expected)))

    cases = (
        ('Valid envelope', 'valid', ('PASS', 'PASS', 'PASS')),
        ('Missing output intent', 'absent', ('FAIL', 'FAIL', 'NOT_EVALUATED')),
        ('Missing ICC', 'no_icc', ('PASS', 'FAIL', 'NOT_EVALUATED')),
        ('Malformed ICC', 'bad', ('PASS', 'FAIL')),
        ('Component mismatch', 'components', ('PASS', 'FAIL')),
        ('Ambiguous PDF/X intents', 'ambiguous', ('NOT_EVALUATED', 'NOT_EVALUATED', 'NOT_EVALUATED')),
        ('Malformed intent array', 'malformed', ('NOT_EVALUATED', 'NOT_EVALUATED', 'NOT_EVALUATED')),
    )
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'icc.pdf'
        for label, mode, expected in cases:
            with pikepdf.Pdf.new() as pdf:
                pdf.add_blank_page()
                intent = pikepdf.Dictionary(S=pikepdf.Name('/GTS_PDFX'), OutputConditionIdentifier=pikepdf.String('Test'))
                if mode != 'no_icc':
                    payload = bytes(data) if mode != 'bad' else bytes(data[:128])
                    stream = pdf.make_stream(payload)
                    stream.N = 3 if mode == 'components' else 4
                    intent.DestOutputProfile = stream
                if mode == 'malformed':
                    pdf.Root.OutputIntents = pikepdf.Dictionary()
                elif mode != 'absent':
                    pdf.Root.OutputIntents = pikepdf.Array([intent, intent] if mode == 'ambiguous' else [intent])
                pdf.save(path)
            evidence, digest = read(path)
            check(label, evidence, digest, expected, checksum if len(expected) == 3 else None)
            if mode == 'valid':
                assert evidence.embedded_icc_sha256 == checksum
                check('Checksum mismatch', evidence, digest, ('PASS', 'PASS', 'FAIL'), '0' * 64)
                check('Missing ICC validation', replace(evidence, icc_validation_issues=None), digest, ('PASS', 'NOT_EVALUATED'))
                check('Missing intent coverage', replace(evidence, output_intent_inspection_issues=None), digest, ('NOT_EVALUATED', 'NOT_EVALUATED', 'NOT_EVALUATED'), checksum)
                check('Failure precedence', replace(evidence, output_intent_inspection_issues=('Injected gap',), icc_validation_issues=('Injected invalid ICC',)), digest, ('NOT_EVALUATED', 'FAIL'))

    publication = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'projects/output/demo/publication-1.pdf'
    evidence, digest = read(publication)
    print('Publication PDF/X intent count:', evidence.pdfx_output_intent_count)
    print('Publication output condition:', evidence.output_condition_identifier)
    print('Publication intent issues:', evidence.output_intent_inspection_issues)
    print('Publication ICC validation issues:', evidence.icc_validation_issues)
    print('Publication ICC SHA-256:', evidence.embedded_icc_sha256)
    assert evidence.embedded_icc_sha256, 'Publication ICC checksum unavailable'
    check('Actual publication', evidence, digest, ('PASS', 'PASS', 'PASS'), evidence.embedded_icc_sha256)
    print('[PASS] PD-06E5-D3 PDF-to-ICC-compliance acceptance')


if __name__ == '__main__':
    main()
