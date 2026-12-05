#!/usr/bin/env python3
"""FB-M04-03B2B3B2: read-only registered PDF stroke evidence binding."""

from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from familybook.production.render_stroke_capture import RenderStrokeCapture
from familybook.production.stroke_artifact_binding import bind_registered_stroke_evidence
from familybook.production.stroke_geometry_evidence import StrokeMeasurement
from familybook.renderer.rendering_result import RenderingResult


def rejects(fn):
    try:
        fn()
    except (ValueError, FileNotFoundError):
        return
    raise AssertionError("Invalid evidence was accepted")


def main():
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = root / "render.pdf"
        source.write_bytes(b"%PDF-1.7\noriginal\n")
        retained = root / "production" / "artifacts" / "retained.pdf"
        retained.parent.mkdir(parents=True)
        retained.write_bytes(source.read_bytes())
        import hashlib
        checksum = hashlib.sha256(retained.read_bytes()).hexdigest()
        artifact = SimpleNamespace(
            production_artifact_id=1, artifact_type="PDF",
            file_reference="production/artifacts/retained.pdf",
            file_size_bytes=retained.stat().st_size, checksum=checksum,
        )
        capture = RenderStrokeCapture(tuple(
            StrokeMeasurement(kind, 0.5, True)
            for kind in ("PARENT_CHILD", "SPOUSE", "MALE_BOX_BORDER", "FEMALE_BOX_BORDER")
        ))
        result = RenderingResult(True, str(source), 0, "", "")
        def bind():
            return bind_registered_stroke_evidence(
                render_result=result, stroke_capture=capture,
                artifact=artifact, project_directory=root,
            )
        evidence = bind()
        assert evidence.artifact_sha256 == checksum
        assert evidence.measurements == capture.measurements
        print("[PASS] Exact retained PDF checksum binding")
        rejects(lambda: bind_registered_stroke_evidence(
            render_result=RenderingResult(False, str(source), 1, "", ""),
            stroke_capture=capture, artifact=artifact, project_directory=root,
        ))
        print("[PASS] Failed rendering rejected")
        source.write_bytes(b"%PDF-1.7\nchanged\n")
        rejects(bind)
        print("[PASS] Changed rendering output rejected")
        source.write_bytes(retained.read_bytes())
        retained.write_bytes(b"%PDF-1.7\ntampered\n")
        rejects(bind)
        print("[PASS] Tampered retained artifact rejected")
        retained.write_bytes(source.read_bytes())
        artifact.checksum = "0" * 64
        rejects(bind)
        print("[PASS] Registered checksum mismatch rejected")
        artifact.checksum = checksum
        artifact.file_reference = "../outside.pdf"
        rejects(bind)
        print("[PASS] Unsafe artifact path rejected")


if __name__ == "__main__":
    main()
