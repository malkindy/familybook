#!/usr/bin/env python3
"""M04-03C1 minimum line width evidence acceptance checks."""
from types import SimpleNamespace
from familybook.production.artifact_inspection import FontInspection
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.stroke_geometry_evidence import StrokeGeometryEvidence, StrokeMeasurement

def build_artifact_inspection():
    return SimpleNamespace(

            pdfx_version="PDF/X-4",

            encrypted=False,

            has_embedded_files=False,

            has_acroform=False,

            has_javascript=False,

            has_open_action=False,

            has_additional_actions=False,

            has_collection=False,

            three_d_annotation_count=0,

            movie_annotation_count=0,

            sound_annotation_count=0,

            screen_annotation_count=0,

            live_transparency_count=0,

            transfer_function_count=0,

            alternate_image_count=0,

            output_intent_count=1,

            embedded_icc=True,

            embedded_icc_sha256=(

                "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

                "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

            ),

            page_count=2,

            media_boxes=(

                (

                    -3.0 * 72.0 / 25.4,

                    -3.0 * 72.0 / 25.4,

                    300.0 * 72.0 / 25.4,

                    213.0 * 72.0 / 25.4,

                ),

                (

                    -3.0 * 72.0 / 25.4,

                    -3.0 * 72.0 / 25.4,

                    213.0 * 72.0 / 25.4,

                    300.0 * 72.0 / 25.4,

                ),

            ),

            trim_boxes=(

                (

                    0.0,

                    0.0,

                    297.0 * 72.0 / 25.4,

                    210.0 * 72.0 / 25.4,

                ),

                (

                    0.0,

                    0.0,

                    210.0 * 72.0 / 25.4,

                    297.0 * 72.0 / 25.4,

                ),

            ),

            bleed_boxes=(

                (

                    -3.0 * 72.0 / 25.4,

                    -3.0 * 72.0 / 25.4,

                    300.0 * 72.0 / 25.4,

                    213.0 * 72.0 / 25.4,

                ),

                (

                    -3.0 * 72.0 / 25.4,

                    -3.0 * 72.0 / 25.4,

                    213.0 * 72.0 / 25.4,

                    300.0 * 72.0 / 25.4,

                ),

            ),

            fonts=(

                FontInspection(

                    base_font="/VerificationFont",

                    subtype="/TrueType",

                    embedded=True,

                    font_file_type="FontFile2",

                ),

            ),
            images=(),

        )

HASH = "a" * 64
KINDS = ("PARENT_CHILD", "SPOUSE", "MALE_BOX_BORDER", "FEMALE_BOX_BORDER")

def evaluate(widths, *, threshold=0.25, checksum=HASH, evidence=True):
    measurements = tuple(StrokeMeasurement(kind=k, width_pt=w, present=w > 0) for k, w in zip(KINDS, widths))
    proof = StrokeGeometryEvidence(HASH, "FAMILYBOOK_RENDER_GEOMETRY", measurements) if evidence else None
    checker = ProductionComplianceChecker()
    profile = SimpleNamespace(properties=() if threshold is None else (SimpleNamespace(code="MINIMUM_LINE_WIDTH", value=threshold),))
    # Reuse the normal inspector fixture to avoid weakening unrelated checks.
    result = checker.check(profile, build_artifact_inspection(), stroke_evidence=proof, artifact_sha256=checksum)
    return next((f for f in result.findings if f.requirement_code == "MINIMUM_LINE_WIDTH"), None)

def main():
    for evidence in (True, False):
        assert evaluate((0.1, 0.3, 0.5, 0.5), threshold=None, evidence=evidence) is None
        print(f"[PASS] Unconfigured threshold: evidence={evidence}, no finding")
    cases = (
        ("equal and wider widths", (0.25, 0.3, 0.5, 0.5), {}, "NOT_EVALUATED"),
        ("undersized stroke", (0.2, 0.3, 0.5, 0.5), {}, "FAIL"),
        ("explicitly absent border", (0.25, 0.3, 0.0, 0.5), {}, "NOT_EVALUATED"),
        ("missing evidence", (0.25, 0.3, 0.5, 0.5), {"evidence": False}, "NOT_EVALUATED"),
        ("wrong PDF checksum", (0.25, 0.3, 0.5, 0.5), {"checksum": "b" * 64}, "NOT_EVALUATED"),
        ("invalid threshold", (0.25, 0.3, 0.5, 0.5), {"threshold": 0}, "NOT_EVALUATED"),
    )
    for name, widths, kwargs, expected in cases:
        finding = evaluate(widths, **kwargs)
        assert finding.status == expected, (name, finding)
        assert finding.blocks_approval, (name, finding)
        print(f"[PASS] {name}: {expected}")

if __name__ == "__main__":
    main()
