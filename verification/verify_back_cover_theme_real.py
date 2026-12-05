#!/usr/bin/env python3

"""
FB-11000 — Back Cover Theme Contract Verification

Verify that the real demo project exposes the complete
Back Cover Theme presentation contract to Publisher.
"""

from familybook.application.publisher.publisher_service import (
    PublisherService,
)


def separator():
    print("=" * 70)


def pass_check(label):
    print(f"[PASS] {label}")


def main():

    separator()
    print("FB-11000 — Back Cover Theme Contract Verification")
    separator()

    service = PublisherService()

    properties = (
        service.load_publisher_theme_properties(
            "demo"
        )
    )

    properties_by_code = {
        property_record.code: property_record
        for property_record in properties
    }

    expected_values = {
        "PUBLICATION_ELEMENTS.COVER.BACK.BACKGROUND_COLOR":
            "#FFFFFF",
        "PUBLICATION_ELEMENTS.COVER.BACK.BACKGROUND_IMAGE":
            "back_background",
        "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_VISIBLE":
            True,
        "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_WIDTH":
            1,
        "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_STYLE":
            "solid",
        "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_COLOR":
            "#333333",
        "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_VISIBLE":
            True,
        "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_FONT":
            "Scheherazade New",
        "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_FONT_SIZE":
            16,
        "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_FONT_WEIGHT":
            "normal",
        "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_COLOR":
            "#555555",
        "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_ALIGNMENT":
            "center",
    }

    for code, expected_value in expected_values.items():

        assert code in properties_by_code, (
            f"Missing Back Cover Theme property: {code}"
        )

        actual_value = (
            properties_by_code[code].value
        )

        assert actual_value == expected_value, (
            f"{code}: expected {expected_value!r}, "
            f"got {actual_value!r}"
        )

    pass_check(
        "Real Theme exposes complete Back Cover "
        "presentation contract"
    )


if __name__ == "__main__":
    main()