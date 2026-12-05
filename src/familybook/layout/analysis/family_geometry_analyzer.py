"""
Family Book Layout Subsystem

Family Geometry Analyzer.

Calculates predicted physical requirements for one
Family Unit under a supplied geometry configuration.

The analyzer uses the existing ChildRowCalculator.

It performs no Theme loading, database access, page
allocation, placement, or routing.
"""

from math import ceil

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.child_row_calculator import (
    ChildRowCalculator,
)

from familybook.layout.publication.model import (
    Family,
)


class FamilyGeometryAnalyzer:
    """
    Calculates predicted geometry for one Family Unit.
    """

    def __init__(
        self,
        child_row_calculator: ChildRowCalculator | None = None,
    ) -> None:

        self._child_row_calculator = (
            child_row_calculator
            if child_row_calculator is not None
            else ChildRowCalculator()
        )

    def analyze(
        self,
        family: Family,
        chart_width: float,
        chart_height: float,
        box_width: float,
        box_height: float,
        spouse_gap: float,
        sibling_gap: float,
        generation_gap: float,
        child_row_gap: float,
        child_row_routing_corridor: float,
    ) -> FamilyGeometryProfile:
        """
        Calculate the predicted physical geometry required
        by one Family Unit.
        """

        if chart_width <= 0:
            raise ValueError(
                "chart_width must be greater than zero"
            )

        if chart_height <= 0:
            raise ValueError(
                "chart_height must be greater than zero"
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
        child_count = len(
            family.children
        )

        spouse_row_width = (
            (2 * box_width)
            + spouse_gap
        )

        child_row_capacity = (
            self._child_row_calculator.capacity(
                available_width=chart_width,
                box_width=box_width,
                sibling_gap=sibling_gap,
            )
        )

        if (
            child_row_capacity > 0
            and child_count > child_row_capacity
        ):

            routing_width = (
                chart_width
                - child_row_routing_corridor
            )

            child_row_capacity = (
                self._child_row_calculator.capacity(
                    available_width=routing_width,
                    box_width=box_width,
                    sibling_gap=sibling_gap,
                )
            )

        if child_count == 0:

            child_row_count = 0
            widest_child_row_width = 0.0

            required_height = box_height

        else:

            if child_row_capacity == 0:
                child_row_count = 0
                widest_child_row_width = 0.0

                required_height = float(
                    "inf"
                )

            else:

                child_row_count = ceil(
                    child_count
                    / child_row_capacity
                )

                children_in_widest_row = min(
                    child_count,
                    child_row_capacity,
                )

                widest_child_row_width = (
                    (
                        children_in_widest_row
                        * box_width
                    )
                    +
                    (
                        max(
                            0,
                            children_in_widest_row - 1,
                        )
                        * sibling_gap
                    )
                )

                required_height = (
                    box_height
                    + generation_gap
                    + (
                        child_row_count
                        * box_height
                    )
                    + (
                        max(
                            0,
                            child_row_count - 1,
                        )
                        * child_row_gap
                    )
                )

        if child_row_count > 1:

            child_layout_width = (
                widest_child_row_width
                + child_row_routing_corridor
            )

        else:

            child_layout_width = (
                widest_child_row_width
            )

        required_width = max(
            spouse_row_width,
            child_layout_width,
        )

        fits_chart_width = (
            required_width
            <= chart_width
        )

        fits_chart_height = (
            required_height
            <= chart_height
        )

        fits_single_chart_chunk = (
            fits_chart_width
            and fits_chart_height
        )

        return FamilyGeometryProfile(
            family_id=family.publication_id,
            child_count=child_count,
            child_row_capacity=(
                child_row_capacity
            ),
            child_row_count=(
                child_row_count
            ),
            spouse_row_width=(
                spouse_row_width
            ),
            widest_child_row_width=(
                widest_child_row_width
            ),
            required_width=(
                required_width
            ),
            required_height=(
                required_height
            ),
            fits_chart_width=(
                fits_chart_width
            ),
            fits_chart_height=(
                fits_chart_height
            ),
            fits_single_chart_chunk=(
                fits_single_chart_chunk
            ),
        )