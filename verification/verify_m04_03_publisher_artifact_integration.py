#!/usr/bin/env python3
"""FB-M04-03B2B3C: Publisher read-only artifact evidence integration."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from familybook.application.publisher.publisher_service import PublisherService
from familybook.production.render_stroke_capture import RenderStrokeCapture
from familybook.production.stroke_geometry_evidence import StrokeMeasurement
from familybook.renderer.rendering_result import RenderingResult


def rejects(call):
    try:
        call()
    except (ValueError, FileNotFoundError):
        return
    raise AssertionError("Invalid evidence was accepted")


def main():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        project_dir = root / "output" / "demo"
        source = root / "render.pdf"
        source.write_bytes(b"%PDF-1.7\nrendered\n")
        retained = project_dir / "production" / "artifacts" / "retained.pdf"
        retained.parent.mkdir(parents=True)
        retained.write_bytes(source.read_bytes())
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        artifact = SimpleNamespace(
            production_artifact_id=17, publication_id=1,
            artifact_type="PDF", file_reference="production/artifacts/retained.pdf",
            file_size_bytes=source.stat().st_size, checksum=digest,
        )
        lookup = SimpleNamespace(success=True, artifact=artifact)
        project = SimpleNamespace(get_production_artifact=lambda artifact_id: lookup)
        service = PublisherService(project=project)
        capture = RenderStrokeCapture(tuple(
            StrokeMeasurement(kind, 0.5, True)
            for kind in ("PARENT_CHILD", "SPOUSE", "MALE_BOX_BORDER", "FEMALE_BOX_BORDER")
        ))
        outcome = (RenderingResult(True, str(source), 0, "", ""), capture)
        def bind(**kwargs):
            return service.bind_publication_stroke_evidence(
                project_name="demo", publication_id=1,
                production_artifact_id=17, captured_render=outcome, **kwargs,
            )
        with patch("familybook.db.project.PROJECT_DIRECTORY", root):
            assert bind().artifact_sha256 == digest
            print("[PASS] Publisher binds matching registered PDF")
            artifact.publication_id = 2
            rejects(bind)
            print("[PASS] Wrong publication rejected")
            artifact.publication_id = 1
            lookup.success = False
            rejects(bind)
            print("[PASS] Missing registration rejected")
            lookup.success = True
            rejects(lambda: service.bind_publication_stroke_evidence(
                project_name="demo", publication_id=1,
                production_artifact_id=17,
                captured_render=(RenderingResult(False, str(source), 1, "", ""), None),
            ))
            print("[PASS] Failed render rejected")
            source.write_bytes(b"%PDF-1.7\nchanged\n")
            rejects(bind)
            print("[PASS] Mismatched PDF rejected")

if __name__ == "__main__":
    main()
