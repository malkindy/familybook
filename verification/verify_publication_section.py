#!/usr/bin/env python3

"""
Verify Publisher PublicationSection runtime model.
"""

from familybook.publisher.publication_section import (
    PublicationSection,
    PublicationSectionType,
)


def main():

    section = PublicationSection(
        section_type=PublicationSectionType.INTRODUCTION,
        content="Introduction text",
        identity="introduction",
        destination="INTRODUCTION",
    )

    assert (
        section.section_type
        == PublicationSectionType.INTRODUCTION
    )

    assert section.content == "Introduction text"
    assert section.identity == "introduction"
    assert section.destination == "INTRODUCTION"

    print(
        "[PASS] Publisher PublicationSection runtime model"
    )


if __name__ == "__main__":
    main()