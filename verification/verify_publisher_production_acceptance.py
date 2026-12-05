#!/usr/bin/env python3

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.renderer.rendering_result import (
    RenderingResult,
)


# ----------------------------------------------------------
# Controlled rendering failure
# ----------------------------------------------------------

service = PublisherService(
    project=object(),
)


def failed_render_publication(
    project_name,
    publication_id,
    renderer,
):
    return RenderingResult(
        success=False,
        output_path="candidate.pdf",
        exit_code=1,
        stdout="",
        stderr="Controlled rendering failure",
    )


service.render_publication = failed_render_publication


result = service.evaluate_production_acceptance(
    project_name="controlled-test",
    publication_id=1,
    renderer=object(),
)


assert result.rendering_result.success is False
assert result.artifact_inspection is None
assert result.compliance_result is None
assert result.passed is False


print(
    "[PASS] Rendering failure stops Production acceptance"
)
print(
    "[PASS] PDF inspection was not required"
)
print(
    "[PASS] Compliance evaluation was not required"
)
print(
    "[PASS] Publisher Production acceptance orchestration"
)

# ----------------------------------------------------------
# Controlled successful Production acceptance
# ----------------------------------------------------------

from unittest.mock import patch

from familybook.production.artifact_inspection import (
    ArtifactInspection,
)
from familybook.production.compliance_result import (
    ProductionComplianceResult,
)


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
    images=(),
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


service.render_publication = (
    lambda project_name, publication_id, renderer:
    successful_rendering
)

from types import SimpleNamespace

service._project = SimpleNamespace(
    get_production_profile_definition_by_id=lambda profile_id: object()
)

service.get_publication_inputs = (
    lambda publication_id:
    (
        object(),
        object(),
        SimpleNamespace(production_profile_id=1),
    )
)


with patch(
    "familybook.application.publisher.publisher_service."
    "PdfArtifactInspector"
) as inspector_class, patch(
    "familybook.application.publisher.publisher_service."
    "ProductionComplianceChecker"
) as checker_class:

    inspector_class.return_value.inspect.return_value = (
        artifact_inspection
    )

    checker_class.return_value.check.return_value = (
        ProductionComplianceResult(
            findings=(),
            passed=True,
        )
    )

    result = service.evaluate_production_acceptance(
        project_name="controlled-test",
        publication_id=1,
        renderer=object(),
    )


assert result.rendering_result.success is True
assert result.artifact_inspection is artifact_inspection
assert result.compliance_result is not None
assert result.compliance_result.passed is True
assert result.passed is True

inspector_class.return_value.inspect.assert_called_once()
checker_class.return_value.check.assert_called_once()


print(
    "[PASS] Successful rendering continues to PDF inspection"
)
print(
    "[PASS] PDF inspection continues to compliance evaluation"
)
print(
    "[PASS] Passing compliance produces Production acceptance"
)