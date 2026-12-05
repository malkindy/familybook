#!/usr/bin/env python3

"""
Prince Renderer Adapter verification.
"""

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from familybook.db.contracts import (
    ProductionProfileResult,
    ProductionProfileValue,
)
from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)
from familybook.renderer.rendering_request import (
    RenderingRequest,
)


def main():

    with TemporaryDirectory() as temp_directory:

        output_path = (
            Path(temp_directory)
            / "publication.pdf"
        )

        production_output_path = (
            Path(temp_directory)
            / "production-publication.pdf"
        )

        production_profile = ProductionProfileResult(
            production_profile_id=1,
            name="Verification Production Profile",
            description="Verification profile",
            printer_name="Verification Printer",
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
            values=(
                ProductionProfileValue(
                    code="PDF_STANDARD",
                    property_group="PDF",
                    data_type="TEXT",
                    unit=None,
                    value_text="PDF/X-4",
                ),
            ),
        )

        request = RenderingRequest(
            publication_id=7,
            html=(
                "<!DOCTYPE html>"
                "<html>"
                "<body>"
                "Test Publication"
                "</body>"
                "</html>"
            ),
            production_profile=None,
            output_path=str(
                output_path
            ),
        )

        production_request = RenderingRequest(
            publication_id=7,
            html=request.html,
            production_profile=production_profile,
            output_path=str(
                production_output_path
            ),
            output_intent_path="/controlled/verification.icc",
        )

        class ProcessResult:
            returncode = 0
            stdout = "Prince output"
            stderr = ""

        def fake_run(
            command,
            capture_output,
            text,
            check,
        ):

            assert command[0] == "prince"
            assert command[-2] == "-o"

            command_output_path = Path(
                command[-1]
            )

            if (
                command_output_path
                == output_path
            ):
                assert (
                    "--pdf-profile=PDF/X-4"
                    not in command
                )

                assert (
                    "--fail-pdf-profile-error"
                    not in command
                )

            elif (
                command_output_path
                == production_output_path
            ):
                assert (
                    "--pdf-profile=PDF/X-4"
                    in command
                )

                assert (
                    "--fail-pdf-profile-error"
                    in command
                )

                assert (
                    "--pdf-output-intent=/controlled/verification.icc"
                    in command
                )

            else:
                raise AssertionError(
                    "Unexpected output path"
                )

            source_paths = [
                Path(argument)
                for argument in command
                if (
                    argument.endswith(".html")
                    and not argument.startswith("--")
                )
            ]

            assert len(source_paths) == 1

            source_path = source_paths[0]

            assert source_path.exists()

            assert (
                source_path.read_text(
                    encoding="utf-8"
                )
                == request.html
            )

            command_output_path.write_bytes(
                b"%PDF-test"
            )

            return ProcessResult()

        with patch(
            "familybook.renderer."
            "prince_renderer_adapter."
            "subprocess.run",
            side_effect=fake_run,
        ):

            adapter = PrinceRendererAdapter()

            result = adapter.render(
                request
            )

            production_result = adapter.render(
                production_request
            )

        assert result.success is True
        assert result.output_path == str(
            output_path
        )
        assert result.exit_code == 0
        assert result.stdout == "Prince output"
        assert result.stderr == ""
        assert output_path.exists()

        assert production_result.success is True

        assert production_result.output_path == str(
            production_output_path
        )

        assert production_result.exit_code == 0
        assert production_result.stdout == "Prince output"
        assert production_result.stderr == ""
        assert production_output_path.exists()

    print(
        "[PASS] Prince Renderer Adapter"
    )


if __name__ == "__main__":

    main()