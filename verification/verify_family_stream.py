#!/usr/bin/env python3

"""
Family Stream Verification.

Verifies the immutable FamilyStream model using
real Families from the demo Publication.

This does not verify Family-stream ordering policy.
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.structure.family_stream import (
    FamilyStream,
)


def separator():
    print("=" * 70)


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    families = list(
        publication.families.values()
    )

    test_families = tuple(
        families[:3]
    )

    stream = FamilyStream(
        families=test_families
    )

    separator()
    print("FAMILY STREAM MODEL VERIFICATION")
    separator()

    print()
    print(
        f"Family Count : "
        f"{stream.family_count}"
    )

    print()
    print("Family IDs")
    print("-" * 70)

    for family_id in stream.family_ids:
        print(family_id)

    assert stream.family_count == 3

    assert stream.family_ids == tuple(
        family.publication_id
        for family in test_families
    )

    assert stream.families == test_families

    print()
    separator()
    print(
        "[PASS] Family Stream model created successfully."
    )
    separator()
    print()


if __name__ == "__main__":
    main()