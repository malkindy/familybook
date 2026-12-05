#!/usr/bin/env python3

"""
Verify canonical Publisher Publication section order.
"""

from familybook.publisher.publication_section import (
    CANONICAL_SECTION_ORDER,
)


def main():

    expected = (
        "TITLE_PAGE",
        "DEDICATION",
        "ACKNOWLEDGEMENTS",
        "INTRODUCTION",
        "EXPLANATORY_TEXT",
        "FAMILY_TREE",
        "INDEX",
    )

    actual = tuple(
        section_type.value
        for section_type
        in CANONICAL_SECTION_ORDER
    )

    assert actual == expected

    print(
        "[PASS] Publisher canonical Publication "
        "section order"
    )


if __name__ == "__main__":
    main()