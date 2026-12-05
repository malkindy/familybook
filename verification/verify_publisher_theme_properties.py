#!/usr/bin/env python3

"""
Verify PublisherService can load the current resolved Theme.
"""

from familybook.application.publisher.publisher_service import (
    PublisherService,
)


def main():

    service = PublisherService()

    properties = (
        service.load_publisher_theme_properties(
            "demo"
        )
    )

    assert properties is not None
    assert len(properties) > 0

    print(
        "[PASS] PublisherService Theme properties"
    )

    print(
        "Publisher properties:",
        len(properties),
    )


if __name__ == "__main__":
    main()