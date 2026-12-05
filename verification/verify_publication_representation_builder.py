#!/usr/bin/env python3

"""
Publication Representation Builder verification.
"""

from familybook.publisher.cover_assembly import (
    CoverAssembly,
    CoverComponent,
)
from familybook.publisher.publication_assembly import (
    PublicationAssembly,
)
from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)

from familybook.publisher.family_tree_content import (
    FamilyTreeContent,
)
from familybook.publisher.publication_section import (
    PublicationSection,
    PublicationSectionType,
)

from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)

from familybook.theme.property_mapping import (
    ResolvedThemeProperty,
)

from familybook.publisher.index_column import (
    IndexColumn,
)
from familybook.publisher.index_page import (
    IndexPage,
)
from familybook.publisher.index_pagination import (
    IndexPagination,
)

def main():

    assembly = PublicationAssembly(
        publication_id=7,
        theme_properties=(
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
                path="page.margins.top",
                code="PAGE.MARGIN_TOP",
                property_group="PAGE",
                data_type="DECIMAL",
                unit="mm",
                classification=(
                    "USER_CONFIGURABLE_SYSTEM_ENFORCED"
                ),
                value=15.0,
            ),
            ResolvedThemeProperty(
                path="page.margins.bottom",
                code="PAGE.MARGIN_BOTTOM",
                property_group="PAGE",
                data_type="DECIMAL",
                unit="mm",
                classification=(
                    "USER_CONFIGURABLE_SYSTEM_ENFORCED"
                ),
                value=15.0,
            ),
            ResolvedThemeProperty(
                path="page.margins.inside",
                code="PAGE.MARGIN_INSIDE",
                property_group="PAGE",
                data_type="DECIMAL",
                unit="mm",
                classification=(
                    "USER_CONFIGURABLE_SYSTEM_ENFORCED"
                ),
                value=15.0,
            ),
            ResolvedThemeProperty(
                path="page.margins.outside",
                code="PAGE.MARGIN_OUTSIDE",
                property_group="PAGE",
                data_type="DECIMAL",
                unit="mm",
                classification=(
                    "USER_CONFIGURABLE_SYSTEM_ENFORCED"
                ),
                value=15.0,
            ),
        ),
        cover=CoverAssembly(
            front_cover=CoverComponent(),
            back_cover=CoverComponent(),
        ),
        interior=(
            PublicationSection(
                section_type=(
                    PublicationSectionType.TITLE_PAGE
                ),
                content={
                    "title": "Test Publication",
                    "subtitle": "Test Subtitle",
                },
                identity="title-page",
            ),
            PublicationSection(
                section_type=(
                    PublicationSectionType.DEDICATION
                ),
                content="Test Dedication",
                identity="dedication",
            ),
            PublicationSection(
                section_type=(
                    PublicationSectionType.ACKNOWLEDGEMENTS
                ),
                content="Test Acknowledgements",
                identity="acknowledgements",
            ),
            PublicationSection(
                section_type=(
                    PublicationSectionType.INTRODUCTION
                ),
                content="Test Introduction",
                identity="introduction",
            ),
            PublicationSection(
                section_type=(
                    PublicationSectionType.EXPLANATORY_TEXT
                ),
                content="Test Explanatory Text",
                identity="explanatory-text",
            ),
            PublicationSection(
                section_type=(
                    PublicationSectionType.FAMILY_TREE
                ),
                content=FamilyTreeContent(
                    html="FULL-LAYOUT-HTML",
                    stylesheet="LAYOUT-STYLESHEET",
                    body_html=(
                        "<div>"
                        "<span id=\"person-P-1-1\">Person One A</span>"
                        "<span id=\"person-P-1-2\">Person One B</span>"
                        "<span id=\"person-P-2-1\">Person Two</span>"
                        "</div>"
                    ),
                    page_width=297.0,
                    page_height=210.0,
                    chart_x=20.0,
                    chart_y=15.0,
                    chart_width=262.0,
                    chart_height=170.0,
                    footer_x=15.0,
                    footer_y=185.0,
                    footer_width=262.0,
                    footer_height=10.0,
                    family_ids=("F-1",),
                    chunk_count=1,
                    person_occurrences=(),
                ),
            ),
            PublicationSection(
                section_type=(
                    PublicationSectionType.INDEX
                ),
                content=(
                    PersonIndexEntry(
                        person_id="P-1",
                        person_number="0001",
                        display_name="Person One",
                        destinations=(
                            "person-P-1-1",
                            "person-P-1-2",
                        ),
                    ),
                    PersonIndexEntry(
                        person_id="P-2",
                        person_number="0002",
                        display_name="Person Two",
                        destinations=(
                            "person-P-2-1",
                        ),
                    ),
                ),
                identity="individual-index",
            ),
        ),
    )

    representation = (
        PublicationRepresentationBuilder()
        .build(assembly)
    )

    assert representation.publication_id == 7
    assert (
        representation.production_profile
        is assembly.production_profile
    )
    assert (
        "<title>Test Publication</title>"
        in representation.html
    )

    index_entries = next(
        section.content
        for section in assembly.interior
        if (
            section.section_type
            is PublicationSectionType.INDEX
        )
    )

    explicit_pagination = IndexPagination(
        columns=(
            IndexColumn(
                entries=(
                    index_entries[0],
                )
            ),
            IndexColumn(
                entries=(
                    index_entries[1],
                )
            ),
        ),
        pages=(
            IndexPage(
                columns=(
                    IndexColumn(
                        entries=(
                            index_entries[0],
                        )
                    ),
                    IndexColumn(
                        entries=(
                            index_entries[1],
                        )
                    ),
                )
            ),
        ),
    )

    explicit_representation = (
        PublicationRepresentationBuilder()
        .build(
            assembly,
            index_pagination=explicit_pagination,
        )
    )

    assert (
        "<section class=\"individual-index-page\">"
        in explicit_representation.html
    )

    assert (
        explicit_representation.html.count(
            "class=\"individual-index-column\""
        )
        == 2
    )

    assert (
        "id=\"index-entry-0001\""
        in explicit_representation.html
    )

    assert (
        "id=\"index-entry-0002\""
        in explicit_representation.html
    )

    assert (
        "href=\"#person-P-1-1\""
        in explicit_representation.html
    )

    assert (
        "href=\"#person-P-2-1\""
        in explicit_representation.html
    )

    print(
        "[PASS] Publication Representation Builder"
    )


if __name__ == "__main__":

    main()