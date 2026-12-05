#!/usr/bin/env python3

"""
FB-11000 — Back Cover Assembly Verification

Verify that PublicationAssemblyBuilder places Publication-owned
Back Cover text and independently resolved Back Cover artwork
into the logical Back Cover component.
"""

from pathlib import Path
from types import SimpleNamespace

from familybook.publisher.publication_assembly_builder import (
    PublicationAssemblyBuilder,
)


def main():

    print("=" * 70)
    print("FB-11000 — Back Cover Assembly Verification")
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

    back_cover_background = Path(
        "/controlled/theme/back-cover.png"
    )

    assembly = PublicationAssemblyBuilder().build(
        publication_id=1,
        contents=contents,
        back_cover_background_image=(
            back_cover_background
        ),
    )

    back_cover = assembly.cover.back_cover

    assert back_cover.content == {
        "text": "Back Cover Text",
    }

    print(
        "[PASS] Publication-owned Back Cover text "
        "entered logical Back Cover"
    )

    assert (
        back_cover.background_image
        == back_cover_background
    )

    print(
        "[PASS] Independent Back Cover artwork "
        "entered logical Back Cover"
    )

    assert assembly.cover.front_cover.content[
        "title"
    ] == "Family Book"

    print(
        "[PASS] Existing Front Cover assembly "
        "remains intact"
    )


if __name__ == "__main__":
    main()