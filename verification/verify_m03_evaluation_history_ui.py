#!/usr/bin/env python3
"""M03-07B: Verify read-only Production evaluation history web presentation."""

import sys
from pathlib import Path
from types import SimpleNamespace as Record
from unittest.mock import Mock, patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent

for directory in (
    PROJECT_ROOT,
    PROJECT_ROOT / "src",
    PROJECT_ROOT / "web",
):
    sys.path.insert(0, str(directory))

from flask import Flask
from familybook.db.contracts import GetArtifactEvaluationHistoryRequest
from web.app import oman_datetime
from web.routes import publication as publication_module


def check(condition, message):
    assert condition, message
    print(f"[PASS] {message}")


def main():
    root = Path(__file__).resolve().parent.parent
    app = Flask(
        __name__,
        template_folder=str(root / "web" / "templates"),
        static_folder=str(root / "web" / "static"),
    )
    app.secret_key = "m03-07b-test-only"
    app.jinja_env.filters["oman_datetime"] = oman_datetime
    app.register_blueprint(publication_module.publication)

    artifacts = (
        Record(production_artifact_id=11, publication_id=1,
               artifact_purpose="PREVIEW", filename="unevaluated.pdf",
               generated_at="2026-10-14", renderer_name="Prince",
               renderer_version="16", file_size_bytes=101),
        Record(production_artifact_id=12, publication_id=1,
               artifact_purpose="PRESS", filename="evaluated.pdf",
               generated_at="2026-10-14", renderer_name="Prince",
               renderer_version="16", file_size_bytes=102),
    )
    finding = Record(
        requirement_code="PDF_STANDARD", evaluation_result="NOT_EVALUATED",
        severity="WARNING", is_blocking=True,
        message="Evidence <not available>", evidence_provenance="INTERNAL",
    )
    earlier = Record(
        production_evaluation_id=21, evaluation_result="FAIL",
        evaluated_at="2026-10-14T09:00:00+00:00", evaluator_name="Checker",
        evaluator_version="1.0", requirements_reference="FB-10100",
        evidence_reference="artifacts/evaluated.pdf", findings=(),
    )
    later = Record(
        production_evaluation_id=22, evaluation_result="NOT_EVALUATED",
        evaluated_at="2026-10-14T10:00:00+00:00", evaluator_name="Checker",
        evaluator_version="1.1", requirements_reference="FB-10100",
        evidence_reference="artifacts/evaluated.pdf", findings=(finding,),
    )
    project = Mock()
    project.get_publication_content.return_value = Record(contents=())
    project._operations.execute.side_effect = lambda request: (
        Record(success=True, evaluations=() if request.production_artifact_id == 11
               else (earlier, later))
    )
    service = Mock()
    service._project = project
    service.list_publications.return_value = Record(publications=())
    service.list_production_profiles.return_value = Record(profiles=())
    service.list_production_artifacts.return_value = Record(
        success=True, artifacts=artifacts
    )

    with patch.object(publication_module, "PublisherService", return_value=service), \
         patch.object(publication_module, "PRODUCTION_RESOURCE_DIRECTORY", root / "__m03_nonexistent_resources__"):
        with app.test_client() as client:
            with client.session_transaction() as session:
                session["current_project"] = "test-project"
            response = client.get("/publication/?tab=production")
            check(response.status_code == 200, "Production Workspace renders successfully")
            html = response.get_data(as_text=True)
            check("unevaluated.pdf" in html and "Not yet evaluated" in html,
                  "Unevaluated artifact is labeled Not yet evaluated")
            check("View 2 evaluation(s)" in html and "Evaluation #21" in html
                  and "Evaluation #22" in html,
                  "Historical evaluations are displayed for the correct artifact")
            check(html.index("Evaluation #21") < html.index("Evaluation #22"),
                  "Evaluation history preserves retrieval order")
            check("NOT_EVALUATED" in html and "Not yet evaluated" in html,
                  "Recorded NOT_EVALUATED differs from missing evaluation history")
            check("PDF_STANDARD" in html and "WARNING" in html and "blocking" in html
                  and "Source: INTERNAL" in html,
                  "Finding outcome, severity, blocking flag, and provenance displayed")
            check("Evidence &lt;not available&gt;" in html and "Evidence <not available>" not in html,
                  "Untrusted finding messages are HTML-escaped")
            check(project._operations.execute.call_count == 2 and all(
                isinstance(call.args[0], GetArtifactEvaluationHistoryRequest)
                for call in project._operations.execute.call_args_list
            ), "History loaded through read-only database requests")
            check(project.close_project.call_count == 1,
                  "Project closed after successful rendering")

            project._operations.execute.reset_mock()
            project._operations.execute.side_effect = lambda request: Record(
                success=False, message="History lookup failed"
            )
            app.testing = True
            try:
                client.get("/publication/?tab=production")
            except RuntimeError as exc:
                check("History lookup failed" in str(exc),
                      "History retrieval failure is not silently presented as empty history")
            else:
                raise AssertionError("History lookup failure must propagate")
            check(project.close_project.call_count == 2,
                  "Project closed even when history retrieval fails")

    print("M03-07B evaluation history UI verification: PASS")


if __name__ == "__main__":
    main()
