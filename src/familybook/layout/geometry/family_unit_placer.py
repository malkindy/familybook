"""
Family Book Layout Subsystem

Family Unit Placer.

Calculates physical Person Box positions within one
Family Unit.

The placer:

- uses the pre-calculated FamilyGeometryProfile;
- preserves authoritative child order;
- places children in RTL physical order;
- places the husband on the right;
- places the wife on the left;
- centres each physical row within the Family Unit;
- applies Theme-provided spouse, sibling, generation,
  and child-row gaps.

It performs no relationship routing, Chart Chunk
placement, Theme loading, content formatting, or
rendering.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.family_unit_placement import (
    FamilyUnitPlacement,
)

from familybook.layout.geometry.person_box_placement import (
    PersonBoxPlacement,
)

from familybook.layout.publication.model import (
    Family,
)


class FamilyUnitPlacer:
    """
    Calculate physical placement within one Family Unit.
    """

    def _destination_id(
        self,
        person_id: str,
        family_id: str,
        role: str,
    ) -> str:
        """
        Build the deterministic destination identifier for one
        published Person occurrence.
        """

        return (
            f"person-{person_id}-"
            f"family-{family_id}-"
            f"{role.lower()}"
        )

    def place(
        self,
        family: Family,
        profile: FamilyGeometryProfile,
        x: float,
        y: float,
        box_width: float,
        box_height: float,
        spouse_gap: float,
        sibling_gap: float,
        generation_gap: float,
        child_row_gap: float,
        child_row_routing_corridor: float,
    ) -> FamilyUnitPlacement:
        """
        Place the spouses and children of one Family Unit.

        x and y identify the top-left origin of the
        Family Unit.

        All dimensions are expressed in millimetres.
        """

        if profile.family_id != family.publication_id:
            raise ValueError(
                "FamilyGeometryProfile does not belong "
                f"to Family {family.publication_id}"
            )

        if box_width <= 0:
            raise ValueError(
                "box_width must be greater than zero"
            )

        if box_height <= 0:
            raise ValueError(
                "box_height must be greater than zero"
            )

        if spouse_gap < 0:
            raise ValueError(
                "spouse_gap must not be negative"
            )

        if sibling_gap < 0:
            raise ValueError(
                "sibling_gap must not be negative"
            )

        if generation_gap < 0:
            raise ValueError(
                "generation_gap must not be negative"
            )

        if child_row_gap < 0:
            raise ValueError(
                "child_row_gap must not be negative"
            )
        if child_row_routing_corridor < 0:
            raise ValueError(
                "child_row_routing_corridor must not be negative"
            )
        if family.father is None:
            raise ValueError(
                "Family has no father"
            )

        if family.mother is None:
            raise ValueError(
                "Family has no mother"
            )

        if profile.child_count != len(
            family.children
        ):
            raise ValueError(
                "FamilyGeometryProfile child count does "
                "not match Family"
            )

        #
        # Spouse row.
        #
        # The row is centred inside the overall Family
        # Unit width.
        #

        spouse_row_x = (
            x
            + (
                profile.required_width
                - profile.spouse_row_width
            )
            / 2
        )

        #
        # RTL spouse positioning:
        #
        #   right                  left
        #
        #   husband --- gap --- wife
        #
        # x coordinates increase toward the right,
        # therefore the wife receives the lower x value.
        #

        wife_x = spouse_row_x

        husband_x = (
            spouse_row_x
            + box_width
            + spouse_gap
        )

        husband = PersonBoxPlacement(
            person=family.father,
            family_id=family.publication_id,
            role="FATHER",
            destination_id=self._destination_id(
                person_id=family.father.publication_id,
                family_id=family.publication_id,
                role="FATHER",
            ),
            x=husband_x,
            y=y,
            width=box_width,
            height=box_height,
        )

        wife = PersonBoxPlacement(
            person=family.mother,
            family_id=family.publication_id,
            role="MOTHER",
            destination_id=self._destination_id(
                person_id=family.mother.publication_id,
                family_id=family.publication_id,
                role="MOTHER",
            ),
            x=wife_x,
            y=y,
            width=box_width,
            height=box_height,
        )

        #
        # Children.
        #

        child_placements = []

        if family.children:

            if profile.child_row_capacity <= 0:
                raise ValueError(
                    "Family children cannot be placed "
                    "because child_row_capacity is zero"
                )

            child_y = (
                y
                + box_height
                + generation_gap
            )

            child_position = 0

            while child_position < len(
                family.children
            ):

                row_children = family.children[
                    child_position:
                    child_position
                    + profile.child_row_capacity
                ]

                row_count = len(
                    row_children
                )

                row_width = (
                    (row_count * box_width)
                    + (
                        max(
                            0,
                            row_count - 1,
                        )
                        * sibling_gap
                    )
                )

                #
                # Child-row horizontal placement.
                #
                # Single-row Families remain centred.
                #
                # Multi-row Families reserve the routing
                # corridor on the left side. The child
                # row therefore occupies the right side
                # of the Family Unit.
                #

                if profile.child_row_count > 1:

                    row_x = (
                        x
                        + profile.required_width
                        - row_width
                    )

                else:

                    row_x = (
                        x
                        + (
                            profile.required_width
                            - row_width
                        )
                        / 2
                    )

                #
                # RTL child placement.
                #
                # The first child in the authoritative
                # sequence occupies the rightmost box.
                #

                rightmost_x = (
                    row_x
                    + row_width
                    - box_width
                )

                for index, child in enumerate(
                    row_children
                ):

                    child_x = (
                        rightmost_x
                        - (
                            index
                            * (
                                box_width
                                + sibling_gap
                            )
                        )
                    )

                    child_placements.append(
                        PersonBoxPlacement(
                            person=child,
                            family_id=family.publication_id,
                            role="CHILD",
                            destination_id=self._destination_id(
                                person_id=child.publication_id,
                                family_id=family.publication_id,
                                role="CHILD",
                            ),
                            x=child_x,
                            y=child_y,
                            width=box_width,
                            height=box_height,
                        )
                    )

                child_position += row_count

                child_y += (
                    box_height
                    + child_row_gap
                )

        return FamilyUnitPlacement(
            family=family,
            x=x,
            y=y,
            width=profile.required_width,
            height=profile.required_height,
            husband=husband,
            wife=wife,
            children=tuple(
                child_placements
            ),
        )