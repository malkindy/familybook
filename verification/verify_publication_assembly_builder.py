#!/usr/bin/env python3

"""
Verify Publication Assembly Builder.

Stage 6 verification for Version 1 canonical
Publication assembly ordering and optional
section behaviour.
"""

from familybook.publisher.publication_assembly_builder import (
    PublicationAssemblyBuilder,
)
from familybook.publisher.publication_section import (
    PublicationSectionType,
)

from familybook.publisher.family_tree_content import (
    FamilyTreeContent,
)

class Content:
    """
    Minimal Publication Content test object.
    """

    def __init__(
        self,
        content_type,
        content_text,
    ):
        self.content_type = content_type
        self.content_text = content_text


def section_types(assembly):
    """
    Return the ordered interior section types.
    """

    return tuple(
        section.section_type
        for section in assembly.interior
    )


builder = PublicationAssemblyBuilder()


# ==========================================================
# Scenario 1
# Publication with all optional authored sections.
# ==========================================================

contents = (
    Content(
        "TITLE",
        "Family Book",
    ),
    Content(
        "SUBTITLE",
        "Al Kindi Family",
    ),
    Content(
        "DEDICATION",
        "Dedication",
    ),
    Content(
        "ACKNOWLEDGEMENTS",
        "Acknowledgements",
    ),
    Content(
        "INTRODUCTION",
        "Introduction",
    ),
    Content(
        "EXPLANATORY_TEXT",
        "Explanatory Text",
    ),
)

family_tree_content = FamilyTreeContent(
    html="<div>Family Tree</div>",
    stylesheet="TEST-STYLESHEET",
    body_html="TEST-BODY-HTML",
    family_ids=(
        "F-000001",
        "F-000002",
    ),
    chunk_count=2,
    person_occurrences=(),
)

individual_index = (
    "INDEX-ENTRY-1",
    "INDEX-ENTRY-2",
)
production_profile = object()

assembly = builder.build(
    publication_id=1,
    contents=contents,
    family_tree_content=(
        family_tree_content
    ),
    individual_index=(
        individual_index
    ),
    production_profile=production_profile,
)

assert assembly.production_profile is production_profile

expected = (
    PublicationSectionType.TITLE_PAGE,
    PublicationSectionType.DEDICATION,
    PublicationSectionType.ACKNOWLEDGEMENTS,
    PublicationSectionType.INTRODUCTION,
    PublicationSectionType.EXPLANATORY_TEXT,
    PublicationSectionType.FAMILY_TREE,
    PublicationSectionType.INDEX,
)

assert section_types(
    assembly
) == expected

family_tree_section = next(
    section
    for section in assembly.interior
    if section.section_type
    is PublicationSectionType.FAMILY_TREE
)

assert (
    family_tree_section.content
    is family_tree_content
)

index_section = next(
    section
    for section in assembly.interior
    if section.section_type
    is PublicationSectionType.INDEX
)

assert (
    index_section.content
    is individual_index
)

assert (
    family_tree_section.content.family_ids
    == (
        "F-000001",
        "F-000002",
    )
)

assert (
    family_tree_section.content.chunk_count
    == 2
)

# ==========================================================
# Scenario 2
# Publication without optional authored sections.
# ==========================================================

contents = (
    Content(
        "TITLE",
        "Family Book",
    ),
    Content(
        "SUBTITLE",
        "Al Kindi Family",
    ),
)

assembly = builder.build(
    publication_id=2,
    contents=contents,
)

assert assembly.cover.front_cover is not None
assert assembly.cover.back_cover is not None
assert (
    assembly.cover.front_cover.content[
        "title"
    ]
    == "Family Book"
)

assert (
    assembly.cover.front_cover.content[
        "subtitle"
    ]
    == "Al Kindi Family"
)

title_page = next(
    section
    for section in assembly.interior
    if section.section_type
    is PublicationSectionType.TITLE_PAGE
)

assert (
    title_page.content[
        "title"
    ]
    == "Family Book"
)

assert (
    title_page.content[
        "subtitle"
    ]
    == "Al Kindi Family"
)

expected = (
    PublicationSectionType.TITLE_PAGE,
    PublicationSectionType.FAMILY_TREE,
    PublicationSectionType.INDEX,
)

assert section_types(
    assembly
) == expected

# ==========================================================
# Scenario 3
# Publication with only required logical sections.
# ==========================================================

assembly = builder.build(
    publication_id=3,
    contents=(),
    family_tree_content=(
        family_tree_content
    ),
)

expected = (
    PublicationSectionType.TITLE_PAGE,
    PublicationSectionType.FAMILY_TREE,
    PublicationSectionType.INDEX,
)

assert section_types(
    assembly
) == expected

assert assembly.cover.front_cover is not None
assert assembly.cover.back_cover is not None

family_tree_section = next(
    section
    for section in assembly.interior
    if section.section_type
    is PublicationSectionType.FAMILY_TREE
)

assert (
    family_tree_section.content
    is family_tree_content
)

print(
    "[PASS] Publication Assembly Builder "
    "canonical section ordering"
)