"""
=============================================================
Family Book Layout Engine

Publication Model

Defines the in-memory publication graph used by the
Layout Engine.

The Publication Builder constructs this graph from the
Family Book database.

All subsequent stages of the Layout Engine operate
exclusively on this model.

=============================================================
"""


# =============================================================
# Publication
# =============================================================

class Publication:
    """
    Complete in-memory publication graph.
    """

    def __init__(self):

        #
        # Persons.
        #
        # Key:
        #     publication_id
        #

        self.persons = {}

        #
        # Families.
        #
        # Key:
        #     publication_id
        #

        self.families = {}


# =============================================================
# Person
# =============================================================

class Person:
    """
    Publication person.
    """

    def __init__(self):

        #
        # Identity.
        #

        self.publication_id = None
        
        #
        # Temporary database identity.
        # Used only while the Publication Builder
        # constructs the graph.
        #

        self.database_id = None

        self.gedcom_id = None

        self.display_name = None

        self.sex = None

        #
        # Birth.
        #

        self.birth_qualifier = None

        self.birth_calendar = None

        self.birth_year = None

        self.birth_month = None

        self.birth_day = None

        self.birth_end_calendar = None

        self.birth_end_year = None

        self.birth_end_month = None

        self.birth_end_day = None

        #
        # Death.
        #

        self.death_qualifier = None

        self.death_calendar = None

        self.death_year = None

        self.death_month = None

        self.death_day = None

        self.death_end_calendar = None

        self.death_end_year = None

        self.death_end_month = None

        self.death_end_day = None

        #
        # Relationships.
        #

        #
        # Family in which this person is a child.
        #

        self.parent_family = None

        #
        # Families in which this person is a spouse.
        #

        self.spouse_families = []

# =============================================================
# Family
# =============================================================

class Family:
    """
    Publication family.
    """

    def __init__(self):

        #
        # Identity.
        #

        self.publication_id = None
        #
        # Temporary database identity.
        # Used only while the Publication Builder
        # constructs the graph.
        #

        self.database_id = None

        #
        # Temporary database references.
        # Used only while the Publication Builder
        # constructs the graph.
        #

        self.spouse_1_id = None

        self.spouse_2_id = None

        #
        # Relationships.
        #

        self.father = None

        self.mother = None

        self.children = []