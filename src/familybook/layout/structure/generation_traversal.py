"""
Family Book Layout Subsystem

Generation Traversal

Traverses a Branch from its Root Family and
produces structural Family and Person occurrences
organized by genealogical generation.

The Publication graph remains authoritative.

Traversal may create multiple occurrences that
reference the same Publication Person or Family.

Each authoritative Family receives only one
principal recursive expansion. Subsequent Family
occurrences preserve structural reconnection but do
not recursively expand the same Family again.
"""

from collections import deque

from familybook.layout.publication.model import (
    Family,
    Person,
)

from familybook.layout.structure.branch import (
    Branch,
)

from familybook.layout.structure.generation_index import (
    FamilyOccurrence,
    GenerationIndex,
    PersonOccurrence,
)


class GenerationTraversal:
    """
    Produce an occurrence-based generational
    interpretation of a Branch.
    """

    def traverse(
        self,
        branch: Branch,
        root_family: Family,
    ) -> GenerationIndex:
        """
        Traverse the Branch from the selected
        Root Family.

        Generation relationships are:

            spouse Family -> same generation
            spouse        -> same generation
            child         -> next generation
            parent Family -> previous generation
            parent        -> previous generation

        The same Publication Person or Family may
        legitimately have occurrences at different
        generations.
        """

        branch_person_ids = {
            person.publication_id
            for person in branch.persons
        }

        branch_family_ids = {
            family.publication_id
            for family in branch.families
        }

        if (
            root_family.publication_id
            not in branch_family_ids
        ):
            raise ValueError(
                "Root Family does not belong "
                "to the supplied Branch."
            )

        family_occurrences: list[
            FamilyOccurrence
        ] = []

        person_occurrences: list[
            PersonOccurrence
        ] = []

        family_occurrence_keys: set[
            tuple[str, int]
        ] = set()

        person_occurrence_keys: set[
            tuple[str, str, str, int]
        ] = set()

        #
        # Each authoritative Family receives one
        # principal recursive expansion.
        #

        expanded_family_ids: set[str] = set()

        #
        # Queue entries contain:
        #
        #     Family
        #     generation
        #
        # A Family may enter this queue more than
        # once at different generations. Only its
        # first occurrence is recursively expanded.
        #

        pending: deque[
            tuple[
                Family,
                int,
                str | None,
                str | None,
                str,
            ]
        ] = deque()

        pending.append(
            (
                root_family,
                1,
                None,
                None,
                "ROOT",
            )
        )

        while pending:

            (
                family,
                generation,
                source_family_id,
                source_person_id,
                transition_type,
            ) = pending.popleft()

            self._require_family_in_branch(
                family,
                branch_family_ids,
            )

            #
            # Always preserve the Family occurrence.
            #

            self._record_family_occurrence(
                family,
                generation,
                family_occurrences,
                family_occurrence_keys,
                source_family_id=source_family_id,
                source_person_id=source_person_id,
                transition_type=transition_type,
            )

            #
            # Every occurrence of the Family shows
            # its local Family context.
            #

            self._record_family_members(
                family,
                generation,
                branch_person_ids,
                person_occurrences,
                person_occurrence_keys,
            )

            family_id = (
                family.publication_id
            )

            #
            # If this Family has already received
            # its principal expansion, this is a
            # structural reconnection only.
            #
            # Preserve the occurrence but do not
            # recursively reproduce its surrounding
            # genealogy.
            #

            if family_id in expanded_family_ids:
                continue

            expanded_family_ids.add(
                family_id
            )

            #
            # Expand relationships through every
            # member of the principal Family
            # occurrence.
            #

            for spouse in (
                family.father,
                family.mother,
            ):

                if spouse is None:
                    continue

                self._require_person_in_branch(
                    spouse,
                    branch_person_ids,
                )

                #
                # All spouse Families of a spouse
                # belong to the same generation.
                #

                for spouse_family in sorted(
                    spouse.spouse_families,
                    key=lambda item:
                        item.publication_id,
                ):

                    self._require_family_in_branch(
                        spouse_family,
                        branch_family_ids,
                    )

                    self._queue_family_occurrence(
                        spouse_family,
                        generation,
                        pending,
                        family_occurrence_keys,
                        source_family_id=family.publication_id,
                        source_person_id=spouse.publication_id,
                        transition_type="SPOUSE_TO_SPOUSE_FAMILY",
                    )

                #
                # The spouse's parent Family lies
                # one generation above.
                #

                parent_family = (
                    spouse.parent_family
                )

                if parent_family is not None:

                    self._require_family_in_branch(
                        parent_family,
                        branch_family_ids,
                    )

                    self._queue_family_occurrence(
                        parent_family,
                        generation - 1,
                        pending,
                        family_occurrence_keys,
                        source_family_id=family.publication_id,
                        source_person_id=spouse.publication_id,
                        transition_type="SPOUSE_TO_PARENT_FAMILY",
                    )

            #
            # Children belong to the following
            # generation.
            #
            # Their spouse Families belong to that
            # same following generation.
            #
            # Their parent Family is the Family
            # currently being processed, so there is
            # no need to enqueue it again here.
            #

            child_generation = (
                generation + 1
            )

            for child in sorted(
                family.children,
                key=lambda item:
                    item.publication_id,
            ):

                self._require_person_in_branch(
                    child,
                    branch_person_ids,
                )

                for spouse_family in sorted(
                    child.spouse_families,
                    key=lambda item:
                        item.publication_id,
                ):

                    self._require_family_in_branch(
                        spouse_family,
                        branch_family_ids,
                    )

                    self._queue_family_occurrence(
                        spouse_family,
                        child_generation,
                        pending,
                        family_occurrence_keys,
                        source_family_id=family.publication_id,
                        source_person_id=child.publication_id,
                        transition_type="CHILD_TO_SPOUSE_FAMILY",
                    )

        #
        # Every authoritative Family in the Branch
        # should receive a principal expansion.
        #
        # If not, traversal has failed to account
        # for part of the connected Branch.
        #

        missing_family_ids = (
            branch_family_ids
            - expanded_family_ids
        )

        if missing_family_ids:

            raise ValueError(
                "Generation traversal did not "
                "expand the complete Branch. "
                f"Missing Families: "
                f"{len(missing_family_ids)}."
            )

        #
        # Every Publication Person belonging to the
        # Branch should appear in at least one
        # structural occurrence.
        #

        occurred_person_ids = {
            occurrence.person_id
            for occurrence
            in person_occurrences
        }

        missing_person_ids = (
            branch_person_ids
            - occurred_person_ids
        )

        if missing_person_ids:

            raise ValueError(
                "Generation traversal did not "
                "produce occurrences for every "
                "Person in the Branch. "
                f"Missing Persons: "
                f"{len(missing_person_ids)}."
            )

        #
        # Preserve deterministic output order.
        #

        family_occurrences.sort(
            key=lambda occurrence: (
                occurrence.generation,
                occurrence.family_id,
            )
        )

        person_occurrences.sort(
            key=lambda occurrence: (
                occurrence.generation,
                occurrence.family_id,
                occurrence.role,
                occurrence.person_id,
            )
        )

        return GenerationIndex(
            family_occurrences=tuple(
                family_occurrences
            ),
            person_occurrences=tuple(
                person_occurrences
            ),
        )

    def _record_family_occurrence(
        self,
        family: Family,
        generation: int,
        occurrences: list[
            FamilyOccurrence
        ],
        occurrence_keys: set[
            tuple[str, int]
        ],
        source_family_id: str | None = None,
        source_person_id: str | None = None,
        transition_type: str = "UNSPECIFIED",
    ) -> None:
        """
        Record one structural Family occurrence.

        The same Family may occur at different
        generations.

        An identical Family occurrence is recorded
        only once.
        """

        key = (
            family.publication_id,
            generation,
        )

        if key in occurrence_keys:
            return

        occurrence_keys.add(
            key
        )

        occurrences.append(
            FamilyOccurrence(
                family_id=(
                    family.publication_id
                ),
                generation=generation,
                source_family_id=source_family_id,
                source_person_id=source_person_id,
                transition_type=transition_type,
            )
        )

    def _record_family_members(
        self,
        family: Family,
        generation: int,
        branch_person_ids: set[str],
        occurrences: list[
            PersonOccurrence
        ],
        occurrence_keys: set[
            tuple[str, str, str, int]
        ],
    ) -> None:
        """
        Record Person occurrences representing
        the complete local context of one Family
        occurrence.
        """

        if family.father is not None:

            self._require_person_in_branch(
                family.father,
                branch_person_ids,
            )

            self._record_person_occurrence(
                family.father,
                family,
                "FATHER",
                generation,
                occurrences,
                occurrence_keys,
            )

        if family.mother is not None:

            self._require_person_in_branch(
                family.mother,
                branch_person_ids,
            )

            self._record_person_occurrence(
                family.mother,
                family,
                "MOTHER",
                generation,
                occurrences,
                occurrence_keys,
            )

        child_generation = (
            generation + 1
        )

        for child in sorted(
            family.children,
            key=lambda item:
                item.publication_id,
        ):

            self._require_person_in_branch(
                child,
                branch_person_ids,
            )

            self._record_person_occurrence(
                child,
                family,
                "CHILD",
                child_generation,
                occurrences,
                occurrence_keys,
            )

    def _record_person_occurrence(
        self,
        person: Person,
        family: Family,
        role: str,
        generation: int,
        occurrences: list[
            PersonOccurrence
        ],
        occurrence_keys: set[
            tuple[str, str, str, int]
        ],
    ) -> None:
        """
        Record one structural Person occurrence.
        """

        key = (
            person.publication_id,
            family.publication_id,
            role,
            generation,
        )

        if key in occurrence_keys:
            return

        occurrence_keys.add(
            key
        )

        occurrences.append(
            PersonOccurrence(
                person_id=(
                    person.publication_id
                ),
                family_id=(
                    family.publication_id
                ),
                role=role,
                generation=generation,
            )
        )

    def _queue_family_occurrence(
        self,
        family: Family,
        generation: int,
        pending: deque[
            tuple[
                Family,
                int,
                str | None,
                str | None,
                str,
            ]
        ],
        recorded_occurrence_keys: set[
            tuple[str, int]
        ],
        source_family_id: str | None = None,
        source_person_id: str | None = None,
        transition_type: str = "UNSPECIFIED",
    ) -> None:
        """
        Queue a Family occurrence when that exact
        Family/generation occurrence has not already
        been recorded.

        Different generation occurrences of the
        same Family remain permitted.
        """

        key = (
            family.publication_id,
            generation,
        )

        if key in recorded_occurrence_keys:
            return

        #
        # Avoid adding the same pending occurrence
        # repeatedly before it reaches the front of
        # the queue.
        #

        for (
            pending_family,
            pending_generation,
            _pending_source_family_id,
            _pending_source_person_id,
            _pending_transition_type,
        ) in pending:

            if (
                pending_family.publication_id
                == family.publication_id
                and pending_generation
                == generation
            ):
                return

        pending.append(
            (
                family,
                generation,
                source_family_id,
                source_person_id,
                transition_type,
            )
        )

    def _require_person_in_branch(
        self,
        person: Person,
        branch_person_ids: set[str],
    ) -> None:
        """
        Verify that a connected Person belongs to
        the supplied Branch.
        """

        person_id = (
            person.publication_id
        )

        if person_id not in branch_person_ids:

            raise ValueError(
                "Publication graph relationship "
                f"references Person {person_id} "
                "outside the supplied Branch."
            )

    def _require_family_in_branch(
        self,
        family: Family,
        branch_family_ids: set[str],
    ) -> None:
        """
        Verify that a connected Family belongs to
        the supplied Branch.
        """

        family_id = (
            family.publication_id
        )

        if family_id not in branch_family_ids:

            raise ValueError(
                "Publication graph relationship "
                f"references Family {family_id} "
                "outside the supplied Branch."
            )