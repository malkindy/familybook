#!/usr/bin/env python3

"""
============================================================
Generation Traversal Integration Verification

Uses the real Publication graph to verify the
occurrence-based generation traversal model.

The verification confirms that:

1. every Branch Family has at least one structural
   Family occurrence;
2. every Branch Person has at least one structural
   Person occurrence;
3. repeated Person occurrences are permitted;
4. one Publication Person may legitimately appear
   at multiple generations;
5. the Root Family occurs at Generation 1;
6. traversal terminates and produces finite output.

============================================================
"""

from familybook.db.contracts import (
    GetPublicationGraphDataRequest,
)

from familybook.db.operations import (
    Operations,
)

from familybook.db.persistence import (
    Persistence,
)
from collections import defaultdict
from pathlib import Path

from familybook.layout.engine import (
    LayoutEngine,
)

from familybook.layout.structure.branch_analyzer import (
    BranchAnalyzer,
)

from familybook.layout.structure.generation_depth_analyzer import (
    GenerationDepthAnalyzer,
)

from familybook.layout.structure.root_family_selector import (
    RootFamilySelector,
)

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
)


BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE = (
    BASE_DIR
    / "projects"
    / "demo.fbk"
)


def main():

    persistence = Persistence()

    operations = Operations(
        persistence
    )

    operations.connect(
        DATABASE
    )

    data = operations.execute(
        GetPublicationGraphDataRequest()
    )

    publication = LayoutEngine().build(
        data
    )
    branches = BranchAnalyzer().analyze(
        publication
    )

    depth_analyzer = GenerationDepthAnalyzer()
    root_selector = RootFamilySelector()
    traversal = GenerationTraversal()

    print()
    print("=" * 60)
    print("Generation Traversal Integration Verification")
    print("=" * 60)
    print()

    print(
        f"Publication Persons  : "
        f"{len(publication.persons)}"
    )

    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Branches             : "
        f"{len(branches)}"
    )

    print()

    total_person_occurrences = 0
    total_family_occurrences = 0

    multi_occurrence_persons = set()
    multi_generation_persons = set()

    for number, branch in enumerate(
        branches,
        start=1,
    ):

        depths = depth_analyzer.analyze(
            branch
        )

        root_family = root_selector.select(
            branch,
            depths,
        )

        index = traversal.traverse(
            branch,
            root_family,
        )

        branch_person_ids = {
            person.publication_id
            for person in branch.persons
        }

        branch_family_ids = {
            family.publication_id
            for family in branch.families
        }

        occurred_person_ids = {
            occurrence.person_id
            for occurrence
            in index.person_occurrences
        }

        occurred_family_ids = {
            occurrence.family_id
            for occurrence
            in index.family_occurrences
        }

        person_occurrence_counts = (
            defaultdict(int)
        )

        person_generations = (
            defaultdict(set)
        )

        family_occurrence_counts = (
            defaultdict(int)
        )

        for occurrence in (
            index.person_occurrences
        ):

            person_occurrence_counts[
                occurrence.person_id
            ] += 1

            person_generations[
                occurrence.person_id
            ].add(
                occurrence.generation
            )

        for occurrence in (
            index.family_occurrences
        ):

            family_occurrence_counts[
                occurrence.family_id
            ] += 1

        repeated_person_ids = {
            person_id
            for person_id, count
            in person_occurrence_counts.items()
            if count > 1
        }

        multi_generation_ids = {
            person_id
            for person_id, generations
            in person_generations.items()
            if len(generations) > 1
        }

        repeated_family_ids = {
            family_id
            for family_id, count
            in family_occurrence_counts.items()
            if count > 1
        }

        generations = {
            occurrence.generation
            for occurrence
            in index.family_occurrences
        }

        generations.update(
            occurrence.generation
            for occurrence
            in index.person_occurrences
        )

        minimum_generation = min(
            generations
        )

        maximum_generation = max(
            generations
        )

        root_occurrences = [
            occurrence
            for occurrence
            in index.family_occurrences
            if (
                occurrence.family_id
                == root_family.publication_id
            )
        ]

        total_person_occurrences += len(
            index.person_occurrences
        )

        total_family_occurrences += len(
            index.family_occurrences
        )

        multi_occurrence_persons.update(
            repeated_person_ids
        )

        multi_generation_persons.update(
            multi_generation_ids
        )

        print(
            f"Branch {number}"
        )

        print(
            f"  Branch Persons          : "
            f"{len(branch.persons)}"
        )

        print(
            f"  Branch Families         : "
            f"{len(branch.families)}"
        )

        print(
            f"  Root Family             : "
            f"{root_family.publication_id}"
        )

        print(
            f"  Maximum Descendant Depth: "
            f"{max(depths.values())}"
        )

        print(
            f"  Minimum Generation      : "
            f"{minimum_generation}"
        )

        print(
            f"  Maximum Generation      : "
            f"{maximum_generation}"
        )

        print(
            f"  Person Occurrences      : "
            f"{len(index.person_occurrences)}"
        )

        print(
            f"  Family Occurrences      : "
            f"{len(index.family_occurrences)}"
        )

        print(
            f"  Repeated Persons        : "
            f"{len(repeated_person_ids)}"
        )

        print(
            f"  Multi-Generation Persons: "
            f"{len(multi_generation_ids)}"
        )

        print(
            f"  Repeated Families       : "
            f"{len(repeated_family_ids)}"
        )

        print()

        #
        # Every Branch Person must appear at least
        # once in the structural occurrence model.
        #

        assert (
            occurred_person_ids
            == branch_person_ids
        )

        #
        # Every Branch Family must appear at least
        # once.
        #

        assert (
            occurred_family_ids
            == branch_family_ids
        )

        #
        # The Root Family must have an occurrence
        # at Generation 1.
        #

        assert any(
            occurrence.generation == 1
            for occurrence in root_occurrences
        )

        #
        # Every Person occurrence must refer to a
        # Person belonging to the Branch.
        #

        assert all(
            occurrence.person_id
            in branch_person_ids
            for occurrence
            in index.person_occurrences
        )

        #
        # Every Person occurrence must reference a
        # Family belonging to the Branch.
        #

        assert all(
            occurrence.family_id
            in branch_family_ids
            for occurrence
            in index.person_occurrences
        )

        #
        # Every Family occurrence must reference a
        # Family belonging to the Branch.
        #

        assert all(
            occurrence.family_id
            in branch_family_ids
            for occurrence
            in index.family_occurrences
        )

        print(
            "  [PASS] Complete occurrence "
            "coverage verified."
        )

        if multi_generation_ids:

            print(
                "  [PASS] Multi-generation "
                "Person occurrences detected."
            )

        print()
        print(
            "  First Multi-Generation Persons:"
        )

        for person_id in sorted(
            multi_generation_ids
        )[:10]:

            generations_for_person = sorted(
                person_generations[
                    person_id
                ]
            )

            person = publication.persons[
                person_id
            ]

            print(
                f"    {person_id} "
                f"{person.display_name}"
            )

            print(
                f"      Generations: "
                f"{tuple(generations_for_person)}"
            )

        print()
        print("-" * 60)
        print()

    print(
        f"Total Person Occurrences : "
        f"{total_person_occurrences}"
    )

    print(
        f"Total Family Occurrences : "
        f"{total_family_occurrences}"
    )

    print(
        f"Persons with Repetition  : "
        f"{len(multi_occurrence_persons)}"
    )

    print(
        f"Persons Across Generations: "
        f"{len(multi_generation_persons)}"
    )

    print()

    print(
        "[PASS] Occurrence-based generation "
        "traversal verified against the real "
        "Publication graph."
    )

    operations.disconnect()


if __name__ == "__main__":
    main()