#!/usr/bin/env python3
"""FB-M04-05B4A — Controlled Ghostscript TAC measurement experiment.

This is an exploratory verifier, NOT authoritative press-readiness evidence.
It does not populate Production TAC evidence or approve any artifact.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import CMYKColor
from reportlab.pdfgen import canvas


def _create_fixture(path: Path) -> None:
    pdf = canvas.Canvas(str(path), pagesize=(200, 200), pageCompression=0)
    for c, m, y, k in ((0.2, 0.3, 0.4, 0.5), (0.0, 0.0, 0.0, 0.0)):
        pdf.setFillColor(CMYKColor(c, m, y, k))
        pdf.rect(0, 0, 200, 200, stroke=0, fill=1)
        pdf.showPage()
    pdf.save()


def _pixel(path: Path) -> tuple[int, ...]:
    with Image.open(path) as image:
        assert image.size == (200, 200), (path, image.size)
        value = image.getpixel((100, 100))
        return (value,) if isinstance(value, int) else tuple(value)


def main() -> None:
    gs = shutil.which("gs")
    if gs is None:
        raise RuntimeError("Ghostscript is required for this experiment")

    with tempfile.TemporaryDirectory(prefix="fb-m04-05-tac-") as directory:
        work = Path(directory)
        pdf = work / "controlled-cmyk.pdf"
        _create_fixture(pdf)
        command = [
            gs, "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE",
            "-sDEVICE=tiffsep", "-r72",
            f"-sOutputFile={work / 'sep-%d.tif'}", str(pdf),
        ]
        subprocess.run(command, check=True, capture_output=True, text=True)

        expected = ((20, 30, 40, 50), (0, 0, 0, 0))
        for page, channels in enumerate(expected, start=1):
            combined = work / f"sep-{page}.tif"
            with Image.open(combined) as image:
                assert image.mode == "CMYK", image.mode
            sample = _pixel(combined)
            measured = tuple(value * 100 / 255 for value in sample)
            for actual, target in zip(measured, channels):
                assert abs(actual - target) <= 1.5, (page, measured, channels)
            total = sum(measured)
            assert abs(total - sum(channels)) <= 4, (page, total)

            for name, combined_value in zip(
                ("Cyan", "Magenta", "Yellow", "Black"), sample
            ):
                separation = work / f"sep-{page}({name}).tif"
                with Image.open(separation) as image:
                    assert image.mode == "L", (name, image.mode)
                grayscale_value = _pixel(separation)[0]
                assert abs(grayscale_value + combined_value - 255) <= 1, (
                    page, name, grayscale_value, combined_value
                )

            print(f"[PASS] Page {page}: observed TAC {total:.1f}% "
                  f"(expected {sum(channels)}%)")

    print("[PASS] M04-05B4A Ghostscript separation polarity and controlled TAC")
    print("[LIMITATION] Raster sampling, color management, spot colors, and "
          "artifact-wide completeness are not validated by this probe")


if __name__ == "__main__":
    main()
