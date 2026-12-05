#!/usr/bin/env python3

"""
FB-10200 — PDF Overprint Inspection Verification

Generate a controlled Prince PDF/X-4 artifact containing
ordinary and explicit-overprint colors, then inspect the
resulting PDF graphics-state dictionaries to determine
the overprint evidence emitted by Prince.
"""

import subprocess
import tempfile
from pathlib import Path

import pikepdf

from familybook.production.pdf_artifact_inspector import (
    PdfArtifactInspector,
)


OVERPRINT_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>PDF Overprint Probe</title>
<style>
@page {
    size: A4;
    margin: 20mm;
}

.probe {
    font-size: 24pt;
    margin-bottom: 12mm;
}

.normal-black {
    color: device-cmyk(0 0 0 1);
}

.overprint-black {
    color: prince-overprint(
        device-cmyk(0 0 0 1)
    );
}

.overprint-white {
    color: prince-overprint(
        device-cmyk(0 0 0 0)
    );
}

.normal-border {
    border: 3pt solid device-cmyk(0 0 0 1);
    padding: 6mm;
}

.overprint-border {
    border: 3pt solid prince-overprint(
        device-cmyk(0 0 0 1)
    );
    padding: 6mm;
}
</style>
</head>
<body>

<div class="probe normal-black">
    NORMAL BLACK
</div>

<div class="probe overprint-black">
    OVERPRINT BLACK
</div>

<div class="probe overprint-white">
    OVERPRINT WHITE
</div>

<div class="probe normal-black">
    NORMAL BLACK AFTER OVERPRINT
</div>

<div class="probe normal-border">
    NORMAL STROKE
</div>

<div class="probe overprint-border">
    OVERPRINT STROKE
</div>

</body>
</html>
"""


def generate_probe(
    html_path: Path,
    pdf_path: Path,
):

    html_path.write_text(
        OVERPRINT_HTML,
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
            "Prince overprint probe generation "
            "failed:\n"
            f"{result.stderr}"
        )


def inspect_extgstate(
    pdf_path: Path,
):

    with pikepdf.open(pdf_path) as pdf:

        print()
        print("Extended Graphics States")
        print("-" * 70)

        found = False

        for page_number, page in enumerate(
            pdf.pages,
            start=1,
        ):

            resources = page.obj.get(
                "/Resources",
                {},
            )

            ext_gstates = resources.get(
                "/ExtGState",
                {},
            )

            for name, state in (
                ext_gstates.items()
            ):

                op_stroke = state.get(
                    "/OP",
                    None,
                )

                op_fill = state.get(
                    "/op",
                    None,
                )

                overprint_mode = state.get(
                    "/OPM",
                    None,
                )

                if (
                    op_stroke is not None
                    or op_fill is not None
                    or overprint_mode is not None
                ):
                    found = True

                    print(
                        f"Page {page_number} "
                        f"{name}: "
                        f"OP={op_stroke!r}, "
                        f"op={op_fill!r}, "
                        f"OPM={overprint_mode!r}"
                    )

        return found


def inspect_overprint_states(
    pdf_path: Path,
):

    with pikepdf.open(pdf_path) as pdf:

        resources = pdf.pages[0].obj[
            "/Resources"
        ]

        ext_gstates = resources[
            "/ExtGState"
        ]

        return [
            (
                state.get("/OP", None),
                state.get("/op", None),
                state.get("/OPM", None),
            )
            for state in ext_gstates.values()
        ]


def main():

    print("=" * 70)
    print(
        "FB-10200 — PDF Overprint "
        "Inspection Verification"
    )
    print("=" * 70)

    with tempfile.TemporaryDirectory() as directory:

        directory = Path(directory)

        html_path = (
            directory /
            "overprint.html"
        )

        pdf_path = (
            directory /
            "overprint.pdf"
        )

        generate_probe(
            html_path,
            pdf_path,
        )

        found = inspect_extgstate(
            pdf_path
        )

        inspection = PdfArtifactInspector().inspect(
            pdf_path
        )

        overprint_evidence = (
            inspection.overprint_evidence
        )

        print()
        print("Overprint Painting Evidence")
        print("-" * 70)

        for evidence in overprint_evidence:
            print(
                evidence
            )

        normal_black = [
            evidence
            for evidence in overprint_evidence
            if (
                evidence.overprint is False
                and evidence.color_components
                == (0.0, 0.0, 0.0, 1.0)
            )
        ]

        overprint_black = [
            evidence
            for evidence in overprint_evidence
            if (
                evidence.overprint is True
                and evidence.overprint_mode == 1
                and evidence.color_components
                == (0.0, 0.0, 0.0, 1.0)
            )
        ]

        overprint_white = [
            evidence
            for evidence in overprint_evidence
            if (
                evidence.overprint is True
                and evidence.overprint_mode == 1
                and evidence.color_components
                == (0.0, 0.0, 0.0, 0.0)
            )
        ]

        normal_filled_path = [
            evidence
            for evidence in overprint_evidence
            if (
                evidence.operation in (
                    "f",
                    "f*",
                )
                and evidence.overprint is False
                and evidence.color_components
                == (0.0, 0.0, 0.0, 1.0)
            )
        ]

        overprint_filled_path = [
            evidence
            for evidence in overprint_evidence
            if (
                evidence.operation in (
                    "f",
                    "f*",
                )
                and evidence.overprint is True
                and evidence.overprint_mode == 1
                and evidence.color_components
                == (0.0, 0.0, 0.0, 1.0)
            )
        ]


        assert normal_black, (
            "Normal black painting evidence was not detected."
        )

        assert overprint_black, (
            "Overprinting black painting evidence was not detected."
        )

        assert overprint_white, (
            "Overprinting white painting evidence was not detected."
        )

        assert normal_filled_path, (
            "Normal filled-path painting evidence "
            "was not detected."
        )

        assert overprint_filled_path, (
            "Overprinting filled-path painting evidence "
            "was not detected."
        )

        assert found, (
            "Prince generated no observable "
            "overprint graphics-state evidence."
        )

        states = inspect_overprint_states(
            pdf_path
        )

        assert any(
            op_fill is True
            for _, op_fill, _ in states
        ), (
            "Prince did not emit /op true "
            "for explicit overprint."
        )

        assert any(
            opm == 1
            for _, _, opm in states
        ), (
            "Prince did not emit /OPM 1 "
            "for explicit overprint."
        )

        assert any(
            op_fill is False
            for _, op_fill, _ in states
        ), (
            "Prince did not emit /op false "
            "when returning to normal painting."
        )

    print()
    print(
        "[PASS] Prince emitted observable "
        "PDF overprint graphics-state evidence"
    )


if __name__ == "__main__":
    main()