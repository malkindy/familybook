"""
Family Book Layout Subsystem

Child Row Calculator.

Calculates how many fixed-width Person boxes can occupy
one physical child row within a supplied horizontal width.

The calculation uses:

- available width;
- Person-box width; and
- sibling gap.

It performs no placement, page allocation, or routing.
"""

from math import floor


class ChildRowCalculator:
    """
    Calculates physical child-row capacity.
    """

    def capacity(
        self,
        available_width: float,
        box_width: float,
        sibling_gap: float,
    ) -> int:
        """
        Return the maximum number of Person boxes that
        can fit within available_width.

        For n boxes:

            required width =
                n * box_width
                + (n - 1) * sibling_gap

        Therefore:

            n <=
                (available_width + sibling_gap)
                /
                (box_width + sibling_gap)
        """

        if available_width <= 0:
            return 0

        if box_width <= 0:
            raise ValueError(
                "box_width must be greater than zero"
            )

        if sibling_gap < 0:
            raise ValueError(
                "sibling_gap must not be negative"
            )

        return max(
            0,
            floor(
                (
                    available_width
                    + sibling_gap
                )
                /
                (
                    box_width
                    + sibling_gap
                )
            ),
        )