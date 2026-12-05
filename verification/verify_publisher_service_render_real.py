#!/usr/bin/env python3

"""
Verify real publication rendering through PublisherService.
"""

from pathlib import Path

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)

from familybook.production.icc_resource_resolver import (
    ProductionIccResourceResolver,
)

def main():

    service = PublisherService(
        icc_resource_resolver=(
            ProductionIccResourceResolver(
                resource_directory=Path(
                    "resources/production/icc"
                ),
            )
        ),
    )
    service._project.open_project(
        "demo"
    )

    try:

        result = service.render_publication(
            project_name="demo",
            publication_id=1,
            renderer=PrinceRendererAdapter(),
        )
        print("Success   :", result.success)
        print("Exit Code :", result.exit_code)
        print("STDOUT    :", result.stdout)
        print("STDERR    :", result.stderr)
        assert result.success is True
        assert result.exit_code == 0

        pdf_path = Path(
            result.output_path
        )

        assert pdf_path.exists()
        assert pdf_path.stat().st_size > 0

        with pdf_path.open(
            "rb"
        ) as pdf_file:

            assert (
                pdf_file.read(5)
                == b"%PDF-"
            )

        print(
            "[PASS] PublisherService "
            "real publication rendering"
        )

        print(
            "Output:",
            pdf_path,
        )

        print(
            "PDF Size:",
            pdf_path.stat().st_size,
            "bytes",
        )

    finally:

        service._project.close_project()


if __name__ == "__main__":

    main()