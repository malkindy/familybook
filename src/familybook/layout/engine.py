"""
=============================================================
Family Book Layout Engine

Layout Engine

Coordinates the complete layout process.

The Layout Engine is the public entry point into the
layout subsystem.

=============================================================
"""

from .publication.builder import PublicationBuilder
from familybook.db.contracts import (
    PublicationGraphDataResult,
)


class LayoutEngine:
    """
    Coordinates the complete layout process.
    """

    def build(
        self,
        data: PublicationGraphDataResult,
    ):
        """
        Build the complete Publication Graph from
        normalized persistence data.

        This path does not expose SQL or database
        connections to PublicationBuilder.
        """

        publication = PublicationBuilder().build_from_data(
            data
        )
        return publication