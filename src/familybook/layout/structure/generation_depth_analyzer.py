"""
Family Book Layout Subsystem

Generation Depth Analyzer

Calculates descendant generation depth for every
Person within a genealogical Branch.
"""

from familybook.layout.publication.model import (
    Person,
)

from familybook.layout.structure.branch import (
    Branch,
)


class GenerationDepthAnalyzer:
    """
    Calculate descendant generation depth for
    every Person within a Branch.

    A Person with no children has depth 1.

    A Person with descendants has depth:

        1 + maximum child depth

    Spouse relationships do not increase
    generation depth.
    """

    def analyze(
        self,
        branch: Branch,
    ) -> dict[str, int]:
        """
        Calculate generation depth for every
        Person in the Branch.
        """

        depths: dict[str, int] = {}

        active: set[str] = set()

        persons = sorted(
            branch.persons,
            key=lambda person: person.publication_id,
        )

        for person in persons:

            self._depth_for_person(
                person,
                depths,
                active,
            )

        return depths

    def _depth_for_person(
        self,
        person: Person,
        depths: dict[str, int],
        active: set[str],
    ) -> int:
        """
        Return the generation depth of one Person.

        Previously calculated depths are reused.
        """

        publication_id = (
            person.publication_id
        )

        if publication_id in depths:
            return depths[publication_id]

        if publication_id in active:
            raise ValueError(
                "Genealogical cycle detected while "
                f"calculating generation depth for "
                f"{publication_id}."
            )

        active.add(
            publication_id
        )

        children = self._children_of(
            person
        )

        if not children:

            depth = 1

        else:

            child_depths = [
                self._depth_for_person(
                    child,
                    depths,
                    active,
                )
                for child in children
            ]

            depth = (
                1
                + max(child_depths)
            )

        active.remove(
            publication_id
        )

        depths[
            publication_id
        ] = depth

        return depth

    def _children_of(
        self,
        person: Person,
    ) -> tuple[Person, ...]:
        """
        Return all children belonging to the
        Person's spouse Families.

        Duplicate child references are removed
        deterministically.
        """

        children: dict[str, Person] = {}

        for family in person.spouse_families:

            for child in family.children:

                children[
                    child.publication_id
                ] = child

        return tuple(
            sorted(
                children.values(),
                key=lambda child: child.publication_id,
            )
        )