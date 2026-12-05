#!/usr/bin/env python3
"""FB-M04-04B4: exact PDF identity and conservative coverage evidence."""
import hashlib
import tempfile
from pathlib import Path

import pikepdf
from familybook.production.artifact_inspection import WhiteOverprintEvidence
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector
from familybook.production.white_overprint_safety import evaluate_white_overprint_safety


def main():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "probe.pdf"
        with pikepdf.Pdf.new() as pdf:
            page = pdf.add_blank_page()
            page.obj["/Contents"] = pdf.make_stream(b"0 0 0 0 k 10 10 30 30 re f")
            pdf.save(path)
        result = PdfArtifactInspector().inspect(path)
        evidence = result.white_overprint_evidence
        assert isinstance(evidence, WhiteOverprintEvidence)
        assert evidence.artifact_sha256 == hashlib.sha256(path.read_bytes()).hexdigest()
        assert len(evidence.observations) == 1
        assert evidence.observations[0].white_ink is True
        assert evidence.observations[0].paints is None
        assert evidence.artifact_coverage_complete is False
        assert evidence.unsupported_features
        assert evaluate_white_overprint_safety(
            evidence.observations, artifact_bound=True,
            artifact_coverage_complete=evidence.artifact_coverage_complete,
        )[0] == "NOT_EVALUATED"
        assert evaluate_white_overprint_safety(
            evidence.observations, artifact_bound=False,
        )[0] == "NOT_EVALUATED"
    print("[PASS] M04-04B4 PDF identity and conservative coverage")


if __name__ == "__main__":
    main()
