#!/usr/bin/env python3

"""
FB-12000 — References Publication Verification

Verify the logical References section contract.

This verification proves that:

- REFERENCES is a controlled Publication section type
- References participates in visible page numbering
- References is optional
- References is assembled after the Individual Index
- Publication-owned References content reaches HTML
- References occurs before the Back Cover
"""

from types import SimpleNamespace

from familybook.publisher.family_tree_content import (
    FamilyTreeContent,
)
from familybook.publisher.publication_assembly_builder import (
    PublicationAssemblyBuilder,
)
from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)
from familybook.publisher.publication_section import (
    PUBLICATION_SECTION_RULES,
    PublicationSectionType,
)


def separator():
    print("=" * 70)


def make_family_tree_content():

    return FamilyTreeContent(
        html="",
        stylesheet="",
        body_html=(
            '<div id="verification-family-tree">'
            "Family Tree"
            "</div>"
        ),
        family_ids=(),
        chunk_count=0,
        person_occurrences=(),
        page_width=297.0,
        page_height=210.0,
        footer_x=0.0,
        footer_y=0.0,
        footer_width=297.0,
        footer_height=0.0,
        chart_x=0.0,
        chart_y=0.0,
        chart_width=297.0,
        chart_height=210.0,
    )


def main():

    separator()
    print(
        "FB-12000 — References Publication Verification"
    )
    separator()

    # --------------------------------------------------
    # Section contract
    # --------------------------------------------------

    assert (
        PublicationSectionType.REFERENCES.value
        == "REFERENCES"
    )

    assert (
        PublicationSectionType.REFERENCES.visibly_numbered
        is True
    )

    references_rule = next(
        rule
        for rule in PUBLICATION_SECTION_RULES
        if (
            rule.section_type
            is PublicationSectionType.REFERENCES
        )
    )

    assert references_rule.content_type == "REFERENCES"
    assert references_rule.identity == "references"
    assert references_rule.required is False

    index_rule_position = next(
        index
        for index, rule
        in enumerate(PUBLICATION_SECTION_RULES)
        if (
            rule.section_type
            is PublicationSectionType.INDEX
        )
    )

    references_rule_position = next(
        index
        for index, rule
        in enumerate(PUBLICATION_SECTION_RULES)
        if (
            rule.section_type
            is PublicationSectionType.REFERENCES
        )
    )

    assert (
        references_rule_position
        > index_rule_position
    )

    print(
        "[PASS] References section contract "
        "and ordering are correct"
    )

    # --------------------------------------------------
    # Optional section behavior
    # --------------------------------------------------

    without_references = (
        PublicationAssemblyBuilder().build(
            publication_id=1,
            contents=(
                SimpleNamespace(
                    content_type="TITLE",
                    content_text="Family Book",
                ),
            ),
            family_tree_content=(
                make_family_tree_content()
            ),
            individual_index=(),
        )
    )

    assert all(
        section.section_type
        is not PublicationSectionType.REFERENCES
        for section in without_references.interior
    )

    print(
        "[PASS] References is omitted when "
        "Publication content is absent"
    )

    # --------------------------------------------------
    # Assembly
    # --------------------------------------------------

    contents = (
        SimpleNamespace(
            content_type="TITLE",
            content_text="Family Book",
        ),
        SimpleNamespace(
            content_type="REFERENCES",
            content_text=(
                "Reference One\n"
                "Reference Two"
            ),
        ),
        SimpleNamespace(
            content_type="BACK_COVER_TEXT",
            content_text="Back Cover Text",
        ),
    )

    assembly = PublicationAssemblyBuilder().build(
        publication_id=1,
        contents=contents,
        family_tree_content=(
            make_family_tree_content()
        ),
        individual_index=(),
    )

    section_types = tuple(
        section.section_type
        for section in assembly.interior
    )

    index_position = section_types.index(
        PublicationSectionType.INDEX
    )

    references_position = section_types.index(
        PublicationSectionType.REFERENCES
    )

    assert references_position > index_position

    references_section = (
        assembly.interior[references_position]
    )

    assert references_section.identity == "references"

    assert (
        references_section.content
        == "Reference One\nReference Two"
    )

    print(
        "[PASS] Publication-owned References "
        "content is assembled after Index"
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

    references_marker = (
        '<section class="references">'
    )

    back_cover_marker = (
        '<section class="publication-back-cover">'
    )

    assert references_marker in html
    assert "Reference One" in html
    assert "Reference Two" in html
    assert back_cover_marker in html

    references_html_position = html.index(
        references_marker
    )

    back_cover_position = html.index(
        back_cover_marker
    )

    assert (
        references_html_position
        < back_cover_position
    )

    print(
        "[PASS] References is represented "
        "before the Back Cover"
    )

    separator()
    print(
        "[PASS] FB-12000 References "
        "Publication contract verified"
    )
    separator()


if __name__ == "__main__":
    main()