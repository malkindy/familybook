#!/usr/bin/env python3

"""
FB-10200 — PDF Artifact Inspector Verification
"""

from pathlib import Path
import sys

import pikepdf

import hashlib

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT / "src"),
)


from familybook.production.pdf_artifact_inspector import (
    PdfArtifactInspector,
)


PDF_PATH = (
    PROJECT_ROOT
    / "projects"
    / "output"
    / "demo"
    / "publication-1.pdf"
)

def verify_inherited_page_boxes():

    path = Path(
        "/tmp/familybook-inherited-page-boxes.pdf"
    )

    pdf = pikepdf.Pdf.new()

    page = pdf.add_blank_page(
        page_size=(612, 792)
    )

    parent = page.obj.get(
        "/Parent"
    )

    del page.obj["/MediaBox"]

    parent["/MediaBox"] = pikepdf.Array(
        [0, 0, 612, 792]
    )

    parent["/TrimBox"] = pikepdf.Array(
        [18, 18, 594, 774]
    )

    parent["/BleedBox"] = pikepdf.Array(
        [9, 9, 603, 783]
    )

    pdf.save(path)

    inspection = PdfArtifactInspector().inspect(
        path
    )

    assert inspection.media_boxes == (
        (0.0, 0.0, 612.0, 792.0),
    )

    assert inspection.trim_boxes == (
        (18.0, 18.0, 594.0, 774.0),
    )

    assert inspection.bleed_boxes == (
        (9.0, 9.0, 603.0, 783.0),
    )

def verify_embedded_icc_checksum():

    path = Path(
        "/tmp/familybook-embedded-icc.pdf"
    )

    icc_bytes = (
        b"Family Book synthetic ICC verification data"
    )

    expected_sha256 = hashlib.sha256(
        icc_bytes
    ).hexdigest()

    pdf = pikepdf.Pdf.new()

    pdf.add_blank_page(
        page_size=(612, 792)
    )

    icc_stream = pdf.make_stream(
        icc_bytes
    )

    icc_stream["/N"] = 4

    output_intent = pikepdf.Dictionary(
        Type=pikepdf.Name("/OutputIntent"),
        S=pikepdf.Name("/GTS_PDFX"),
        OutputConditionIdentifier=(
            "Family Book Verification"
        ),
        DestOutputProfile=icc_stream,
    )

    pdf.Root["/OutputIntents"] = pikepdf.Array(
        [output_intent]
    )

    pdf.save(path)

    inspection = PdfArtifactInspector().inspect(
        path
    )

    assert inspection.embedded_icc is True
    assert inspection.embedded_icc_size == len(
        icc_bytes
    )
    assert (
        inspection.embedded_icc_sha256
        == expected_sha256
    )

def main():

    print("=" * 70)
    print("FB-10200 — PDF Artifact Inspector Verification")
    print("=" * 70)

    verify_inherited_page_boxes()
    verify_embedded_icc_checksum()

    if not PDF_PATH.exists():
        raise RuntimeError(
            f"PDF artifact not found: {PDF_PATH}"
        )

    inspector = PdfArtifactInspector()

    inspection = inspector.inspect(
        PDF_PATH
    )

    print(f"PDF              : {PDF_PATH}")
    print(f"PDF Version      : {inspection.pdf_version}")
    print(f"Page Count       : {inspection.page_count}")
    print(f"Encrypted        : {inspection.encrypted}")
    print(f"PDF/X Version    : {inspection.pdfx_version}")
    print(f"Trapped          : {inspection.trapped}")
    print(f"MediaBox Page 1  : {inspection.media_boxes[0]}")
    print(f"TrimBox Page 1   : {inspection.trim_boxes[0]}")
    print(f"BleedBox Page 1  : {inspection.bleed_boxes[0]}")
    print(f"Output Intents    : {inspection.output_intent_count}")
    print(
        f"Output Condition  : "
        f"{inspection.output_condition_identifier}"
    )
    print(
        f"Output Intent Info: "
        f"{inspection.output_intent_info}"
    )
    print(f"Embedded ICC      : {inspection.embedded_icc}")
    print(f"Embedded ICC Size : {inspection.embedded_icc_size}")
    print(f"Distinct Fonts    : {len(inspection.fonts)}")

    for font in inspection.fonts:
        print(
            f"Font              : "
            f"{font.base_font} | "
            f"{font.subtype} | "
            f"embedded={font.embedded} | "
            f"{font.font_file_type}"
        )
    print(f"Embedded Files    : {inspection.has_embedded_files}")
    print(f"AcroForm          : {inspection.has_acroform}")
    print(f"JavaScript        : {inspection.has_javascript}")
    print(f"OpenAction        : {inspection.has_open_action}")
    print(
        f"Additional Actions: "
        f"{inspection.has_additional_actions}"
    )
    print(f"Collection        : {inspection.has_collection}")
    print(f"Annotation Types  : {inspection.annotation_types}")
    print(
        "Live Transparency :",
        inspection.live_transparency_count,
    )
    print(
        f"Transfer Functions: "
        f"{inspection.transfer_function_count}"
    )
    print(
    f"Alternate Images: "
    f"{inspection.alternate_image_count}"
    )
    print(
        f"3D Annotations: "
        f"{inspection.three_d_annotation_count}"
    )
    print(
        f"Movie Annotations: "
        f"{inspection.movie_annotation_count}"
    )
    print(
        f"Sound Annotations: "
        f"{inspection.sound_annotation_count}"
    )
    print(
        f"Screen Annotations: "
        f"{inspection.screen_annotation_count}"
    )

    assert inspection.page_count > 0
    assert inspection.pdf_version
    assert inspection.encrypted is False
    assert len(inspection.media_boxes) == inspection.page_count
    assert len(inspection.trim_boxes) == inspection.page_count
    assert len(inspection.bleed_boxes) == inspection.page_count
    assert len(set(inspection.media_boxes)) == 1
    assert len(set(inspection.trim_boxes)) == 1
    assert len(set(inspection.bleed_boxes)) == 1
    assert inspection.media_boxes[0]
    assert inspection.pdfx_version == "PDF/X-4"
    assert inspection.output_intent_count == 1
    assert (
        inspection.output_condition_identifier
        == "PSO Coated v3"
    )
    assert (
        inspection.output_intent_info
        == "PSO Coated v3"
    )
    assert inspection.embedded_icc is True
    assert inspection.embedded_icc_size == 2195228
    assert (
        inspection.embedded_icc_sha256
        == (
            "c30ad2c01e8f93135ec7682c535e0a81"
            "bc2d177c301e196376c5f5838b5c8e86"
        )
    )
    assert len(inspection.fonts) == 2
    assert all(
        font.embedded
        for font in inspection.fonts
    )
    assert inspection.has_embedded_files is False
    assert inspection.has_acroform is False
    assert inspection.has_javascript is False
    assert inspection.has_open_action is False
    assert inspection.has_additional_actions is False
    assert inspection.has_collection is False

    assert inspection.annotation_types == ()
    assert inspection.transfer_function_count == 0
    assert inspection.alternate_image_count == 0
    assert inspection.three_d_annotation_count == 0
    assert inspection.movie_annotation_count == 0
    assert inspection.sound_annotation_count == 0
    assert inspection.screen_annotation_count == 0
    assert (
        inspection.live_transparency_count
        == 0
    )
    print()
    print("[PASS] PDF Artifact Inspector")


if __name__ == "__main__":
    main()