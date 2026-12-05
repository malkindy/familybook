#!/usr/bin/env python3
"""FB-M04-03B2B: isolated real-Prince PDF-to-evidence acceptance test.

Creates a temporary SQLite copy and temporary PDF output. The existing demo
project, its output PDF, and its registered artifacts are never written to.
"""

import hashlib
from pathlib import Path
import shutil
import sqlite3
from tempfile import TemporaryDirectory
from unittest.mock import patch

from familybook.application.publisher.publisher_service import PublisherService
from familybook.db.project import Project, PROJECT_DIRECTORY
from familybook.production.icc_resource_resolver import ProductionIccResourceResolver
from familybook.renderer.prince_renderer_adapter import PrinceRendererAdapter

PROJECT_NAME = "demo"
PUBLICATION_ID = 1


def main():
    source_db = PROJECT_DIRECTORY / f"{PROJECT_NAME}.fbk"
    if not source_db.is_file():
        raise FileNotFoundError(f"Existing test project not found: {source_db}")
    if shutil.which("prince") is None:
        raise RuntimeError("Prince executable is required for real rendering")

    with TemporaryDirectory(prefix="fb-m04-03-acceptance-") as temporary:
        isolated_projects = Path(temporary) / "projects"
        isolated_projects.mkdir()
        isolated_db = isolated_projects / source_db.name
        # SQLite backup safely snapshots a live database, without writing to it.
        with sqlite3.connect(f"file:{source_db}?mode=ro", uri=True) as original:
            with sqlite3.connect(isolated_db) as destination:
                original.backup(destination)
        output_root = isolated_projects / "output" / PROJECT_NAME
        output_root.mkdir(parents=True)
        output_pdf = output_root / f"publication-{PUBLICATION_ID}.pdf"
        if output_pdf.exists():
            raise AssertionError("Isolated output path unexpectedly exists")

        with patch("familybook.db.project.PROJECT_DIRECTORY", isolated_projects):
            project = Project()
            project.open_project(PROJECT_NAME)
            try:
                service = PublisherService(
                    project=project,
                    icc_resource_resolver=ProductionIccResourceResolver(
                        resource_directory=Path("resources/production/icc").resolve()
                    ),
                )
                # Only this service instance uses the isolated output path.
                service.publication_output_path = lambda **kwargs: output_pdf
                outcome = service.render_publication(
                    project_name=PROJECT_NAME,
                    publication_id=PUBLICATION_ID,
                    renderer=PrinceRendererAdapter(),
                    capture_strokes=True,
                )
                assert isinstance(outcome, tuple) and len(outcome) == 2
                rendering, capture = outcome
                assert rendering.success, rendering.stderr
                assert capture is not None and len(capture.measurements) == 4
                assert Path(rendering.output_path).resolve() == output_pdf.resolve()
                assert output_pdf.read_bytes()[:5] == b"%PDF-"
                print("[PASS] Real Prince rendering and four stroke measurements")

                registration = service.register_production_pdf(
                    project_name=PROJECT_NAME,
                    publication_id=PUBLICATION_ID,
                    artifact_purpose="DEVELOPMENT",
                )
                assert registration.success, registration.message
                artifact_id = registration.production_artifact_id
                assert type(artifact_id) is int and artifact_id > 0
                print("[PASS] Explicit registration in isolated project")

                lookup = project.get_production_artifact(artifact_id)
                assert lookup.success and lookup.artifact is not None
                artifact = lookup.artifact
                retained = output_root / artifact.file_reference
                assert retained.is_file()
                expected_sha = hashlib.sha256(retained.read_bytes()).hexdigest()
                assert expected_sha == artifact.checksum
                print("[PASS] Retained PDF matches registered SHA-256")

                evidence = service.bind_publication_stroke_evidence(
                    project_name=PROJECT_NAME,
                    publication_id=PUBLICATION_ID,
                    production_artifact_id=artifact_id,
                    captured_render=outcome,
                )
                assert evidence.artifact_sha256 == expected_sha
                assert evidence.source == "FAMILYBOOK_RENDER_GEOMETRY"
                assert len(evidence.measurements) == 4
                print("[PASS] Immutable stroke evidence bound to retained PDF")
                print("M04-03B2B end-to-end acceptance: PASS")
            finally:
                project.close_project()


if __name__ == "__main__":
    main()
