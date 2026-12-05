#!/usr/bin/env python3

"""
============================================================
Family Occurrence Provenance Integration Verification

Verifies M05 Family Occurrence Provenance against the
complete real Publication graph.

The verification confirms that:

1. Root Family occurrences have ROOT provenance.
2. Non-root Family occurrences have valid source Family
   and source Person provenance.
3. Provenance identifiers belong to the same Branch.
4. Transition types are valid.
5. Transition types agree with generation movement.
6. No Family occurrence remains UNSPECIFIED.
7. M04 occurrence coverage remains complete.

============================================================
"""

from familybook.application.layout.layout_service import (
    LayoutService,
)


VALID_TRANSITIONS = {
    "ROOT",
    "SPOUSE_TO_SPOUSE_FAMILY",
    "SPOUSE_TO_PARENT_FAMILY",
    "CHILD_TO_SPOUSE_FAMILY",
}


def main():

    service = LayoutService()

    publication = service.build_publication(
        "demo"
    )

    branches = service.analyze_branches(
        publication
    )

    print()
    print("=" * 70)
    print(
        "Family Occurrence Provenance "
        "Integration Verification"
    )
    print("=" * 70)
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

    total_occurrences = 0

    total_root = 0
    total_same_generation = 0
    total_parent = 0
    total_child = 0
    total_unspecified = 0

    for number, branch in enumerate(
        branches,
        start=1,
    ):

        root_family = service.select_root_family(
            branch
        )

        index = service.traverse_generations(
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

        #
        # Family occurrences grouped by
        # Family ID so source-generation
        # relationships can be checked.
        #

        family_generations = {}

        for occurrence in index.family_occurrences:

            family_generations.setdefault(
                occurrence.family_id,
                set(),
            ).add(
                occurrence.generation
            )

        root_count = 0
        same_generation_count = 0
        parent_count = 0
        child_count = 0
        unspecified_count = 0

        for occurrence in index.family_occurrences:

            assert (
                occurrence.family_id
                in branch_family_ids
            )

            assert (
                occurrence.transition_type
                in VALID_TRANSITIONS
            )

            if (
                occurrence.transition_type
                == "UNSPECIFIED"
            ):

                unspecified_count += 1

            #
            # Root occurrence.
            #

            if (
                occurrence.transition_type
                == "ROOT"
            ):

                root_count += 1

                assert (
                    occurrence.family_id
                    == root_family.publication_id
                )

                assert (
                    occurrence.generation
                    == 1
                )

                assert (
                    occurrence.source_family_id
                    is None
                )

                assert (
                    occurrence.source_person_id
                    is None
                )

                continue

            #
            # Every non-root occurrence must
            # have complete provenance.
            #

            assert (
                occurrence.source_family_id
                is not None
            )

            assert (
                occurrence.source_person_id
                is not None
            )

            assert (
                occurrence.source_family_id
                in branch_family_ids
            )

            assert (
                occurrence.source_person_id
                in branch_person_ids
            )

            source_family_generations = (
                family_generations.get(
                    occurrence.source_family_id,
                    set(),
                )
            )

            assert source_family_generations

            #
            # The provenance transition must be
            # compatible with at least one
            # occurrence of the source Family.
            #

            if (
                occurrence.transition_type
                == "SPOUSE_TO_SPOUSE_FAMILY"
            ):

                same_generation_count += 1

                assert (
                    occurrence.generation
                    in source_family_generations
                )

            elif (
                occurrence.transition_type
                == "SPOUSE_TO_PARENT_FAMILY"
            ):

                parent_count += 1

                assert any(
                    occurrence.generation
                    == source_generation - 1
                    for source_generation
                    in source_family_generations
                )

            elif (
                occurrence.transition_type
                == "CHILD_TO_SPOUSE_FAMILY"
            ):

                child_count += 1

                assert any(
                    occurrence.generation
                    == source_generation + 1
                    for source_generation
                    in source_family_generations
                )

        #
        # M04 coverage must remain complete.
        #

        occurred_family_ids = {
            occurrence.family_id
            for occurrence
            in index.family_occurrences
        }

        occurred_person_ids = {
            occurrence.person_id
            for occurrence
            in index.person_occurrences
        }

        assert (
            occurred_family_ids
            == branch_family_ids
        )

        assert (
            occurred_person_ids
            == branch_person_ids
        )

        #
        # Exactly one Root occurrence should
        # exist for the selected Root Family.
        #

        assert root_count == 1

        #
        # No Family occurrence may remain
        # unspecified.
        #

        assert unspecified_count == 0

        total_occurrences += len(
            index.family_occurrences
        )

        total_root += root_count
        total_same_generation += (
            same_generation_count
        )
        total_parent += parent_count
        total_child += child_count
        total_unspecified += (
            unspecified_count
        )

        print(
            f"Branch {number}"
        )

        print(
            f"  Persons                    : "
            f"{len(branch.persons)}"
        )

        print(
            f"  Families                   : "
            f"{len(branch.families)}"
        )

        print(
            f"  Root Family                : "
            f"{root_family.publication_id}"
        )

        print(
            f"  Family Occurrences         : "
            f"{len(index.family_occurrences)}"
        )

        print(
            f"  ROOT                       : "
            f"{root_count}"
        )

        print(
            f"  SPOUSE_TO_SPOUSE_FAMILY    : "
            f"{same_generation_count}"
        )

        print(
            f"  SPOUSE_TO_PARENT_FAMILY    : "
            f"{parent_count}"
        )

        print(
            f"  CHILD_TO_SPOUSE_FAMILY     : "
            f"{child_count}"
        )

        print(
            f"  UNSPECIFIED                : "
            f"{unspecified_count}"
        )

        print()

        print(
            "  [PASS] Provenance "
            "integrity verified."
        )

        print(
            "  [PASS] M04 occurrence "
            "coverage preserved."
        )

        print()
        print("-" * 70)
        print()

    print(
        f"Total Family Occurrences      : "
        f"{total_occurrences}"
    )

    print(
        f"Total ROOT                    : "
        f"{total_root}"
    )

    print(
        f"Total SPOUSE_TO_SPOUSE_FAMILY : "
        f"{total_same_generation}"
    )

    print(
        f"Total SPOUSE_TO_PARENT_FAMILY : "
        f"{total_parent}"
    )

    print(
        f"Total CHILD_TO_SPOUSE_FAMILY  : "
        f"{total_child}"
    )

    print(
        f"Total UNSPECIFIED             : "
        f"{total_unspecified}"
    )

    print()

    print(
        "[PASS] M05 Family Occurrence Provenance "
        "verified against the complete Publication graph."
    )


if __name__ == "__main__":
    main()