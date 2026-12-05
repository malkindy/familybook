#!/usr/bin/env python3
"""M02-07: Verify the application-level registration boundary."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import Mock, patch

from familybook.application.publisher.publisher_service import PublisherService


def main():
    with TemporaryDirectory() as directory:
        pdf = Path(directory) / "publication-1.pdf"
        project = Mock()
        project.get_publication_configuration.return_value = SimpleNamespace(
            production_profile_id=7
        )
        project.register_production_pdf.return_value = SimpleNamespace(
            success=True, production_artifact_id=12
        )
        service = PublisherService(project=project)
        service.publication_output_path = Mock(return_value=pdf)

        try:
            service.register_production_pdf(
                project_name="test", publication_id=1, artifact_purpose="PREVIEW"
            )
        except FileNotFoundError:
            pass
        else:
            raise AssertionError("Missing PDF must not be registered")
        project.register_production_pdf.assert_not_called()
        print("[PASS] Missing PDF rejected")

        pdf.write_bytes(b"%PDF-1.4\nmock")
        with patch(
            "familybook.application.publisher.publisher_service.subprocess.run"
        ) as run:
            run.return_value = SimpleNamespace(stdout="Prince 16.2\n")
            result = service.register_production_pdf(
                project_name="test", publication_id=1, artifact_purpose="PREVIEW"
            )
        assert result.success
        kwargs = project.register_production_pdf.call_args.kwargs
        assert kwargs["source_pdf"] == pdf
        assert kwargs["renderer_name"] == "Prince"
        assert kwargs["renderer_version"] == "16.2"
        assert kwargs["generation_state_version"] == 1
        state = json.loads(kwargs["generation_state"])
        assert state["publication_id"] == 1
        assert state["production_profile_id"] == 7
        assert state["provenance_scope"] == "observed_at_registration"
        print("[PASS] Explicit registration passes observed provenance")

        project.register_production_pdf.reset_mock()
        try:
            service.register_production_pdf(
                project_name="test", publication_id=1, artifact_purpose="UNKNOWN"
            )
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid purpose must be rejected")
        project.register_production_pdf.assert_not_called()
        print("[PASS] Invalid purpose rejected")


if __name__ == "__main__":
    main()
