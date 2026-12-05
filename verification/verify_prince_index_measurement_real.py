#!/usr/bin/env python3

"""
Verify Prince measurement of the real Individual Index.

This verification proves that the renderer can measure every
generated Index entry using its stable measurement identifier.
"""

from pathlib import Path

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)
from familybook.renderer.measurement_request import (
    MeasurementRequest,
)
from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)

from familybook.publisher.publication_section import (
    PublicationSectionType,
)

from familybook.publisher.index_paginator import (
    IndexPaginator,
)

publisher = PublisherService()

publisher._project.open_project(
    "demo"
)

try:

    assembly = publisher.build_publication_assembly(
        project_name="demo",
        publication_id=1,
    )

    representation = (
        PublicationRepresentationBuilder()
        .build_index_measurement(
            assembly
        )
    )


    index_section = next(
        section
        for section in assembly.interior
        if (
            section.section_type
            == PublicationSectionType.INDEX
        )
    )


    element_ids = tuple(
        f"index-entry-{number:04d}"
        for number in range(
            1,
            len(index_section.content) + 1,
        )
    )


    result = PrinceRendererAdapter().measure(
        MeasurementRequest(
        html=representation.html,
        element_ids=element_ids,
        base_url=(
            str(
                Path(
                    "verification/output"
                ).resolve()
            )
            + "/"
        ),
    )
    )


    assert result.success is True
    assert result.exit_code == 0

    assert len(result.boxes) == len(
        index_section.content
    )

    assert tuple(
        box.element_id
        for box in result.boxes
    ) == element_ids

    family_tree = next(
        section.content
        for section in assembly.interior
        if (
            section.section_type
            == PublicationSectionType.FAMILY_TREE
        )
    )

    entry_spacing = next(
        property_
        for property_ in assembly.theme_properties
        if (
            property_.code
            == "PUBLICATION_ELEMENTS.INDEX.ENTRY_SPACING"
        )
    )

    index_columns = next(
        property_
        for property_ in assembly.theme_properties
        if (
            property_.code
            == "PUBLICATION_ELEMENTS.INDEX.COLUMNS"
        )
    )

    assert entry_spacing.unit == "mm"

    points_per_mm = 72.0 / 25.4

    pagination = IndexPaginator().paginate(
        entries=index_section.content,
        measurements=result.boxes,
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

    final_representation = (
        PublicationRepresentationBuilder()
        .build(
            assembly,
            index_pagination=pagination,
        )
    )

    print(
        "Paginator pages       :",
        len(pagination.pages),
    )
    print(
        "Rendered index pages  :",
        final_representation.html.count(
            "class=\"individual-index-page\""
        ),
    )

    assert (
        final_representation.html.count(
            "class=\"individual-index-page\""
        )
        == len(pagination.pages)
    )

    assert (
        final_representation.html.count(
            "class=\"individual-index-column\""
        )
        == len(pagination.columns)
    )

    assert (
        final_representation.html.count(
            "class=\"index-entry\""
        )
        == len(index_section.content)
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
        "First Column Entries:",
        len(pagination.columns[0].entries),
    )

    print(
        "Final Column Entries:",
        len(pagination.columns[-1].entries),
    )

    print(
        "Index Entries:",
        len(index_section.content),
    )

    print(
        "Measured Boxes:",
        len(result.boxes),
    )

    print(
        "First:",
        result.boxes[0],
    )

    print(
        "Last:",
        result.boxes[-1],
    )

    print(
        "[PASS] Real Prince Index measurement"
    )
finally:

    publisher._project.close_project()