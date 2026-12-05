#!/usr/bin/env python3

"""
Verify Publication section numbering policy.

Stage 6 verification for the Version 1
visible page-numbering boundary.
"""

from familybook.publisher.publication_section import (
    PublicationSectionType,
)


expected = {
    PublicationSectionType.TITLE_PAGE: False,
    PublicationSectionType.DEDICATION: False,
    PublicationSectionType.ACKNOWLEDGEMENTS: False,
    PublicationSectionType.INTRODUCTION: False,
    PublicationSectionType.EXPLANATORY_TEXT: False,
    PublicationSectionType.FAMILY_TREE: True,
    PublicationSectionType.INDEX: True,
}


for section_type, visibly_numbered in (
    expected.items()
):

    assert (
        section_type.visibly_numbered
        is visibly_numbered
    ), (
        f"{section_type.value}: "
        f"expected visibly_numbered="
        f"{visibly_numbered}"
    )

visibly_numbered_sections = tuple(
    section_type
    for section_type in PublicationSectionType
    if section_type.visibly_numbered
)

assert visibly_numbered_sections == (
    PublicationSectionType.FAMILY_TREE,
    PublicationSectionType.INDEX,
)

print(
    "[PASS] Publication section "
    "visible numbering policy"
)