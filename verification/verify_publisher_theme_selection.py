#!/usr/bin/env python3

"""
Verify Publisher Theme property selection.
"""

from familybook.application.publisher.publisher_service import (
    PublisherService,
)

from familybook.publisher.publisher_theme import (
    PUBLISHER_THEME_AREAS,
    select_publisher_theme_properties,
)


def main():

    service = PublisherService()

    properties = service.load_current_theme_properties(
        "demo"
    )

    selected = (
        select_publisher_theme_properties(
            properties
        )
    )

    assert selected

    assert all(
        any(
            property_value.code.startswith(
                f"{area}."
            )
            for area in PUBLISHER_THEME_AREAS
        )
        for property_value in selected
    )

    print(
        "[PASS] Publisher Theme property selection"
    )

    print(
        "Resolved Theme properties:",
        len(properties),
    )

    print(
        "Publisher Theme properties:",
        len(selected),
    )


if __name__ == "__main__":
    main()