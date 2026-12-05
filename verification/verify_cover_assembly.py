#!/usr/bin/env python3

"""
Verify Publisher CoverAssembly runtime model.
"""

from familybook.publisher.cover_assembly import (
    CoverAssembly,
    CoverComponent,
)


def main():

    front_cover = CoverComponent(
        content={
            "title": "بسم الله الرحمن الرحيم",
            "subtitle": "سجل الأسرة التجريبية",
        }
    )

    back_cover = CoverComponent(
        content={
            "text": "Back cover text",
        }
    )

    cover = CoverAssembly(
        front_cover=front_cover,
        back_cover=back_cover,
    )

    assert cover.front_cover is front_cover
    assert cover.back_cover is back_cover

    assert cover.front_cover.content[
        "title"
    ] == "بسم الله الرحمن الرحيم"

    assert cover.back_cover.content[
        "text"
    ] == "Back cover text"

    print(
        "[PASS] Publisher CoverAssembly runtime model"
    )


if __name__ == "__main__":
    main()