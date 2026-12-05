#!/usr/bin/env python3

from familybook.application.publisher.production_acceptance_result import (
    ProductionAcceptanceResult,
)
from familybook.renderer.rendering_result import (
    RenderingResult,
)
from familybook.production.artifact_inspection import (
    ArtifactInspection,
)
from familybook.production.compliance_result import (
    ProductionComplianceResult,
)


# ----------------------------------------------------------
# Rendering failure must block acceptance
# ----------------------------------------------------------

failed_rendering = RenderingResult(
    success=False,
    output_path="candidate.pdf",
    exit_code=1,
    stdout="",
    stderr="Controlled rendering failure",
)

failed_result = ProductionAcceptanceResult(
    rendering_result=failed_rendering,
    artifact_inspection=None,
    compliance_result=None,
)

assert failed_result.passed is False

print("[PASS] Failed rendering blocks Production acceptance")


# ----------------------------------------------------------
# Successful complete technical evaluation may pass
# ----------------------------------------------------------

successful_rendering = RenderingResult(
    success=True,
    output_path="candidate.pdf",
    exit_code=0,
    stdout="",
    stderr="",
)

artifact_inspection = ArtifactInspection(
    pdf_version="1.6",
    page_count=1,
    encrypted=False,
    pdfx_version="PDF/X-4",
    trapped=None,
    media_boxes=((0.0, 0.0, 100.0, 100.0),),
    trim_boxes=((0.0, 0.0, 100.0, 100.0),),
    bleed_boxes=((0.0, 0.0, 100.0, 100.0),),
    output_intent_count=1,
    output_condition_identifier="TEST",
    output_intent_info="Test Output Intent",
    embedded_icc=True,
    embedded_icc_size=1,
    embedded_icc_sha256="test",
    fonts=(),
    has_embedded_files=False,
    has_acroform=False,
    has_javascript=False,
    has_open_action=False,
    has_additional_actions=False,
    has_collection=False,
    annotation_types=(),
    transfer_function_count=0,
    alternate_image_count=0,
    three_d_annotation_count=0,
    movie_annotation_count=0,
    sound_annotation_count=0,
    screen_annotation_count=0,
    live_transparency_count=0,
    overprint_evidence=(),
)

compliance_result = ProductionComplianceResult(
    findings=(),
    passed=True,
)

successful_result = ProductionAcceptanceResult(
    rendering_result=successful_rendering,
    artifact_inspection=artifact_inspection,
    compliance_result=compliance_result,
)

assert successful_result.passed is True

print("[PASS] Successful technical evaluation passes Production acceptance")
print("[PASS] Production Acceptance Result")