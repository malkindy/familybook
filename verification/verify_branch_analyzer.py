#!/usr/bin/env python3

"""
============================================================
Branch Analyzer Verification

Verifies BranchAnalyzer using an in-memory Publication
graph only.

No database access is used.

============================================================
"""

from familybook.layout.publication.model import (
    Family,
    Person,
    Publication,
)

from familybook.layout.structure.branch_analyzer import (
    BranchAnalyzer,
)


# =============================================================
# Helpers
# =============================================================

def make_person(
    publication_id: int,
    name: str,
) -> Person:

    person = Person()

    person.publication_id = publication_id
    person.display_name = name

    return person


def make_family(
    publication_id: int,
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


# =============================================================
# Verification
# =============================================================

def main():

    publication = Publication()

    #
    # Branch 1
    #
    # P1 + P2
    #    |
    #   F1
    #  /  \
    # P3  P4
    #

    p1 = make_person(
        1,
        "Person 1",
    )

    p2 = make_person(
        2,
        "Person 2",
    )

    p3 = make_person(
        3,
        "Person 3",
    )

    p4 = make_person(
        4,
        "Person 4",
    )

    f1 = make_family(
        101,
        p1,
        p2,
        [
            p3,
            p4,
        ],
    )

    #
    # Branch 2
    #
    # P5 + P6
    #    |
    #   F2
    #    |
    #   P7
    #

    p5 = make_person(
        5,
        "Person 5",
    )

    p6 = make_person(
        6,
        "Person 6",
    )

    p7 = make_person(
        7,
        "Person 7",
    )

    f2 = make_family(
        102,
        p5,
        p6,
        [
            p7,
        ],
    )

    #
    # Add all graph objects to Publication.
    #

    for person in (
        p1,
        p2,
        p3,
        p4,
        p5,
        p6,
        p7,
    ):
        publication.persons[
            person.publication_id
        ] = person

    for family in (
        f1,
        f2,
    ):
        publication.families[
            family.publication_id
        ] = family

    #
    # Analyze.
    #

    analyzer = BranchAnalyzer()

    branches = analyzer.analyze(
        publication
    )

    #
    # Verify branch count.
    #

    assert len(branches) == 2

    #
    # Verify deterministic branch ordering.
    #

    assert tuple(
        person.publication_id
        for person in branches[0].persons
    ) == (
        1,
        2,
        3,
        4,
    )

    assert tuple(
        family.publication_id
        for family in branches[0].families
    ) == (
        101,
    )

    assert tuple(
        person.publication_id
        for person in branches[1].persons
    ) == (
        5,
        6,
        7,
    )

    assert tuple(
        family.publication_id
        for family in branches[1].families
    ) == (
        102,
    )

    #
    # Verify complete coverage.
    #

    total_persons = sum(
        len(branch.persons)
        for branch in branches
    )

    total_families = sum(
        len(branch.families)
        for branch in branches
    )

    assert total_persons == 7
    assert total_families == 2

    print("=" * 60)
    print("Branch Analyzer Verification")
    print("=" * 60)
    print()

    print(
        "Branches:",
        len(branches),
    )

    print()

    for number, branch in enumerate(
        branches,
        start=1,
    ):

        print(
            f"Branch {number}"
        )

        print(
            "  Persons :",
            tuple(
                person.publication_id
                for person in branch.persons
            ),
        )

        print(
            "  Families:",
            tuple(
                family.publication_id
                for family in branch.families
            ),
        )

    print()
    print(
        "[PASS] Branch Analyzer discovered "
        "the expected connected components."
    )


if __name__ == "__main__":
    main()