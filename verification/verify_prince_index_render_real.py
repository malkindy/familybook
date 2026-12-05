#!/usr/bin/env python3

"""
Verify real two-pass Individual Index rendering through Prince.
"""

from pathlib import Path

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.index_paginator import (
    IndexPaginator,
)
from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)
from familybook.publisher.publication_section import (
    PublicationSectionType,
)
from familybook.renderer.measurement_request import (
    MeasurementRequest,
)
from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)
from familybook.renderer.rendering_request import (
    RenderingRequest,
)


OUTPUT_PATH = Path(
    "verification/output/"
    "familybook_publication_index_real.pdf"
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

        builder = (
            PublicationRepresentationBuilder()
        )

        measurement_representation = (
            builder.build_index_measurement(
                assembly
            )
        )

        index_section = next(
            section
            for section in assembly.interior
            if (
                section.section_type
                is PublicationSectionType.INDEX
            )
        )

        family_tree = next(
            section.content
            for section in assembly.interior
            if (
                section.section_type
                is PublicationSectionType.FAMILY_TREE
            )
        )

        entry_spacing = next(
            property_
            for property_ in assembly.theme_properties
            if (
                property_.code
                == (
                    "PUBLICATION_ELEMENTS."
                    "INDEX.ENTRY_SPACING"
                )
            )
        )

        index_columns = next(
            property_
            for property_ in assembly.theme_properties
            if (
                property_.code
                == (
                    "PUBLICATION_ELEMENTS."
                    "INDEX.COLUMNS"
                )
            )
        )

        element_ids = tuple(
            f"index-entry-{number:04d}"
            for number in range(
                1,
                len(index_section.content) + 1,
            )
        )

        renderer = PrinceRendererAdapter()

        measurement_result = (
            renderer.measure(
                MeasurementRequest(
                    html=(
                        measurement_representation.html
                    ),
                    element_ids=element_ids,
                    base_url=(
                        str(
                            OUTPUT_PATH.parent.resolve()
                        )
                        + "/"
                    ),
                )
            )
        )

        assert measurement_result.success is True
        assert measurement_result.exit_code == 0

        points_per_mm = 72.0 / 25.4

        pagination = (
            IndexPaginator()
            .paginate(
                entries=index_section.content,
                measurements=(
                    measurement_result.boxes
                ),
                column_height_points=(
                    family_tree.chart_height
                    * points_per_mm
                ),
                entry_spacing_points=(
                    float(entry_spacing.value)
                    * points_per_mm
                ),
                columns_per_page=int(
                    index_columns.value
                ),
            )
        )

        final_representation = (
            builder.build(
                assembly,
                index_pagination=pagination,
            )
        )

        request = RenderingRequest(
            publication_id=(
                final_representation.publication_id
            ),
            html=final_representation.html,
            production_profile=(
                final_representation.production_profile
            ),
            output_path=str(
                OUTPUT_PATH
            ),
            base_path=(
                str(
                    OUTPUT_PATH.parent.resolve()
                )
                + "/"
            ),
        )

        result = renderer.render(
            request
        )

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
            "[PASS] Real two-pass "
            "Individual Index rendering"
        )

        print(
            "Packed Columns:",
            len(pagination.columns),
        )

        print(
            "Packed Pages:",
            len(pagination.pages),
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