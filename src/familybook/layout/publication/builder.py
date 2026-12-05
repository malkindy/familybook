"""
=============================================================
Family Book Layout Engine

Publication Builder

Builds the in-memory publication graph from the
Family Book database.

=============================================================
"""

from .model import Publication
from familybook.db.contracts import (
    PublicationGraphDataResult,
)


class PublicationBuilder:
    """
    Builds the publication graph.
    """

    def build_from_data(
        self,
        data: PublicationGraphDataResult,
    ):
        """
        Construct the complete Publication Graph
        from normalized persistence data.

        This path does not execute SQL.
        """

        publication = Publication()

        self._build_persons_from_data(
            publication,
            data,
        )

        self._build_families_from_data(
            publication,
            data,
        )

        self._connect_spouses(
            publication
        )

        self._connect_children_from_data(
            publication,
            data,
        )

        self._connect_parent_families(
            publication
        )

        return publication

    def _build_persons_from_data(
        self,
        publication,
        data: PublicationGraphDataResult,
    ):
        """
        Build Publication Persons from normalized
        persistence data.
        """

        from .model import Person

        for row in data.persons:

            person = Person()

            #
            # Temporary database identity.
            #

            person.database_id = row.person_id

            #
            # Identity.
            #

            person.publication_id = row.publication_id
            person.gedcom_id = row.gedcom_id
            person.display_name = row.name_original
            person.sex = row.sex

            #
            # Birth.
            #

            person.birth_qualifier = (
                row.birth_date_qualifier
            )

            person.birth_calendar = (
                row.birth_calendar
            )

            person.birth_year = (
                row.birth_year
            )

            person.birth_month = (
                row.birth_month
            )

            person.birth_day = (
                row.birth_day
            )

            person.birth_end_calendar = (
                row.birth_end_calendar
            )

            person.birth_end_year = (
                row.birth_end_year
            )

            person.birth_end_month = (
                row.birth_end_month
            )

            person.birth_end_day = (
                row.birth_end_day
            )

            #
            # Death.
            #

            person.death_qualifier = (
                row.death_date_qualifier
            )

            person.death_calendar = (
                row.death_calendar
            )

            person.death_year = (
                row.death_year
            )

            person.death_month = (
                row.death_month
            )

            person.death_day = (
                row.death_day
            )

            person.death_end_calendar = (
                row.death_end_calendar
            )

            person.death_end_year = (
                row.death_end_year
            )

            person.death_end_month = (
                row.death_end_month
            )

            person.death_end_day = (
                row.death_end_day
            )

            publication.persons[
                person.publication_id
            ] = person

    def _build_families_from_data(
        self,
        publication,
        data: PublicationGraphDataResult,
    ):
        """
        Build Publication Families from normalized
        persistence data.
        """

        from .model import Family

        for row in data.families:

            family = Family()

            #
            # Temporary database identity.
            #

            family.database_id = row.family_id

            #
            # Identity.
            #

            family.publication_id = (
                row.publication_id
            )

            #
            # Temporary database references.
            #

            family.spouse_1_id = (
                row.spouse_1_id
            )

            family.spouse_2_id = (
                row.spouse_2_id
            )

            publication.families[
                family.publication_id
            ] = family

    def _connect_children_from_data(
        self,
        publication,
        data: PublicationGraphDataResult,
    ):
        """
        Connect children to Families from normalized
        persistence data.
        """

        for row in data.family_children:

            family = None

            for candidate in publication.families.values():

                if (
                    candidate.database_id
                    != row.family_id
                ):
                    continue

                family = candidate
                break

            if family is None:
                continue

            for person in publication.persons.values():

                if (
                    person.database_id
                    != row.child_person_id
                ):
                    continue

                family.children.append(
                    person
                )

                break

    def _connect_spouses(self, publication):
        """
        Connect husbands and wives to their families.
        """

        for family in publication.families.values():

            #
            # Father.
            #

            if family.spouse_1_id is not None:

                for person in publication.persons.values():

                    if person.database_id != family.spouse_1_id:
                        continue

                    family.father = person
                    person.spouse_families.append(
                        family
                    )

                    break

            #
            # Mother.
            #

            if family.spouse_2_id is not None:

                for person in publication.persons.values():

                    if person.database_id != family.spouse_2_id:
                        continue

                    family.mother = person
                    person.spouse_families.append(
                        family
                )
                    break

    def _connect_parent_families(self, publication):
        """
        Connect every person to the family in which
        they are a child.
        """

        for family in publication.families.values():

            for child in family.children:

                child.parent_family = family