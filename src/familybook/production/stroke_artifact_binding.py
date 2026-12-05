"""Bind captured render geometry to an already registered, retained PDF.

Read-only verification: this does not render, register, or modify artifacts.
"""

import hashlib
from pathlib import Path, PurePosixPath

from familybook.production.render_stroke_capture import RenderStrokeCapture
from familybook.production.stroke_geometry_evidence import StrokeGeometryEvidence
from familybook.renderer.rendering_result import RenderingResult


def _fingerprint(path: Path) -> tuple[int, str]:
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise ValueError("Expected a PDF header")
        stream.seek(0)
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
            size += len(block)
    if size <= 5:
        raise ValueError("PDF is empty or incomplete")
    return size, digest.hexdigest()


def bind_registered_stroke_evidence(
    *,
    render_result: RenderingResult,
    stroke_capture: RenderStrokeCapture,
    artifact,
    project_directory: Path,
) -> StrokeGeometryEvidence:
    """Require identical source and retained PDF bytes before binding evidence.

    ``artifact`` is a registered ProductionArtifactSummaryRecord retrieved by ID.
    Caller must retain the capture from the matching successful render invocation.
    """
    if not isinstance(render_result, RenderingResult) or not render_result.success:
        raise ValueError("A successful rendering result is required")
    if not isinstance(stroke_capture, RenderStrokeCapture):
        raise ValueError("A valid stroke capture is required")
    if artifact is None or artifact.artifact_type != "PDF":
        raise ValueError("A registered PDF artifact is required")
    if type(artifact.production_artifact_id) is not int or artifact.production_artifact_id <= 0:
        raise ValueError("Registered artifact ID is invalid")
    reference = PurePosixPath(artifact.file_reference)
    if (reference.parent != PurePosixPath("production/artifacts")
            or reference.name in ("", ".", "..")
            or "\\" in artifact.file_reference
            or reference.is_absolute()
            or reference.as_posix() != artifact.file_reference):
        raise ValueError("Unsafe artifact reference")
    root = Path(project_directory).resolve(strict=True)
    retained = (root / artifact.file_reference).resolve(strict=True)
    if not retained.is_relative_to(root):
        raise ValueError("Retained artifact escapes project directory")
    source = Path(render_result.output_path).resolve(strict=True)
    if not source.is_file() or not retained.is_file():
        raise ValueError("PDF file is missing")
    source_size, source_hash = _fingerprint(source)
    retained_size, retained_hash = _fingerprint(retained)
    if (source_size != retained_size
            or source_hash != retained_hash
            or retained_size != artifact.file_size_bytes
            or retained_hash != artifact.checksum):
        raise ValueError("Render PDF and registered retained PDF do not match")
    return StrokeGeometryEvidence(
        artifact_sha256=retained_hash,
        source="FAMILYBOOK_RENDER_GEOMETRY",
        measurements=stroke_capture.measurements,
    )
