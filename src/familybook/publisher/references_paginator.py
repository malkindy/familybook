from familybook.publisher.reference_entry import (
    ReferenceEntry,
)
from familybook.publisher.references_column import (
    ReferencesColumn,
)
from familybook.publisher.references_page import (
    ReferencesPage,
)
from familybook.publisher.references_pagination import (
    ReferencesPagination,
)
from familybook.renderer.measurement_result import (
    MeasurementBox,
)


class ReferencesPaginator:
    """
    Pack measured References entries into explicit columns.

    Publication-authored entry order is preserved.

    All physical dimensions supplied to this component are expressed
    in points.
    """

    def paginate(
        self,
        entries: tuple[ReferenceEntry, ...],
        measurements: tuple[MeasurementBox, ...],
        column_height_points: float,
        entry_spacing_points: float,
        columns_per_page: int,
    ) -> ReferencesPagination:

        if len(entries) != len(measurements):
            raise ValueError(
                "References entry and measurement counts differ."
            )

        columns: list[ReferencesColumn] = []

        current_entries: list[
            ReferenceEntry
        ] = []

        current_height = 0.0

        for entry, measurement in zip(
            entries,
            measurements,
        ):

            if measurement.height > column_height_points:
                raise ValueError(
                    "References entry exceeds column height."
                )

            additional_height = measurement.height

            if current_entries:
                additional_height += (
                    entry_spacing_points
                )

            if (
                current_entries
                and (
                    current_height
                    + additional_height
                    > column_height_points
                )
            ):
                columns.append(
                    ReferencesColumn(
                        entries=tuple(
                            current_entries
                        )
                    )
                )

                current_entries = []
                current_height = 0.0
                additional_height = (
                    measurement.height
                )

            current_entries.append(
                entry
            )

            current_height += additional_height

        if current_entries:
            columns.append(
                ReferencesColumn(
                    entries=tuple(
                        current_entries
                    )
                )
            )

        if columns_per_page < 1:
            raise ValueError(
                "References columns per page must be at least one."
            )

        column_tuple = tuple(
            columns
        )

        pages = tuple(
            ReferencesPage(
                columns=column_tuple[
                    start:
                    start + columns_per_page
                ]
            )
            for start in range(
                0,
                len(column_tuple),
                columns_per_page,
            )
        )

        return ReferencesPagination(
            columns=column_tuple,
            pages=pages,
        )