#!/usr/bin/env python3

"""
============================================================
Generation Depth Analyzer Verification

Verifies GenerationDepthAnalyzer using an
in-memory Branch only.

No database access is used.

============================================================
"""

from familybook.layout.publication.model import (
    Family,
    Person,
)

from familybook.layout.structure.branch import (
    Branch,
)

from familybook.layout.structure.generation_depth_analyzer import (
    GenerationDepthAnalyzer,
)


def make_person(
    publication_id: str,
) -> Person:

    person = Person()

    person.publication_id = publication_id

    return person


def make_family(
    publication_id: str,
    father: Person | None,
    mother: Person | None,
    children: list[Person],
) -> Family:

    family = Family()

    family.publication_id = publication_id
    family.father = father
    family.mother = mother
    family.children = children

    if father is not None:
        father.spouse_families.append(
            family
        )

    if mother is not None:
        mother.spouse_families.append(
            family
        )

    for child in children:
        child.parent_family = family

    return family


def main():

    #
    # Structure:
    #
    # P1 ── P2
    #     |
    #     P3 ── P4
    #          |
    #          P5
    #
    # Expected:
    #
    # P1 = 3
    # P2 = 3
    # P3 = 2
    # P4 = 2
    # P5 = 1
    #

    p1 = make_person("P-001")
    p2 = make_person("P-002")
    p3 = make_person("P-003")
    p4 = make_person("P-004")
    p5 = make_person("P-005")

    f1 = make_family(
        "F-001",
        p1,
        p2,
        [
            p3,
        ],
    )

    f2 = make_family(
        "F-002",
        p3,
        p4,
        [
            p5,
        ],
    )

    branch = Branch(
        persons=(
            p1,
            p2,
            p3,
            p4,
            p5,
        ),
        families=(
            f1,
            f2,
        ),
    )

    analyzer = GenerationDepthAnalyzer()

    depths = analyzer.analyze(
        branch
    )

    assert depths["P-001"] == 3
    assert depths["P-002"] == 3
    assert depths["P-003"] == 2
    assert depths["P-004"] == 2
    assert depths["P-005"] == 1

    print("=" * 60)
    print("Generation Depth Analyzer Verification")
    print("=" * 60)
    print()

    for publication_id in sorted(depths):

        print(
            publication_id,
            "=",
            depths[publication_id],
        )

    print()
    print(
        "[PASS] Generation depths match "
        "the expected genealogical structure."
    )


if __name__ == "__main__":
    main()