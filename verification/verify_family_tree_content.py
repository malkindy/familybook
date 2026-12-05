#!/usr/bin/env python3

"""
Verify Publisher FamilyTreeContent runtime model.
"""

from familybook.publisher.family_tree_content import (
    FamilyTreeContent,
)


def main():

    occurrence_1 = object()
    occurrence_2 = object()

    content = FamilyTreeContent(
        html="<html>family tree</html>",
        stylesheet="TEST-STYLESHEET",
        body_html="TEST-BODY-HTML",
        family_ids=(
            "F-000001",
            "F-000002",
        ),
        chunk_count=2,
        person_occurrences=(
            occurrence_1,
            occurrence_2,
        ),
    )

    assert content.html == "<html>family tree</html>"

    assert content.family_ids == (
        "F-000001",
        "F-000002",
    )

    assert content.chunk_count == 2

    assert content.person_occurrences == (
        occurrence_1,
        occurrence_2,
    )

    print(
        "[PASS] Publisher FamilyTreeContent"
    )


if __name__ == "__main__":
    main()