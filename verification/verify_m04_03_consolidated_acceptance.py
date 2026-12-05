#!/usr/bin/env python3
"""FB-M04-03D: real-Prince capture through Publisher minimum-width evaluation.

Uses a temporary SQLite backup and temporary PDF; never modifies the live
demo project, output, or registered artifacts. The single real render is
replayed through the *actual* Publisher acceptance/checker for each policy case.
"""
import hashlib
from pathlib import Path
import shutil
import sqlite3
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from familybook.application.publisher.publisher_service import PublisherService
from familybook.db.project import Project, PROJECT_DIRECTORY
from familybook.production.icc_resource_resolver import ProductionIccResourceResolver
from familybook.renderer.prince_renderer_adapter import PrinceRendererAdapter

PROJECT_NAME = "demo"
PUBLICATION_ID = 1


def main():
    source = PROJECT_DIRECTORY / f"{PROJECT_NAME}.fbk"
    if not source.is_file():
        raise FileNotFoundError(f"Required real-data project is missing: {source}")
    if shutil.which("prince") is None:
        raise RuntimeError("Prince is required for real-PDF acceptance")

    with TemporaryDirectory(prefix="fb-m04-03d-") as temporary:
        project_directory = Path(temporary) / "projects"
        project_directory.mkdir()
        with sqlite3.connect(f"file:{source}?mode=ro", uri=True) as original:
            with sqlite3.connect(project_directory / source.name) as copied:
                original.backup(copied)
        output = project_directory / "output" / PROJECT_NAME / "acceptance.pdf"
        output.parent.mkdir(parents=True)

        with patch("familybook.db.project.PROJECT_DIRECTORY", project_directory):
            project = Project()
            project.open_project(PROJECT_NAME)
            try:
                service = PublisherService(
                    project=project,
                    icc_resource_resolver=ProductionIccResourceResolver(
                        resource_directory=Path("resources/production/icc").resolve()
                    ),
                )
                service.publication_output_path = lambda **_kwargs: output
                rendered = service.render_publication(
                    project_name=PROJECT_NAME,
                    publication_id=PUBLICATION_ID,
                    renderer=PrinceRendererAdapter(),
                    capture_strokes=True,
                )
                result, capture = rendered
                assert result.success, result.stderr
                assert output.is_file() and output.read_bytes().startswith(b"%PDF-")
                assert capture is not None and len(capture.measurements) == 4
                digest = hashlib.sha256(output.read_bytes()).hexdigest()
                print("[PASS] Real Prince PDF and four captured stroke measurements")

                # Acceptance reruns the genuine PDF inspector and compliance
                # checker. Only the expensive renderer and profile lookup are
                # substituted to reuse the identical real candidate PDF.
                service.render_publication = (
                    lambda project_name, publication_id, renderer, capture_strokes=False:
                    rendered if capture_strokes else result
                )
                original_inputs = service.get_publication_inputs
                config, content, profile_ref = original_inputs(PUBLICATION_ID)
                service.get_publication_inputs = lambda _id: (
                    config, content, SimpleNamespace(production_profile_id=1)
                )
                present_widths = [m.width_pt for m in capture.measurements if m.present]
                assert present_widths, "Real rendering must contain a present stroke"
                minimum = min(present_widths)
                assert minimum > 0

                def evaluate(threshold, captured=rendered):
                    service.render_publication = (
                        lambda project_name, publication_id, renderer, capture_strokes=False:
                        captured if capture_strokes else captured[0]
                    )
                    definition = SimpleNamespace(properties=(
                        SimpleNamespace(code="MINIMUM_LINE_WIDTH", value=threshold),
                    ))
                    with patch.object(
                        project, "get_production_profile_definition_by_id",
                        return_value=definition,
                    ):
                        acceptance = service.evaluate_production_acceptance(
                            PROJECT_NAME, PUBLICATION_ID, PrinceRendererAdapter()
                        )
                    assert acceptance.compliance_result is not None
                    matches = [
                        f for f in acceptance.compliance_result.findings
                        if f.requirement_code == "MINIMUM_LINE_WIDTH"
                    ]
                    assert len(matches) == 1, matches
                    return matches[0], acceptance

                compliant, _ = evaluate(minimum)
                assert compliant.status == "NOT_EVALUATED" and compliant.blocks_approval, compliant
                print("[PASS] Actual Publisher acceptance: threshold equal to minimum, partial coverage => NOT_EVALUATED")

                failing, _ = evaluate(minimum * 1.1)
                assert failing.status == "FAIL" and failing.blocks_approval, failing
                print("[PASS] Actual Publisher acceptance: threshold above minimum => FAIL")

                missing, _ = evaluate(minimum, (result, None))
                assert missing.status == "NOT_EVALUATED", missing
                print("[PASS] Actual Publisher acceptance: missing capture => NOT_EVALUATED")

                invalid, _ = evaluate(0)
                assert invalid.status == "NOT_EVALUATED", invalid
                print("[PASS] Actual Publisher acceptance: invalid threshold => NOT_EVALUATED")

                assert hashlib.sha256(output.read_bytes()).hexdigest() == digest
                print("[PASS] Candidate PDF unchanged throughout acceptance")
                print("FB-M04-03D consolidated acceptance: PASS")
            finally:
                project.close_project()


if __name__ == "__main__":
    main()
