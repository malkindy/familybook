"""
Family Book Layout Subsystem

Generation Index

Stores the structural occurrences produced by
generation traversal of a Branch.

The Generation Index does not duplicate the
Publication graph.

Every occurrence references an existing Person
or Family through its publication identifier.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class FamilyOccurrence:
    """
    Structural occurrence of a Family within
    generation traversal.

    A Family may be encountered within a particular
    generational context of the Branch.

    Provenance records how this occurrence was
    reached during traversal.
    """

    family_id: str
    generation: int

    source_family_id: str | None
    source_person_id: str | None
    transition_type: str

@dataclass(frozen=True)
class PersonOccurrence:
    """
    Structural occurrence of a Person within a
    particular Family context.

    The same Publication Person may have multiple
    occurrences.

    role identifies how the Person participates
    in the Family occurrence.

    Supported initial roles are:

        FATHER
        MOTHER
        CHILD
    """

    person_id: str
    family_id: str
    role: str
    generation: int


@dataclass(frozen=True)
class GenerationIndex:
    """
    Structural generation index over an existing
    Publication graph.

    family_occurrences contains the Family
    structures discovered during traversal.

    person_occurrences contains the Person
    appearances belonging to those Family
    structures.

    Multiple PersonOccurrences may reference the
    same Publication Person.
    """

    family_occurrences: tuple[
        FamilyOccurrence,
        ...,
    ]

    person_occurrences: tuple[
        PersonOccurrence,
        ...,
    ]