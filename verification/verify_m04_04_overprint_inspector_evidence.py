#!/usr/bin/env python3
"""FB-M04-04B2: conservative inspector evidence, no false PASS claims."""

import pikepdf
from familybook.production.pdf_artifact_inspector import PdfArtifactInspector


def main():
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page()
        page.obj["/Contents"] = pdf.make_stream(
            b"0 0 0 0 k 10 10 30 30 re f "
            b"0 0 0 1 k 50 10 30 30 re f "
            b"1 0 0 rg 90 10 30 30 re f "
        )
        evidence = PdfArtifactInspector._inspect_page_overprint(page, 1)
        assert len(evidence) == 3
        assert evidence[0].white_ink is True
        assert evidence[1].white_ink is False
        # Unsupported DeviceRGB cannot inherit the preceding CMYK verdict.
        # Until RGB handling is implemented, any such verdict is incomplete.
        assert evidence[2].operation_coverage_complete is False
        assert all(item.paints is None for item in evidence)
        assert all(item.operation_coverage_complete is False for item in evidence)
    print("[PASS] M04-04B2 conservative inspector evidence")


if __name__ == "__main__":
    main()
