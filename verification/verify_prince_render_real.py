#!/usr/bin/env python3

"""
FB-9100 Stage 10 real Prince rendering verification.

Builds the real demo Publication representation and renders it
to PDF through Prince.
"""

from pathlib import Path

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)
from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)
from familybook.renderer.rendering_request import (
    RenderingRequest,
)


OUTPUT_PATH = Path(
    "verification/output/"
    "familybook_publication_real.pdf"
)


def main():

    service = PublisherService()

    service._project.open_project(
        "demo"
    )

    try:

        assembly = (
            service.build_publication_assembly(
                project_name="demo",
                publication_id=1,
            )
        )

        representation = (
            PublicationRepresentationBuilder()
            .build(
                assembly
            )
        )

        request = RenderingRequest(
            publication_id=(
                representation.publication_id
            ),
            html=representation.html,
            production_profile=(
                representation.production_profile
            ),
            output_path=str(
                OUTPUT_PATH
            ),
            output_intent_path=str(
                Path(
                    "resources/production/icc/PSOcoated_v3.icc"
                ).resolve()
            ),
            base_path=(
                str(
                    OUTPUT_PATH.parent.resolve()
                )
                + "/"
            ),
        )

        result = (
            PrinceRendererAdapter()
            .render(
                request
            )
        )

        assert result.success is True, (
            f"Prince rendering failed: {result.stderr}"
        )
        assert result.exit_code == 0, result.stderr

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
            "[PASS] FB-9100 Stage 10 real "
            "Prince rendering"
        )

        print(
            "Publication ID:",
            representation.publication_id,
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

        print(
            "Prince Exit Code:",
            result.exit_code,
        )

        if result.stdout:

            print(
                "Prince stdout:"
            )

            print(
                result.stdout
            )

        if result.stderr:

            print(
                "Prince stderr:"
            )

            print(
                result.stderr
            )

    finally:

        service._project.close_project()


if __name__ == "__main__":

    main()