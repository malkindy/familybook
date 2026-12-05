"""
Family Book Layout Subsystem

Publication Router.

Calculates complete ordered relationship routing for one
already-placed Publication.

Routing consumes placement.
Routing does not modify placement.
"""

from familybook.layout.geometry.publication_placement import (
    PublicationPlacement,
)

from familybook.layout.routing.family_router import (
    FamilyRouter,
)

from familybook.layout.routing.publication_routing import (
    PublicationRouting,
)


class PublicationRouter:
    """
    Route every placed Family in one Publication.
    """

    def __init__(
        self,
        family_router: FamilyRouter | None = None,
    ) -> None:

        self._family_router = (
            family_router
            if family_router is not None
            else FamilyRouter()
        )

    def route(
        self,
        placement: PublicationPlacement,
    ) -> PublicationRouting:
        """
        Route every Family Unit in preserved Publication
        placement order.
        """

        families = []

        for branch in placement.branches:

            for chunk in branch.chunks:

                for row in chunk.rows:

                    for family in row.families:

                        families.append(
                            self._family_router.route(
                                family
                            )
                        )

        return PublicationRouting(
            families=tuple(
                families
            )
        )