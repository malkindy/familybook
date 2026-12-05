#!/usr/bin/env python3

"""
FB-12000 — References Stylesheet Verification

Verify that References presentation is controlled
through the Theme property contract.

This verification covers:

- References has its own stylesheet contract
- References uses flexible column geometry
- Active Theme provides the configured column count
- References begins on a new page
- Existing publication representation remains intact
"""

from familybook.db.project import Project
from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)


def separator():
    print("=" * 70)


def property_value(assembly, code):
    return next(
        property_.value
        for property_ in assembly.theme_properties
        if property_.code == code
    )


def main():

    separator()
    print(
        "FB-12000 — References Stylesheet Verification"
    )
    separator()

    project = Project()
    project.open_project(
        "demo"
    )

    try:

        service = PublisherService(
            project
        )

        assembly = (
            service.build_publication_assembly(
                "demo",
                1,
            )
        )

        # --------------------------------------------------
        # Theme property
        # --------------------------------------------------

        column_count = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS."
                "REFERENCES.COLUMN_COUNT"
            ),
        )

        assert isinstance(column_count, int) and column_count >= 1

        print(
            f"[PASS] Active Theme resolves "
            f"References column count to {column_count}"
        )

        # --------------------------------------------------
        # Representation
        # --------------------------------------------------

        representation = (
            PublicationRepresentationBuilder().build(
                assembly
            )
        )

        html = representation.html

        family_tree_content = next(
            section.content
            for section in assembly.interior
            if section.identity == "family-tree"
        )

        assert (
            ".references-page{"
            "break-before:page;"
            in html
        )

        print(
            "[PASS] References begins on a new page"
        )

        assert (
            ".references-page{"
            "break-before:page;"
            "position:relative;"
            f"width:{family_tree_content.page_width}mm;"
            f"height:{family_tree_content.page_height}mm;"
            in html
        )

        assert (
            ".references-chart{"
            "position:absolute;"
            in html
        )

        assert (
            f"left:{family_tree_content.chart_x}mm;"
            f"top:{family_tree_content.chart_y}mm;"
            f"width:{family_tree_content.chart_width}mm;"
            f"height:{family_tree_content.chart_height}mm;"
            "direction:rtl;"
            "text-align:right;"
            in html
        )

        print(
            "[PASS] References uses bounded publication "
            "content geometry"
        )

        print(
            "[PASS] References uses RTL presentation"
        )

        assert (
            f"font-family:{property_value(assembly, 'PUBLICATION_ELEMENTS.TEXT_SECTIONS.BODY_FONT')};"
            in html
        )

        print(
            "[PASS] References uses Publication body font"
        )

        assert (
            ".references-column{"
            "flex:1 1 0;"
            "min-width:0;"
            "}"
            in html
        )

        print(
            "[PASS] References uses flexible "
            "column geometry"
        )

        # --------------------------------------------------
        # References pagination geometry
        # --------------------------------------------------

        assert (
            ".references-chart{"
            "position:absolute;"
            "display:flex;"
            "flex-direction:column;"
            in html
        )

        assert (
            ".references-chart h2{"
            "flex:0 0 auto;"
            in html
        )

        assert (
            ".references-columns{"
            "display:flex;"
            "flex-direction:row-reverse;"
            "flex:1 1 auto;"
            "min-height:0;"
            "width:100%;"
            in html
        )

        print(
            "[PASS] References heading and columns "
            "share bounded chart geometry"
        )

        assert (
            ".reference-entry{"
            "margin-bottom:0;"
            "position:relative;"
            "padding-right:2.5mm;"
            "}"
            ".reference-entry::before{"
            "content:'\\2022';"
            "position:absolute;"
            "right:0;"
            "top:0;"
            "}"
            in html
        )

        assert (
            ".reference-entry:not(:last-child){"
            in html
        )

        assert (
            ".reference-entry p{"
            "margin:0;"
            "}"
            in html
        )

        print(
            "[PASS] References entry spacing matches "
            "paginator geometry"
        )

        assert (
            ".references h2,"
            ".references-chart h2{"
            "margin:0;"
            "}"
            in html
        )

        print(
            "[PASS] References heading margins are "
            "explicitly controlled"
        )

        # --------------------------------------------------
        # Existing publication presentation
        # --------------------------------------------------

        assert (
            ".publication-front-cover"
            in html
        )

        assert (
            ".publication-back-cover"
            in html
        )

        print(
            "[PASS] Existing Front and Back Cover "
            "presentation remains intact"
        )

        separator()
        print(
            "[PASS] FB-12000 References "
            "stylesheet contract verified"
        )
        separator()

    finally:

        project.close_project()


if __name__ == "__main__":
    main()