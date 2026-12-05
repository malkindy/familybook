#!/usr/bin/env python3

"""
FB-10200 — PDF Transparency Inspection Verification

Generate controlled Prince PDF/X-4 artifacts containing
known live-transparency constructs, then verify that the
Family Book PDF artifact inspector detects them.
"""

import subprocess
import tempfile
from pathlib import Path

from familybook.production.pdf_artifact_inspector import (
    PdfArtifactInspector,
)


CSS_ALPHA_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>CSS Alpha Transparency Probe</title>
<style>
@page {
    size: A4;
    margin: 20mm;
}
.alpha-box {
    width: 80mm;
    height: 40mm;
    background: rgb(255 0 0 / 0.5);
}
</style>
</head>
<body>
<div class="alpha-box"></div>
</body>
</html>
"""


SVG_SOFT_MASK_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>SVG Soft Mask Transparency Probe</title>
<style>
@page {
    size: A4;
    margin: 20mm;
}
</style>
</head>
<body>
<svg
    xmlns="http://www.w3.org/2000/svg"
    width="300"
    height="160"
    viewBox="0 0 300 160"
>
    <defs>
        <linearGradient
            id="fade"
            x1="0"
            x2="1"
        >
            <stop
                offset="0"
                stop-color="white"
            />
            <stop
                offset="1"
                stop-color="black"
            />
        </linearGradient>

        <mask id="soft-mask">
            <rect
                width="300"
                height="160"
                fill="url(#fade)"
            />
        </mask>
    </defs>

    <rect
        width="300"
        height="160"
        fill="red"
        mask="url(#soft-mask)"
    />
</svg>
</body>
</html>
"""


def generate_probe(
    html: str,
    html_path: Path,
    pdf_path: Path,
):

    html_path.write_text(
        html,
        encoding="utf-8",
    )

    result = subprocess.run(
        (
            "prince",
            "--pdf-profile=PDF/X-4",
            (
                "--pdf-output-intent="
                "resources/production/icc/"
                "PSOcoated_v3.icc"
            ),
            "--fail-pdf-profile-error",
            str(html_path),
            "-o",
            str(pdf_path),
        ),
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(
            "Prince transparency probe generation "
            "failed:\n"
            f"{result.stderr}"
        )


def main():

    print("=" * 70)
    print(
        "FB-10200 — PDF Transparency "
        "Inspection Verification"
    )
    print("=" * 70)

    inspector = PdfArtifactInspector()

    with tempfile.TemporaryDirectory() as directory:

        directory = Path(directory)

        probes = (
            (
                "CSS alpha transparency",
                CSS_ALPHA_HTML,
                directory / "alpha.html",
                directory / "alpha.pdf",
            ),
            (
                "SVG soft-mask transparency",
                SVG_SOFT_MASK_HTML,
                directory / "smask.html",
                directory / "smask.pdf",
            ),
        )

        for (
            label,
            html,
            html_path,
            pdf_path,
        ) in probes:

            generate_probe(
                html,
                html_path,
                pdf_path,
            )

            inspection = inspector.inspect(
                pdf_path
            )

            print(
                f"{label:<28}: "
                f"{inspection.live_transparency_count}"
            )

            assert (
                inspection.live_transparency_count
                > 0
            )

    print()
    print(
        "[PASS] PDF Transparency Inspection"
    )


if __name__ == "__main__":
    main()