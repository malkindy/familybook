#!/usr/bin/env python3
"""FB-M04-03C3: Candidate PDF evidence reaches Publisher acceptance."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from familybook.application.publisher.publisher_service import PublisherService
from familybook.renderer.rendering_result import RenderingResult
from familybook.production.render_stroke_capture import RenderStrokeCapture
from familybook.production.stroke_geometry_evidence import StrokeMeasurement
from familybook.production.compliance_result import ProductionComplianceResult

with TemporaryDirectory() as directory:
    candidate = Path(directory) / "candidate.pdf"
    candidate.write_bytes(b"candidate-pdf-bytes")
    digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
    service = PublisherService(project=SimpleNamespace(
        get_production_profile_definition_by_id=lambda _id: object()
    ))
    service.get_publication_inputs = lambda _id: (
        object(), object(), SimpleNamespace(production_profile_id=1)
    )
    result = RenderingResult(
        success=True, output_path=str(candidate), exit_code=0,
        stdout="", stderr=""
    )
    capture = RenderStrokeCapture(tuple(
        StrokeMeasurement(kind, width, True)
        for kind, width in (
            ("PARENT_CHILD", 0.5), ("SPOUSE", 0.5),
            ("MALE_BOX_BORDER", 0.5), ("FEMALE_BOX_BORDER", 0.5)
        )
    ))
    service.render_publication = lambda project_name, publication_id, renderer, capture_strokes=False: (
        (result, capture) if capture_strokes else result
    )
    with patch(
        "familybook.application.publisher.publisher_service.PdfArtifactInspector"
    ) as inspector, patch(
        "familybook.application.publisher.publisher_service.ProductionComplianceChecker"
    ) as checker:
        inspector.return_value.inspect.return_value = object()
        checker.return_value.check.return_value = ProductionComplianceResult(
            findings=(), passed=True
        )
        acceptance = service.evaluate_production_acceptance("test", 1, object())
        assert acceptance.passed
        kwargs = checker.return_value.check.call_args.kwargs
        assert kwargs["artifact_sha256"] == digest
        assert kwargs["stroke_evidence"].artifact_sha256 == digest
        assert kwargs["stroke_evidence"].measurements == capture.measurements
        print("[PASS] Candidate PDF checksum and captured geometry reach checker")

    # Missing geometry cannot be silently represented as valid evidence.
    service.render_publication = lambda project_name, publication_id, renderer, capture_strokes=False: (
        (result, None) if capture_strokes else result
    )
    with patch(
        "familybook.application.publisher.publisher_service.PdfArtifactInspector"
    ) as inspector, patch(
        "familybook.application.publisher.publisher_service.ProductionComplianceChecker"
    ) as checker:
        inspector.return_value.inspect.return_value = object()
        checker.return_value.check.return_value = ProductionComplianceResult(
            findings=(), passed=False
        )
        service.evaluate_production_acceptance("test", 1, object())
        assert checker.return_value.check.call_args.kwargs["stroke_evidence"] is None
        print("[PASS] Missing captured geometry transported as missing evidence")

    # Legacy mocks without capture_strokes retain the two-argument checker call.
    service.render_publication = lambda project_name, publication_id, renderer: result
    with patch(
        "familybook.application.publisher.publisher_service.PdfArtifactInspector"
    ) as inspector, patch(
        "familybook.application.publisher.publisher_service.ProductionComplianceChecker"
    ) as checker:
        inspector.return_value.inspect.return_value = object()
        checker.return_value.check.return_value = ProductionComplianceResult(
            findings=(), passed=True
        )
        service.evaluate_production_acceptance("test", 1, object())
        assert checker.return_value.check.call_args.kwargs == {}
        print("[PASS] Legacy Publisher rendering contract preserved")

print("M04-03C3 Publisher integration: PASS")
