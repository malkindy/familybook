#!/usr/bin/env python3

"""
Verify LayoutService publication-generation boundary.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)


def main():

    service = LayoutService()

    publication = service.generate_publication(
        "demo"
    )

    preview = service.generate_html_preview(
        "demo"
    )

    assert publication.html == preview.html

    assert (
        publication.family_ids
        == preview.family_ids
    )

    assert (
        publication.chunk_count
        == preview.chunk_count
    )

    assert (
        publication.person_occurrences
        == preview.person_occurrences
    )

    print(
        "[PASS] LayoutService publication boundary"
    )

    print(
        "Families:",
        len(publication.family_ids),
    )

    print(
        "Chunks:",
        publication.chunk_count,
    )

    print(
        "Person occurrences:",
        len(publication.person_occurrences),
    )


if __name__ == "__main__":
    main()