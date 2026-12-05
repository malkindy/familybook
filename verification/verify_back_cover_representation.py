#!/usr/bin/env python3

"""
FB-11000 — Back Cover Representation Verification

Verify that the logical Back Cover is represented after
the Publication interior in renderer-facing HTML.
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


def main():

    print("=" * 70)
    print("FB-11000 — Back Cover Representation Verification")
    print("=" * 70)

    contents = (
        SimpleNamespace(
            content_type="TITLE",
            content_text="Family Book",
        ),
        SimpleNamespace(
            content_type="BACK_COVER_TEXT",
            content_text="Back Cover Text",
        ),
    )

    family_tree_content = FamilyTreeContent(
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

    assembly = PublicationAssemblyBuilder().build(
        publication_id=1,
        contents=contents,
        family_tree_content=family_tree_content,
        individual_index=(),
    )

    representation = (
        PublicationRepresentationBuilder().build(
            assembly
        )
    )

    html = representation.html

    front_marker = (
        '<section class="publication-front-cover">'
    )

    interior_marker = (
        '<section class="title-page">'
    )

    family_tree_marker = (
        'id="verification-family-tree"'
    )

    back_marker = (
        '<section class="publication-back-cover">'
    )

    assert front_marker in html
    assert interior_marker in html
    assert family_tree_marker in html
    assert back_marker in html

    print(
        "[PASS] Front Cover, interior, Family Tree, "
        "and Back Cover are represented"
    )

    assert "Back Cover Text" in html

    print(
        "[PASS] Publication-owned Back Cover "
        "text is represented"
    )

    front_position = html.index(
        front_marker
    )

    interior_position = html.index(
        interior_marker
    )

    family_tree_position = html.index(
        family_tree_marker
    )

    back_position = html.index(
        back_marker
    )

    assert (
        front_position
        < interior_position
        < family_tree_position
        < back_position
    )

    print(
        "[PASS] Back Cover occurs after "
        "the complete Publication interior"
    )


if __name__ == "__main__":
    main()