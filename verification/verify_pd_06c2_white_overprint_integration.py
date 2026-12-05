#!/usr/bin/env python3
"""Exercise the actual PDF inspector with nested candidate evidence."""
import hashlib
import tempfile
from pathlib import Path

import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.white_overprint_safety import evaluate_white_overprint_safety


def main():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'nested.pdf'
        with pikepdf.Pdf.new() as pdf:
            page = pdf.add_blank_page()
            form = pdf.make_stream(b'0 0 0 0 K 10 10 30 30 re S')
            form['/Subtype'] = pikepdf.Name('/Form')
            form['/BBox'] = pikepdf.Array([0, 0, 100, 100])
            page.obj['/Resources'] = pikepdf.Dictionary(
                XObject=pikepdf.Dictionary(Fm=form),
                ExtGState=pikepdf.Dictionary(GS=pikepdf.Dictionary(OP=True)),
            )
            page.obj['/Contents'] = pdf.make_stream(b'/GS gs /Fm Do')
            pdf.save(path)
        result = PdfArtifactInspector().inspect(path)
        evidence = result.white_overprint_evidence
        assert evidence.artifact_sha256 == hashlib.sha256(path.read_bytes()).hexdigest()
        print('[PASS] Exact PDF digest')
        assert len(evidence.observations) == 1
        item = evidence.observations[0]
        assert item.stroking and item.overprint and item.white_ink is True
        assert item.page_number == 1 and item.operation == 'S'
        print('[PASS] Nested stroke candidate and inherited overprint')
        assert item.paints is None and item.exception_verified is None
        assert not evidence.artifact_coverage_complete and evidence.unsupported_features
        assert evaluate_white_overprint_safety(
            evidence.observations, artifact_bound=True,
            artifact_coverage_complete=evidence.artifact_coverage_complete,
        )[0] == 'NOT_EVALUATED'
        print('[PASS] Candidate does not establish PASS or FAIL')
        assert evaluate_white_overprint_safety(
            evidence.observations, artifact_bound=False,
        )[0] == 'NOT_EVALUATED'
        print('[PASS] Unbound evidence rejected')
    print('PD-06C2 integration verification: PASS')


if __name__ == '__main__':
    main()
