"""
Family Book Layout Subsystem

Family Router.

Calculates deterministic relationship routing for one
already-placed Family Unit.

Routing consumes placement.
Routing does not modify placement.
"""

from familybook.layout.geometry.family_unit_placement import (
    FamilyUnitPlacement,
)

from familybook.layout.routing.routing_point import (
    RoutingPoint,
)

from familybook.layout.routing.orthogonal_segment import (
    OrthogonalSegment,
)

from familybook.layout.routing.relationship_path import (
    RelationshipPath,
)

from familybook.layout.routing.family_routing import (
    FamilyRouting,
)

class FamilyRouter:
    """
    Calculate relationship routes for one Family Unit.
    """

    def route(
        self,
        placement: FamilyUnitPlacement,
    ) -> FamilyRouting:
        """
        Route all currently supported relationships for
        one placed Family Unit.
        """

        paths = [
            self.route_spouse(
                placement
            )
        ]

        child_row_count = (
            self._child_row_count(
                placement
            )
        )

        if child_row_count == 1:

            paths.append(
                self.route_parent_child_single_row(
                    placement
                )
            )

        elif child_row_count > 1:

            paths.append(
                self.route_parent_child_multi_row(
                    placement
                )
            )

        return FamilyRouting(
            family_id=(
                placement.family.publication_id
            ),
            paths=tuple(
                paths
            ),
        )

    def _spouse_midpoint(
        self,
        placement: FamilyUnitPlacement,
    ) -> RoutingPoint:
        """
        Return the midpoint of the physical spouse
        relationship gap.
        """

        husband = placement.husband
        wife = placement.wife

        wife_edge_x = (
            wife.x
            + wife.width
        )

        husband_edge_x = (
            husband.x
        )

        return RoutingPoint(
            x=(
                wife_edge_x
                + husband_edge_x
            )
            / 2,
            y=(
                husband.y
                + husband.height / 2
            ),
        )
    def _child_row_line_y(
        self,
        placement: FamilyUnitPlacement,
    ) -> float:
        """
        Return the horizontal relationship-line Y
        coordinate for the first child row.

        The line is positioned halfway between the
        spouse-row bottom and the child-row top.
        """

        if not placement.children:
            raise ValueError(
                "Family has no child placements"
            )

        spouse_bottom = (
            placement.husband.y
            + placement.husband.height
        )

        child_row_top = (
            placement.children[0].y
        )

        return (
            spouse_bottom
            + (
                child_row_top
                - spouse_bottom
            )
            / 2
        )
    def _child_row_span(
        self,
        placement: FamilyUnitPlacement,
    ) -> tuple[
        float,
        float,
    ]:
        """
        Return the leftmost and rightmost child-centre
        X coordinates for one physical child row.
        """

        if not placement.children:
            raise ValueError(
                "Family has no child placements"
            )

        centers = tuple(
            child.x
            + child.width / 2
            for child in placement.children
        )

        return (
            min(centers),
            max(centers),
        )

    def route_spouse(
        self,
        placement: FamilyUnitPlacement,
    ) -> RelationshipPath:
        """
        Route the spouse relationship.

        The spouse line joins the facing horizontal
        midpoints of the husband and wife Person Boxes.
        """

        husband = placement.husband
        wife = placement.wife

        husband_anchor = RoutingPoint(
            x=husband.x,
            y=(
                husband.y
                + husband.height / 2
            ),
        )

        wife_anchor = RoutingPoint(
            x=(
                wife.x
                + wife.width
            ),
            y=(
                wife.y
                + wife.height / 2
            ),
        )

        segment = OrthogonalSegment(
            start=husband_anchor,
            end=wife_anchor,
        )

        return RelationshipPath(
            relationship_type="SPOUSE",
            segments=(
                segment,
            ),
        )

    def route_parent_child_single_row(
        self,
        placement: FamilyUnitPlacement,
    ) -> RelationshipPath:
        """
        Route a parent-child relationship for a Family
        whose children occupy exactly one physical row.
        """

        if not placement.children:
            raise ValueError(
                "Family has no child placements"
            )

        spouse_midpoint = self._spouse_midpoint(
            placement
        )

        child_line_y = self._child_row_line_y(
            placement
        )

        left_x, right_x = self._child_row_span(
            placement
        )

        segments = []

        #
        # Vertical trunk from the spouse relationship
        # midpoint to the child-row relationship line.
        #

        segments.append(
            OrthogonalSegment(
                start=spouse_midpoint,
                end=RoutingPoint(
                    x=spouse_midpoint.x,
                    y=child_line_y,
                ),
            )
        )

        #
        # Horizontal child-row relationship line.
        #

        segments.append(
            OrthogonalSegment(
                start=RoutingPoint(
                    x=left_x,
                    y=child_line_y,
                ),
                end=RoutingPoint(
                    x=right_x,
                    y=child_line_y,
                ),
            )
        )

        #
        # Vertical drops from the child-row line to
        # each child box.
        #

        for child in placement.children:

            child_center_x = (
                child.x
                + child.width / 2
            )

            segments.append(
                OrthogonalSegment(
                    start=RoutingPoint(
                        x=child_center_x,
                        y=child_line_y,
                    ),
                    end=RoutingPoint(
                        x=child_center_x,
                        y=child.y,
                    ),
                )
            )

        return RelationshipPath(
            relationship_type="PARENT_CHILD",
            segments=tuple(
                segments
            ),
        )

    def _child_row_count(
        self,
        placement: FamilyUnitPlacement,
    ) -> int:
        """
        Return the number of distinct physical child rows.
        """

        if not placement.children:
            return 0

        row_y_values = {
            child.y
            for child in placement.children
        }

        return len(
            row_y_values
        )

    def _child_rows(
        self,
        placement: FamilyUnitPlacement,
    ) -> tuple[
        tuple,
        ...,
    ]:
        """
        Return physical child rows ordered from top
        to bottom.

        Child order within each row remains the existing
        placement order.
        """

        rows = {}

        for child in placement.children:

            rows.setdefault(
                child.y,
                [],
            ).append(
                child
            )

        return tuple(
            tuple(
                rows[y]
            )
            for y in sorted(
                rows
            )
        )


    def _routing_corridor_x(
        self,
        placement: FamilyUnitPlacement,
    ) -> float:
        """
        Return the X coordinate of the shared vertical
        continuation route inside the reserved left
        routing corridor.
        """

        if not placement.children:
            raise ValueError(
                "Family has no child placements"
            )

        leftmost_child_x = min(
            child.x
            for child in placement.children
        )

        corridor_left = (
            placement.x
        )

        corridor_right = (
            leftmost_child_x
        )

        return (
            corridor_left
            + (
                corridor_right
                - corridor_left
            )
            / 2
        )

    def _child_row_line_y_for_row(
        self,
        placement: FamilyUnitPlacement,
        row_index: int,
    ) -> float:
        """
        Return the relationship-line Y coordinate for
        one physical child row.

        Row zero is positioned halfway between the spouse
        row and the first child row.

        Later rows are positioned halfway between the
        previous child-row bottom and the current
        child-row top.
        """

        rows = self._child_rows(
            placement
        )

        if (
            row_index < 0
            or row_index >= len(rows)
        ):
            raise IndexError(
                "child row index out of range"
            )

        current_row = rows[
            row_index
        ]

        current_top = (
            current_row[0].y
        )

        if row_index == 0:

            previous_bottom = (
                placement.husband.y
                + placement.husband.height
            )

        else:

            previous_row = rows[
                row_index - 1
            ]

            previous_bottom = (
                previous_row[0].y
                + previous_row[0].height
            )

        return (
            previous_bottom
            + (
                current_top
                - previous_bottom
            )
            / 2
        )

    def _child_row_span_for_row(
        self,
        row,
    ) -> tuple[
        float,
        float,
    ]:
        """
        Return the leftmost and rightmost child-centre
        X coordinates for one physical child row.
        """

        if not row:
            raise ValueError(
                "child row must not be empty"
            )

        centers = tuple(
            child.x
            + child.width / 2
            for child in row
        )

        return (
            min(centers),
            max(centers),
        )

    def route_parent_child_multi_row(
        self,
        placement: FamilyUnitPlacement,
    ) -> RelationshipPath:
        """
        Route a parent-child relationship for a Family
        whose children occupy multiple physical rows.
        """

        rows = self._child_rows(
            placement
        )

        if len(rows) < 2:
            raise ValueError(
                "Family does not have multiple child rows"
            )

        spouse_midpoint = self._spouse_midpoint(
            placement
        )

        corridor_x = self._routing_corridor_x(
            placement
        )

        segments = []

        first_row_line_y = (
            self._child_row_line_y_for_row(
                placement,
                0,
            )
        )

        #
        # Parent trunk from spouse midpoint to the
        # first child-row relationship line.
        #

        segments.append(
            OrthogonalSegment(
                start=spouse_midpoint,
                end=RoutingPoint(
                    x=spouse_midpoint.x,
                    y=first_row_line_y,
                ),
            )
        )

        row_line_y_values = []

        for row_index, row in enumerate(
            rows
        ):

            row_line_y = (
                self._child_row_line_y_for_row(
                    placement,
                    row_index,
                )
            )

            row_line_y_values.append(
                row_line_y
            )

            _, right_x = (
                self._child_row_span_for_row(
                    row
                )
            )

            #
            # Horizontal row line extends from the
            # continuation corridor to the rightmost
            # child centre.
            #

            segments.append(
                OrthogonalSegment(
                    start=RoutingPoint(
                        x=corridor_x,
                        y=row_line_y,
                    ),
                    end=RoutingPoint(
                        x=right_x,
                        y=row_line_y,
                    ),
                )
            )

            #
            # Child drops for this row.
            #

            for child in row:

                child_center_x = (
                    child.x
                    + child.width / 2
                )

                segments.append(
                    OrthogonalSegment(
                        start=RoutingPoint(
                            x=child_center_x,
                            y=row_line_y,
                        ),
                        end=RoutingPoint(
                            x=child_center_x,
                            y=child.y,
                        ),
                    )
                )

        #
        # Shared vertical continuation line through
        # the reserved routing corridor.
        #

        segments.append(
            OrthogonalSegment(
                start=RoutingPoint(
                    x=corridor_x,
                    y=min(
                        row_line_y_values
                    ),
                ),
                end=RoutingPoint(
                    x=corridor_x,
                    y=max(
                        row_line_y_values
                    ),
                ),
            )
        )

        return RelationshipPath(
            relationship_type="PARENT_CHILD",
            segments=tuple(
                segments
            ),
        )