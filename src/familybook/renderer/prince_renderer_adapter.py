import json
import subprocess
from pathlib import Path
from tempfile import NamedTemporaryFile

from familybook.renderer.renderer_adapter import (
    RendererAdapter,
)
from familybook.renderer.rendering_request import (
    RenderingRequest,
)
from familybook.renderer.rendering_result import (
    RenderingResult,
)

from familybook.renderer.measurement_request import (
    MeasurementRequest,
)
from familybook.renderer.measurement_result import (
    MeasurementBox,
    MeasurementResult,
)

class PrinceRendererAdapter(RendererAdapter):
    """
    Renderer Adapter for Prince.

    Prince-specific process execution is contained entirely
    within this adapter.
    """

    def __init__(
        self,
        executable: str = "prince",
    ):
        self._executable = executable

    def measure(
        self,
        request: MeasurementRequest,
    ) -> MeasurementResult:

        measurement_script = (
            "Prince.trackBoxes = true;\n"
            "Prince.addEventListener(\n"
            "    \"complete\",\n"
            "    function() {\n"
            "        var ids = "
            + json.dumps(
                list(request.element_ids)
            )
            + ";\n"
            "        var measurements = [];\n"
            "\n"
            "        for (\n"
            "            var i = 0;\n"
            "            i < ids.length;\n"
            "            ++i\n"
            "        ) {\n"
            "            var element =\n"
            "                document.getElementById(\n"
            "                    ids[i]\n"
            "                );\n"
            "\n"
            "            if (!element) {\n"
            "                continue;\n"
            "            }\n"
            "\n"
            "            var boxes =\n"
            "                element.getPrinceBoxes();\n"
            "\n"
            "            if (boxes.length === 0) {\n"
            "                continue;\n"
            "            }\n"
            "\n"
            "            var box = boxes[0];\n"
            "\n"
            "            measurements.push({\n"
            "                element_id: ids[i],\n"
            "                page_number: box.pageNum,\n"
            "                x: box.x,\n"
            "                y: box.y,\n"
            "                width: box.w,\n"
            "                height: box.h\n"
            "            });\n"
            "        }\n"
            "\n"
            "        console.log(\n"
            "            \"FAMILYBOOK_MEASUREMENTS=\" +\n"
            "            JSON.stringify(\n"
            "                measurements\n"
            "            )\n"
            "        );\n"
            "    },\n"
            "    false\n"
            ");\n"
        )

        with NamedTemporaryFile(
            mode="w",
            suffix=".html",
            encoding="utf-8",
            delete=False,
        ) as html_file:

            html_file.write(
                request.html
            )

            html_path = Path(
                html_file.name
            )

        with NamedTemporaryFile(
            mode="w",
            suffix=".js",
            encoding="utf-8",
            delete=False,
        ) as script_file:

            script_file.write(
                measurement_script
            )

            script_path = Path(
                script_file.name
            )

        command = [
            self._executable,
            "--javascript",
            f"--script={script_path}",
        ]

        if request.base_url is not None:
            command.extend(
                [
                    "--baseurl",
                    request.base_url,
                ]
            )

        with NamedTemporaryFile(
            suffix=".pdf",
            delete=False,
        ) as pdf_file:

            measurement_pdf_path = Path(
                pdf_file.name
            )

        command.extend(
            [
                str(html_path),
                "-o",
                str(measurement_pdf_path),
            ]
        )

        try:

            process = subprocess.run(
                command,
                capture_output=True,
                text=True,
            )

            boxes = ()

            prefix = "FAMILYBOOK_MEASUREMENTS="

            for line in process.stdout.splitlines():

                if line.startswith(prefix):

                    payload = json.loads(
                        line[
                            len(prefix):
                        ]
                    )

                    boxes = tuple(
                        MeasurementBox(
                            element_id=item[
                                "element_id"
                            ],
                            page_number=item[
                                "page_number"
                            ],
                            x=item["x"],
                            y=item["y"],
                            width=item["width"],
                            height=item["height"],
                        )
                        for item in payload
                    )

                    break

            return MeasurementResult(
                success=(
                    process.returncode == 0
                ),
                boxes=boxes,
                exit_code=process.returncode,
                stdout=process.stdout,
                stderr=process.stderr,
            )

        finally:

            html_path.unlink(
                missing_ok=True
            )

            script_path.unlink(
                missing_ok=True
            )

            measurement_pdf_path.unlink(
                missing_ok=True
            )

    def render(
        self,
        request: RenderingRequest,
    ) -> RenderingResult:

        output_path = Path(
            request.output_path
        )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with NamedTemporaryFile(
            mode="w",
            suffix=".html",
            encoding="utf-8",
            delete=False,
        ) as source_file:

            source_file.write(
                request.html
            )

            source_path = Path(
                source_file.name
            )

        production_options = []

        if request.production_profile is not None:

            pdf_standard = next(
                (
                    value.value_text
                    for value
                    in request.production_profile.values
                    if value.code == "PDF_STANDARD"
                ),
                None,
            )

            if pdf_standard is not None:
                production_options.extend(
                    [
                        f"--pdf-profile={pdf_standard}",
                        "--fail-pdf-profile-error",
                    ]
                )

        if request.output_intent_path is not None:
            production_options.append(
                (
                    "--pdf-output-intent="
                    f"{request.output_intent_path}"
                )
            )

        try:

            process = subprocess.run(
                (
                    self._executable,
                    *production_options,
                    *(
                        (
                            f"--baseurl={request.base_path}",
                        )
                        if request.base_path
                        else ()
                    ),
                    str(source_path),
                    "-o",
                    str(output_path),
                ),
                capture_output=True,
                text=True,
                check=False,
            )

            return RenderingResult(
                success=(
                    process.returncode == 0
                    and output_path.exists()
                ),
                output_path=str(
                    output_path
                ),
                exit_code=process.returncode,
                stdout=process.stdout,
                stderr=process.stderr,
            )

        finally:

            source_path.unlink(
                missing_ok=True
            )