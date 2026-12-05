"""Exploratory Ghostscript TAC raster observations; never authoritative evidence."""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from familybook.production.artifact_inspection import TotalInkCoverageEvidence


def observe_tac(pdf_path: Path, *, limit_percent: float, resolution_dpi: int = 72) -> TotalInkCoverageEvidence:
    """Sample all raster pixels in Ghostscript's process-CMYK composite.

    This is a diagnostic observation, not validated final-output TAC. In
    particular, spot inks, output ICC conditions, and spatial error bounds
    remain unverified, so authority and coverage are always false.
    """
    from PIL import Image

    if not isinstance(resolution_dpi, int) or isinstance(resolution_dpi, bool) or not 36 <= resolution_dpi <= 600:
        raise ValueError("resolution_dpi must be an integer between 36 and 600")
    if not isinstance(limit_percent, (int, float)) or isinstance(limit_percent, bool) or not 0 <= limit_percent <= 400:
        raise ValueError("limit_percent must be between 0 and 400")
    gs = shutil.which("gs")
    if not gs:
        raise RuntimeError("Ghostscript executable is unavailable")
    pdf_path = Path(pdf_path)
    original = pdf_path.read_bytes()
    digest = hashlib.sha256(original).hexdigest()
    version = subprocess.run([gs, "--version"], check=True, capture_output=True, text=True, timeout=15).stdout.strip()
    maximum = -1.0
    worst_page = None
    worst_location = None
    with tempfile.TemporaryDirectory(prefix="fb-tac-observation-") as temp:
        root = Path(temp)
        input_pdf = root / "artifact.pdf"
        input_pdf.write_bytes(original)
        subprocess.run([
            gs, "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE",
            "-sDEVICE=tiffsep", f"-r{resolution_dpi}",
            f"-sOutputFile={root / 'separation-%d.tif'}", str(input_pdf),
        ], check=True, capture_output=True, text=True, timeout=300)
        page = 1
        while (root / f"separation-{page}.tif").exists():
            with Image.open(root / f"separation-{page}.tif") as image:
                if image.mode != "CMYK":
                    raise ValueError("Unexpected separation composite format")
                width = image.width
                for index, pixel in enumerate(image.getdata()):
                    value = sum(pixel) * 100.0 / 255.0
                    if value > maximum:
                        maximum = value
                        worst_page = page
                        worst_location = (float(index % width), float(index // width))
            page += 1
        if page == 1:
            raise ValueError("Ghostscript produced no CMYK page images")
    return TotalInkCoverageEvidence(
        artifact_sha256=digest,
        source="Ghostscript tiffsep diagnostic raster observation",
        tool_version=version,
        configuration=f"tiffsep; {resolution_dpi} dpi; default Ghostscript color configuration",
        output_condition="UNVALIDATED",
        created_at=datetime.now(timezone.utc).isoformat(),
        limit_percent=float(limit_percent),
        observed_max_percent=maximum,
        uncertainty_percent=None,
        worst_page=worst_page,
        worst_location=worst_location,
        measurement_precision_percent=None,
        coverage_complete=False,
        authoritative=False,
        unsupported_features=(
            "output ICC profile and color management unvalidated",
            "spot colorants and overprints unvalidated",
            "raster sampling and spatial error unbounded",
            "production output condition not qualified",
        ),
        evidence_integrity_reference=None,
    )
