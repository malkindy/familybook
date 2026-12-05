"""
Family Book Layout Subsystem

Family Row Allocator.

Allocates consecutive Family Units into one horizontal
Family Allocation Row.

The allocator:

- preserves Family Stream order;
- uses predicted Family geometry;
- applies FAMILY_GAP only between adjacent Families;
- stops when the next consecutive Family does not fit;
- never skips a Family to search for a smaller one.

It performs no vertical Chart Chunk allocation,
page allocation, placement, routing, or rendering.
"""

from familybook.layout.analysis.family_geometry_profile import (
    FamilyGeometryProfile,
)

from familybook.layout.geometry.family_allocation_row import (
    FamilyAllocationRow,
)

from familybook.layout.publication.model import (
    Family,
)


class FamilyRowAllocator:
    """
    Allocates consecutive Family geometry profiles into
    one horizontal allocation row.
    """

    def allocate(
        self,
        profiles: tuple[
            FamilyGeometryProfile,
            ...,
        ],
        families: dict[
            str,
            Family,
        ],
        available_width: float,
        family_gap: float,
    ) -> FamilyAllocationRow:
        """
        Allocate as many consecutive Families as fit
        within available_width.

        Allocation always begins with profiles[0].

        The first Family requires only its own width.
        Every additional Family requires:

            FAMILY_GAP + Family required width
        """

        if available_width <= 0:

            raise ValueError(
                "available_width must be greater than zero"
            )

        if family_gap < 0:

            raise ValueError(
                "family_gap must not be negative"
            )

        if not profiles:

            raise ValueError(
                "profiles must contain at least one "
                "FamilyGeometryProfile"
            )

        first_profile = profiles[0]

        if (
            first_profile.required_width
            > available_width
        ):

            raise ValueError(
                "First Family does not fit within "
                "available row width"
            )

        allocated_profiles = [
            first_profile
        ]

        used_width = (
            first_profile.required_width
        )

        row_height = (
            first_profile.required_height
        )

        for profile in profiles[1:]:

            additional_width = (
                family_gap
                + profile.required_width
            )

            if (
                used_width
                + additional_width
                > available_width
            ):

                break

            allocated_profiles.append(
                profile
            )

            used_width += (
                additional_width
            )

            row_height = max(
                row_height,
                profile.required_height,
            )

        allocated_families = []

        for profile in allocated_profiles:

            family = families.get(
                profile.family_id
            )

            if family is None:

                raise ValueError(
                    "FamilyGeometryProfile references "
                    f"unknown Family: "
                    f"{profile.family_id}"
                )

            allocated_families.append(
                family
            )

        return FamilyAllocationRow(
            families=tuple(
                allocated_families
            ),
            used_width=used_width,
            available_width=available_width,
            row_height=row_height,
        )