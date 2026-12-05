#!/usr/bin/env python3

"""
FB-11000 — Back Cover Stylesheet Verification

Verify that the Publisher represents the logical
Back Cover using the independent Theme-controlled
Back Cover presentation contract.

This verification covers:

- independent Back Cover named page
- Theme-controlled background color
- full-bleed page-level background artwork
- Theme-controlled border
- Theme-controlled text typography
- Theme-controlled text visibility
- preservation of the existing Front Cover
"""

from dataclasses import replace
from pathlib import Path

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
        "FB-11000 — Back Cover Stylesheet Verification"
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

        representation = (
            PublicationRepresentationBuilder().build(
                assembly
            )
        )

        # --------------------------------------------------
        # Independent Back Cover page
        # --------------------------------------------------

        assert (
            ".publication-back-cover{"
            "page:publication-back-cover;"
            in representation.html
        )

        assert (
            "@page publication-back-cover{"
            in representation.html
        )

        assert (
            "@page publication-cover{"
            in representation.html
        )

        print(
            "[PASS] Back Cover uses an independent "
            "named page"
        )

        # --------------------------------------------------
        # Background color
        # --------------------------------------------------

        background_color = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "BACKGROUND_COLOR"
            ),
        )

        assert (
            "@page publication-back-cover{"
            "margin:0;"
            f"background-color:{background_color};"
            in representation.html
        )

        print(
            "[PASS] Back Cover background color "
            "follows Theme"
        )

        # --------------------------------------------------
        # Independent full-bleed background artwork
        # --------------------------------------------------

        test_background = Path(
            "/controlled/theme/back-cover.png"
        )

        test_back_cover = replace(
            assembly.cover.back_cover,
            background_image=test_background,
        )

        test_cover = replace(
            assembly.cover,
            back_cover=test_back_cover,
        )

        artwork_assembly = replace(
            assembly,
            cover=test_cover,
        )

        artwork_representation = (
            PublicationRepresentationBuilder().build(
                artwork_assembly
            )
        )

        expected_uri = test_background.as_uri()

        assert (
            f"background-image:url({expected_uri});"
            in artwork_representation.html
        )

        assert (
            "background-attachment:fixed bleed;"
            in artwork_representation.html
        )

        assert (
            'class="publication-back-cover" style='
            not in artwork_representation.html
        )

        print(
            "[PASS] Back Cover artwork uses "
            "page-level full-bleed rendering"
        )

        # --------------------------------------------------
        # Border
        # --------------------------------------------------

        border_visible = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "BORDER_VISIBLE"
            ),
        )

        border_width = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "BORDER_WIDTH"
            ),
        )

        border_style = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "BORDER_STYLE"
            ),
        )

        border_color = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "BORDER_COLOR"
            ),
        )

        if border_visible:
            assert (
                f"border:{border_width}pt "
                f"{border_style} "
                f"{border_color};"
                in representation.html
            )
        else:
            assert (
                "border:none;"
                in representation.html
            )

        print(
            "[PASS] Back Cover border follows Theme"
        )

        # --------------------------------------------------
        # Text typography
        # --------------------------------------------------

        text_font = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "TEXT_FONT"
            ),
        )

        text_font_size = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "TEXT_FONT_SIZE"
            ),
        )

        text_font_weight = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "TEXT_FONT_WEIGHT"
            ),
        )

        text_color = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "TEXT_COLOR"
            ),
        )

        text_alignment = property_value(
            assembly,
            (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "TEXT_ALIGNMENT"
            ),
        )

        assert (
            ".publication-back-cover-content p{"
            in representation.html
        )

        assert (
            f"font-family:{text_font};"
            in representation.html
        )

        assert (
            f"font-size:{text_font_size}pt;"
            in representation.html
        )

        assert (
            f"font-weight:{text_font_weight};"
            in representation.html
        )

        assert (
            f"color:{text_color};"
            in representation.html
        )

        assert (
            f"text-align:{text_alignment};"
            in representation.html
        )

        print(
            "[PASS] Back Cover text presentation "
            "follows Theme"
        )

        # --------------------------------------------------
        # Text visibility
        # --------------------------------------------------

        hidden_theme_properties = tuple(
            replace(
                property_,
                value=False,
            )
            if property_.code
            == (
                "PUBLICATION_ELEMENTS.COVER.BACK."
                "TEXT_VISIBLE"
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
            ".publication-back-cover-content p{"
            "display:none;"
            in hidden_representation.html
        )

        print(
            "[PASS] Back Cover text can be hidden "
            "by Theme"
        )

        # --------------------------------------------------
        # Existing Front Cover remains represented
        # --------------------------------------------------

        assert (
            ".publication-front-cover{"
            "page:publication-cover;"
            in representation.html
        )

        assert (
            'class="publication-front-cover"'
            in representation.html
        )

        print(
            "[PASS] Existing Front Cover remains intact"
        )

        separator()
        print(
            "[PASS] Back Cover stylesheet contract verified"
        )

    finally:

        project.close_project()


if __name__ == "__main__":
    main()