#!/usr/bin/env python3

"""
============================================================
Layout Service Verification

Verifies that the application-level LayoutService
can build the real Publication Graph through the
Project component.

============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    print()
    print("=" * 60)
    print("Layout Service Verification")
    print("=" * 60)
    print()

    print(
        f"Persons  : "
        f"{len(publication.persons)}"
    )

    print(
        f"Families : "
        f"{len(publication.families)}"
    )

    assert len(
        publication.persons
    ) == 124

    assert len(
        publication.families
    ) == 31

    print()
    print(
        "[PASS] LayoutService built the "
        "Publication Graph through Project."
    )


if __name__ == "__main__":
    main()