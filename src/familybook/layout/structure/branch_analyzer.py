"""
Family Book Layout Subsystem

Branch Analyzer

Discovers independent genealogical branches
within a Publication.
"""

from familybook.layout.publication.model import (
    Family,
    Person,
    Publication,
)

from familybook.layout.structure.branch import (
    Branch,
)


class BranchAnalyzer:
    """
    Analyze the structural connectivity of a
    Publication.

    Each returned Branch represents one maximal
    connected component of Persons and Families.
    """

    def analyze(
        self,
        publication: Publication,
    ) -> list[Branch]:
        """
        Discover all independent genealogical
        branches in the Publication.
        """

        visited_persons: set[int] = set()

        branches: list[Branch] = []

        persons = sorted(
            publication.persons.values(),
            key=lambda person: person.publication_id,
        )

        for person in persons:

            if person.publication_id in visited_persons:
                continue

            branch = self._discover_branch(
                person,
                visited_persons,
            )

            branches.append(branch)

        return branches

    def _discover_branch(
        self,
        start_person: Person,
        visited_persons: set[int],
    ) -> Branch:
        """
        Discover the complete connected component
        containing start_person.
        """

        pending: list[Person] = [
            start_person,
        ]

        branch_persons: dict[int, Person] = {}
        branch_families: dict[int, Family] = {}

        while pending:

            person = pending.pop()

            if person.publication_id in visited_persons:
                continue

            visited_persons.add(
                person.publication_id
            )

            branch_persons[
                person.publication_id
            ] = person

            self._visit_parent_family(
                person,
                branch_families,
                pending,
            )

            self._visit_spouse_families(
                person,
                branch_families,
                pending,
            )

        persons = tuple(
            sorted(
                branch_persons.values(),
                key=lambda person: person.publication_id,
            )
        )

        families = tuple(
            sorted(
                branch_families.values(),
                key=lambda family: family.publication_id,
            )
        )

        return Branch(
            persons=persons,
            families=families,
        )

    def _visit_parent_family(
        self,
        person: Person,
        branch_families: dict[int, Family],
        pending: list[Person],
    ) -> None:
        """
        Visit the Person's parent Family and add
        its parents to the traversal.
        """

        family = person.parent_family

        if family is None:
            return

        branch_families[
            family.publication_id
        ] = family

        if family.father is not None:
            pending.append(family.father)

        if family.mother is not None:
            pending.append(family.mother)

    def _visit_spouse_families(
        self,
        person: Person,
        branch_families: dict[int, Family],
        pending: list[Person],
    ) -> None:
        """
        Visit the Person's spouse Families and add
        spouses and children to the traversal.
        """

        for family in person.spouse_families:

            branch_families[
                family.publication_id
            ] = family

            if (
                family.father is not None
                and family.father is not person
            ):
                pending.append(family.father)

            if (
                family.mother is not None
                and family.mother is not person
            ):
                pending.append(family.mother)

            pending.extend(family.children)