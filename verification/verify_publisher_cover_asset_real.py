#!/usr/bin/env python3

"""
FB-11000 — Publisher Cover Asset Real Verification

Verify that the Publisher receives the real
Theme-controlled Front Cover background image
through the Project Theme asset resolution
boundary.
"""

from pathlib import Path

from dataclasses import replace

from familybook.db.project import Project
from familybook.application.publisher.publisher_service import (
    PublisherService,
)

from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)

def separator():
    print("=" * 70)


def main():

    separator()
    print(
        "FB-11000 — Publisher Cover Asset "
        "Real Verification"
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

        resolved = (
            assembly
            .cover
            .front_cover
            .background_image
        )

        expected = (
            Path(__file__)
            .resolve()
            .parent
            .parent
            / "resources"
            / "themes"
            / "assets"
            / "images"
            / "cover-background.png"
        ).resolve()

        assert resolved == expected
        
        representation = (
            PublicationRepresentationBuilder().build(
                assembly
            )
        )

        hidden_theme_properties = tuple(
            replace(
                property_,
                value=False,
            )
            if property_.code in (
                "PUBLICATION_ELEMENTS.COVER.TITLE_VISIBLE",
                "PUBLICATION_ELEMENTS.COVER.SUBTITLE_VISIBLE",
            )
            else property_
            for property_ in assembly.theme_properties
        )

        hidden_assembly = replace(
            assembly,
            theme_properties=hidden_theme_properties,
        )

        hidden_representation = (
            PublicationRepresentationBuilder().build(
                hidden_assembly
            )
        )

        assert (
            ".publication-front-cover-content h1{"
            "display:none;"
            in hidden_representation.html
        )

        assert (
            ".publication-front-cover-content p{"
            "display:none;"
            in hidden_representation.html
        )

        print(
            "[PASS] Front Cover title and subtitle "
            "can be hidden by Theme"
        )

        cover_background_color = next(
            property_.value
            for property_ in assembly.theme_properties
            if property_.code
            == "PUBLICATION_ELEMENTS.COVER.BACKGROUND_COLOR"
        )

        assert (
            f"background-color:{cover_background_color};"
            in representation.html
        )

        print(
            "[PASS] Front Cover representation "
            "contains background color"
        )
        
        assert (
            "@page publication-cover{"
            in representation.html
        )

        assert (
            "background-attachment:fixed bleed;"
            in representation.html
        )

        assert (
            "body{background:transparent;}"
            in representation.html
        )

        assert (
            'class="publication-front-cover" style='
            not in representation.html
        )

        print(
            "[PASS] Front Cover background uses "
            "page-level bleed rendering"
        )

        cover_border_visible = next(
            property_.value
            for property_ in assembly.theme_properties
            if property_.code
            == "PUBLICATION_ELEMENTS.COVER.BORDER_VISIBLE"
        )

        cover_border_width = next(
            property_.value
            for property_ in assembly.theme_properties
            if property_.code
            == "PUBLICATION_ELEMENTS.COVER.BORDER_WIDTH"
        )

        cover_border_style = next(
            property_.value
            for property_ in assembly.theme_properties
            if property_.code
            == "PUBLICATION_ELEMENTS.COVER.BORDER_STYLE"
        )

        cover_border_color = next(
            property_.value
            for property_ in assembly.theme_properties
            if property_.code
            == "PUBLICATION_ELEMENTS.COVER.BORDER_COLOR"
        )

        if cover_border_visible:
            assert (
                f"border:{cover_border_width}pt "
                f"{cover_border_style} "
                f"{cover_border_color};"
                in representation.html
            )
        else:
            assert (
                "border:none;"
                in representation.html
            )

        print(
            "[PASS] Front Cover representation "
            "contains Theme-controlled border"
        )

        cover_title_visible = next(
            property_.value
            for property_ in assembly.theme_properties
            if property_.code
            == "PUBLICATION_ELEMENTS.COVER.TITLE_VISIBLE"
        )

        cover_subtitle_visible = next(
            property_.value
            for property_ in assembly.theme_properties
            if property_.code
            == "PUBLICATION_ELEMENTS.COVER.SUBTITLE_VISIBLE"
        )

        if cover_title_visible:
            assert (
                ".publication-front-cover-content h1{"
                "display:none;"
                not in representation.html
            )

        if cover_subtitle_visible:
            assert (
                ".publication-front-cover-content p{"
                "display:none;"
                not in representation.html
            )

        print(
            "[PASS] Front Cover title and subtitle "
            "visibility follows Theme"
        )


        assert (
            'class="publication-front-cover"'
            in representation.html
        )

        assert (
            "<h1>"
            + assembly.cover.front_cover.content["title"]
            + "</h1>"
            in representation.html
        )

        assert (
            "<p>"
            + assembly.cover.front_cover.content["subtitle"]
            + "</p>"
            in representation.html
        )

        print(
            "[PASS] Front Cover contains "
            "Publication title and subtitle"
        )

        assert (
            expected.as_uri()
            in representation.html
        )

        print(
            "[PASS] Publication representation "
            "contains Front Cover"
        )

        print(
            "[PASS] Publisher Front Cover "
            "received resolved Theme background image"
        )

    finally:

        project.close_project()


if __name__ == "__main__":
    main()