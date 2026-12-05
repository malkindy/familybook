"""
Family Book Layout Subsystem

Family Stream Builder.

Builds a complete ordered presentation stream of Families
for one Branch.

Presentation continuation rules:

1. emit each Family exactly once;
2. keep same-Person spouse Families close to the
   current Family;
3. preserve descendant ordering through FamilySequencer;
4. queue spouse-to-parent Families as structural frontiers
   rather than interrupting the immediate descendant flow;
5. continue until every reachable Family represented by
   the GenerationIndex has been considered.

This component performs no geometry, Chart Chunk allocation,
placement, spacing, or routing.
"""

from collections import deque

from familybook.layout.publication.model import (
    Family,
)

from familybook.layout.structure.family_sequence import (
    RelationshipAwareFamilySequence,
)

from familybook.layout.structure.family_sequencer import (
    FamilySequencer,
)

from familybook.layout.structure.family_stream import (
    FamilyStream,
)

from familybook.layout.structure.generation_index import (
    GenerationIndex,
)


class FamilyStreamBuilder:
    """
    Builds the ordered Family presentation stream.
    """

    def __init__(
        self,
        family_sequencer: FamilySequencer | None = None,
    ) -> None:

        self._family_sequencer = (
            family_sequencer
            if family_sequencer is not None
            else FamilySequencer()
        )

    def build(
        self,
        root_family: Family,
        generation_index: GenerationIndex,
        families: dict[str, Family],
    ) -> FamilyStream:
        """
        Build the complete Family presentation stream
        beginning with root_family.
        """

        emitted_ids: set[str] = set()

        stream: list[Family] = []

        upward_frontier: deque[Family] = deque()

        upward_queued_ids: set[str] = set()

        def emit(
            family: Family,
        ) -> bool:
            """
            Emit Family once.

            Return True when newly emitted.
            """

            family_id = family.publication_id

            if family_id in emitted_ids:
                return False

            emitted_ids.add(
                family_id
            )

            stream.append(
                family
            )

            return True

        def queue_upward_bridges(
            family: Family,
        ) -> None:
            """
            Queue spouse-to-parent structural bridges.

            These bridges provide coverage without
            interrupting immediate presentation flow.
            """

            for occurrence in (
                generation_index.family_occurrences
            ):

                if (
                    occurrence.source_family_id
                    != family.publication_id
                ):
                    continue

                if (
                    occurrence.transition_type
                    != "SPOUSE_TO_PARENT_FAMILY"
                ):
                    continue

                target = families.get(
                    occurrence.family_id
                )

                if target is None:
                    continue

                target_id = (
                    target.publication_id
                )

                if target_id in emitted_ids:
                    continue

                if target_id in upward_queued_ids:
                    continue

                upward_queued_ids.add(
                    target_id
                )

                upward_frontier.append(
                    target
                )

        def same_person_spouse_families(
            family: Family,
        ) -> list[Family]:
            """
            Return same-Person spouse-Family continuations
            recorded from this Family.
            """

            result = []

            seen_ids = set()

            for occurrence in (
                generation_index.family_occurrences
            ):

                if (
                    occurrence.source_family_id
                    != family.publication_id
                ):
                    continue

                if (
                    occurrence.transition_type
                    != "SPOUSE_TO_SPOUSE_FAMILY"
                ):
                    continue

                if occurrence.family_id in seen_ids:
                    continue

                target = families.get(
                    occurrence.family_id
                )

                if target is None:
                    continue

                seen_ids.add(
                    occurrence.family_id
                )

                result.append(
                    target
                )

            return result

        def descendant_sequence(
            family: Family,
        ) -> RelationshipAwareFamilySequence:

            return self._family_sequencer.build(
                parent_family=family,
                generation_index=generation_index,
                families=families,
            )

        def expand(
            family: Family,
        ) -> None:
            """
            Expand one Family according to presentation
            continuation priority.
            """

            if not emit(
                family
            ):
                return

            # --------------------------------------------------
            # Remember upward structural bridges, but do not
            # interrupt the immediate presentation sequence.
            # --------------------------------------------------

            queue_upward_bridges(
                family
            )

            # --------------------------------------------------
            # Same-Person spouse Families have immediate
            # presentation proximity.
            #
            # Emit the whole immediate cluster before expanding
            # any one member deeply.
            # --------------------------------------------------

            spouse_cluster = [
                candidate
                for candidate in (
                    same_person_spouse_families(
                        family
                    )
                )
                if (
                    candidate.publication_id
                    not in emitted_ids
                )
            ]

            newly_emitted_cluster = []

            for candidate in spouse_cluster:

                if emit(
                    candidate
                ):

                    newly_emitted_cluster.append(
                        candidate
                    )

                    queue_upward_bridges(
                        candidate
                    )

            # --------------------------------------------------
            # Descendants of the current Family follow in
            # authoritative child/group order.
            # --------------------------------------------------

            sequence = descendant_sequence(
                family
            )

            descendant_families = []

            for child_group in (
                sequence.child_groups
            ):

                for descendant_family in (
                    child_group.descendant_families
                ):

                    if (
                        descendant_family.publication_id
                        in emitted_ids
                    ):
                        continue

                    descendant_families.append(
                        descendant_family
                    )

            # Emit immediate descendants before diving deeper.
            #
            # This preserves sibling/related-Family proximity.
            #

            newly_emitted_descendants = []

            for descendant_family in (
                descendant_families
            ):

                if emit(
                    descendant_family
                ):

                    newly_emitted_descendants.append(
                        descendant_family
                    )

                    queue_upward_bridges(
                        descendant_family
                    )

            # --------------------------------------------------
            # Expand the same-Person cluster.
            # --------------------------------------------------

            for candidate in (
                newly_emitted_cluster
            ):

                expand_emitted(
                    candidate
                )

            # --------------------------------------------------
            # Then expand descendant Families in their already
            # established presentation order.
            # --------------------------------------------------

            for descendant_family in (
                newly_emitted_descendants
            ):

                expand_emitted(
                    descendant_family
                )

        def expand_emitted(
            family: Family,
        ) -> None:
            """
            Expand a Family that has already been emitted.
            """

            queue_upward_bridges(
                family
            )

            spouse_cluster = [
                candidate
                for candidate in (
                    same_person_spouse_families(
                        family
                    )
                )
                if (
                    candidate.publication_id
                    not in emitted_ids
                )
            ]

            newly_emitted_cluster = []

            for candidate in spouse_cluster:

                if emit(
                    candidate
                ):

                    newly_emitted_cluster.append(
                        candidate
                    )

                    queue_upward_bridges(
                        candidate
                    )

            sequence = descendant_sequence(
                family
            )

            newly_emitted_descendants = []

            for child_group in (
                sequence.child_groups
            ):

                for descendant_family in (
                    child_group.descendant_families
                ):

                    if emit(
                        descendant_family
                    ):

                        newly_emitted_descendants.append(
                            descendant_family
                        )

                        queue_upward_bridges(
                            descendant_family
                        )

            for candidate in (
                newly_emitted_cluster
            ):

                expand_emitted(
                    candidate
                )

            for descendant_family in (
                newly_emitted_descendants
            ):

                expand_emitted(
                    descendant_family
                )

        # ------------------------------------------------------
        # Start with the selected root Family.
        # ------------------------------------------------------

        expand(
            root_family
        )

        # ------------------------------------------------------
        # Process queued upward structural frontiers.
        #
        # New frontiers may be discovered while earlier ones
        # are expanded, so continue until the queue is empty.
        # ------------------------------------------------------

        while upward_frontier:

            family = upward_frontier.popleft()

            if (
                family.publication_id
                in emitted_ids
            ):
                continue

            expand(
                family
            )

        return FamilyStream(
            families=tuple(
                stream
            )
        )