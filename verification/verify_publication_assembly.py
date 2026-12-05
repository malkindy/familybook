#!/usr/bin/env python3

"""
Verify Publisher PublicationAssembly runtime model.
"""

from familybook.publisher.cover_assembly import (
    CoverAssembly,
    CoverComponent,
)
from familybook.publisher.publication_assembly import (
    PublicationAssembly,
)
from familybook.publisher.publication_section import (
    PublicationSection,
    PublicationSectionType,
)


def main():

    cover = CoverAssembly(
        front_cover=CoverComponent(),
        back_cover=CoverComponent(),
    )

    interior = (
        PublicationSection(
            section_type=PublicationSectionType.TITLE_PAGE,
            identity="title-page",
        ),
        PublicationSection(
            section_type=PublicationSectionType.FAMILY_TREE,
            identity="family-tree",
        ),
        PublicationSection(
            section_type=PublicationSectionType.INDEX,
            identity="index",
        ),
    )

    assembly = PublicationAssembly(
        publication_id=2,
        cover=cover,
        interior=interior,
    )

    assert assembly.publication_id == 2
    assert assembly.cover is cover
    assert assembly.section_count == 3

    assert (
        assembly.interior[0].section_type
        == PublicationSectionType.TITLE_PAGE
    )

    assert (
        assembly.interior[1].section_type
        == PublicationSectionType.FAMILY_TREE
    )

    assert (
        assembly.interior[2].section_type
        == PublicationSectionType.INDEX
    )

    print(
        "[PASS] Publisher PublicationAssembly runtime model"
    )


if __name__ == "__main__":
    main()