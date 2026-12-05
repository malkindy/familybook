#!/usr/bin/env python3
"""M04-05B4C: diagnostic TAC adapter must never grant approval."""
from __future__ import annotations

import hashlib
import tempfile
from pathlib import Path

from reportlab.lib.colors import CMYKColor
from reportlab.pdfgen import canvas

from familybook.production.ghostscript_tac_adapter import observe_tac
from familybook.production.total_ink_coverage import evaluate_total_ink_coverage


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "fixture.pdf"
        pdf = canvas.Canvas(str(path), pagesize=(200, 200))
        pdf.setFillColor(CMYKColor(0.2, 0.3, 0.4, 0.5))
        pdf.rect(0, 0, 200, 200, stroke=0, fill=1)
        pdf.showPage()
        pdf.save()
        observation = observe_tac(path, limit_percent=120)
        assert observation.artifact_sha256 == hashlib.sha256(path.read_bytes()).hexdigest()
        assert observation.worst_page == 1
        assert 135 <= observation.observed_max_percent <= 145
        assert observation.authoritative is False
        assert observation.coverage_complete is False
        assert observation.uncertainty_percent is None
        assert observation.unsupported_features
        status, _ = evaluate_total_ink_coverage(
            observation, artifact_sha256=observation.artifact_sha256,
            configured_limit_percent=120,
        )
        assert status == "NOT_EVALUATED", status
        print("[PASS] M04-05B4C diagnostic TAC observation remains non-authoritative")


if __name__ == "__main__":
    main()
