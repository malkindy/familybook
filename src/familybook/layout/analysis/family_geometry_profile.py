"""
Family Book Layout Subsystem

Family Geometry Profile.

Defines immutable per-Family geometry analysis results.

These objects describe predicted physical requirements for
one Family Unit under a supplied Theme and Chart Area.

They do not perform placement or routing.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class FamilyGeometryProfile:
    """
    Predicted geometry for one Family Unit.

    family_id
        Publication Family identifier.

    child_count
        Number of children belonging to the Family.

    child_row_capacity
        Maximum number of child Person boxes that can fit
        within one physical child row under the supplied
        available width.

    child_row_count
        Number of physical child rows required.

    spouse_row_width
        Physical width required by the husband/wife row.

    widest_child_row_width
        Physical width required by the widest child row.

    required_width
        Overall predicted Family Unit width.

    required_height
        Overall predicted Family Unit height.

    fits_chart_width
        True where required_width does not exceed the
        supplied Chart Area width.

    fits_chart_height
        True where required_height does not exceed the
        supplied Chart Area height.

    fits_single_chart_chunk
        True only where both width and height fit.
    """

    family_id: str

    child_count: int

    child_row_capacity: int
    child_row_count: int

    spouse_row_width: float
    widest_child_row_width: float

    required_width: float
    required_height: float

    fits_chart_width: bool
    fits_chart_height: bool
    fits_single_chart_chunk: bool