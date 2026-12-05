#!/usr/bin/env python3

"""
Publication Stylesheet Builder verification.
"""

from familybook.publisher.publication_stylesheet_builder import (
    PublicationStylesheetBuilder,
)
from familybook.theme.property_mapping import (
    ResolvedThemeProperty,
)


def main():

    theme_properties = (
        ResolvedThemeProperty(
            path="publication.text_sections.heading.font",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.HEADING_FONT"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="FONT",
            unit=None,
            classification=(
                "USER_CONFIGURABLE_SYSTEM_ENFORCED"
            ),
            value="Noto Sans Arabic",
        ),
        ResolvedThemeProperty(
            path="publication.text_sections.body.font",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_FONT"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="FONT",
            unit=None,
            classification=(
                "USER_CONFIGURABLE_SYSTEM_ENFORCED"
            ),
            value="Noto Sans Arabic",
        ),
        ResolvedThemeProperty(
            path="publication.text_sections.body.font_size",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_FONT_SIZE"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="NUMBER",
            unit="pt",
            classification=(
                "USER_CONFIGURABLE_SYSTEM_ENFORCED"
            ),
            value=12,
        ),
        ResolvedThemeProperty(
            path="publication.text_sections.body.font_weight",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_FONT_WEIGHT"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="STRING",
            unit=None,
            classification=(
                "USER_CONFIGURABLE_SYSTEM_ENFORCED"
            ),
            value="bold",
        ),
        ResolvedThemeProperty(
            path="publication.text_sections.body.color",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_COLOR"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="COLOR",
            unit=None,
            classification="USER_CONFIGURABLE",
            value="#222222",
        ),
        ResolvedThemeProperty(
            path="publication.text_sections.body.alignment",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_ALIGNMENT"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="ENUM",
            unit=None,
            classification="USER_CONFIGURABLE",
            value="right",
        ),
        ResolvedThemeProperty(
            path="publication.text_sections.body.line_spacing",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_LINE_SPACING"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="DECIMAL",
            unit=None,
            classification=(
                "USER_CONFIGURABLE_SYSTEM_ENFORCED"
            ),
            value=1.5,
        ),
        ResolvedThemeProperty(
            path="publication.text_sections.paragraph_spacing",
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.PARAGRAPH_SPACING"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="NUMBER",
            unit="mm",
            classification="USER_CONFIGURABLE",
            value=4,
        ),
        ResolvedThemeProperty(
            path=(
                "publication.text_sections.spacing."
                "section_top_margin"
            ),
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.SECTION_TOP_MARGIN"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="DECIMAL",
            unit="mm",
            classification=(
                "USER_CONFIGURABLE_SYSTEM_ENFORCED"
            ),
            value=10,
        ),
        ResolvedThemeProperty(
            path=(
                "publication.text_sections.spacing."
                "section_bottom_margin"
            ),
            code=(
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.SECTION_BOTTOM_MARGIN"
            ),
            property_group="PUBLICATION_ELEMENTS",
            data_type="DECIMAL",
            unit="mm",
            classification=(
                "USER_CONFIGURABLE_SYSTEM_ENFORCED"
            ),
            value=8,
        ),
    )

    stylesheet = (
        PublicationStylesheetBuilder()
        .build(theme_properties)
    )

    assert stylesheet == (
        ".dedication h1,"
        ".acknowledgements h1,"
        ".introduction h1,"
        ".explanatory-text h1{"
        "font-family:Noto Sans Arabic;"
        "}"
        ".dedication,"
        ".acknowledgements,"
        ".introduction,"
        ".explanatory-text{"
        "font-family:Noto Sans Arabic;"
        "font-size:12pt;"
        "font-weight:bold;"
        "color:#222222;"
        "text-align:right;"
        "line-height:1.5;"
        "margin-top:10mm;"
        "margin-bottom:8mm;"
        "}"
        ".dedication p,"
        ".acknowledgements p,"
        ".introduction p,"
        ".explanatory-text p{"
        "margin-bottom:4mm;"
        "}"
    )

    font_only_stylesheet = (
        PublicationStylesheetBuilder()
        .build(
            (
                theme_properties[1],
            )
        )
    )

    assert font_only_stylesheet == (
        ".dedication,"
        ".acknowledgements,"
        ".introduction,"
        ".explanatory-text{"
        "font-family:Noto Sans Arabic;"
        "}"
    )

    print(
        "[PASS] Publication Stylesheet Builder"
    )


if __name__ == "__main__":

    main()