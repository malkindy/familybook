from familybook.publisher.index_column import (
    IndexColumn,
)
from familybook.publisher.index_pagination import (
    IndexPagination,
)
from familybook.publisher.person_index_entry import (
    PersonIndexEntry,
)
from familybook.renderer.measurement_result import (
    MeasurementBox,
)

from familybook.publisher.index_page import (
    IndexPage,
)

class IndexPaginator:
    """
    Pack measured Individual Index entries into explicit columns.

    Entry order is preserved.

    All physical dimensions supplied to this component are expressed
    in points.
    """

    def paginate(
        self,
        entries: tuple[PersonIndexEntry, ...],
        measurements: tuple[MeasurementBox, ...],
        column_height_points: float,
        entry_spacing_points: float,
        columns_per_page: int,
    ) -> IndexPagination:

        if len(entries) != len(measurements):
            raise ValueError(
                "Index entry and measurement counts differ."
            )

        columns: list[IndexColumn] = []

        current_entries: list[
            PersonIndexEntry
        ] = []

        current_height = 0.0

        for entry, measurement in zip(
            entries,
            measurements,
        ):

            if measurement.height > column_height_points:
                raise ValueError(
                    "Index entry exceeds column height."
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
                    IndexColumn(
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
                IndexColumn(
                    entries=tuple(
                        current_entries
                    )
                )
            )

        if columns_per_page < 1:
            raise ValueError(
                "Index columns per page must be at least one."
            )

        column_tuple = tuple(
            columns
        )

        pages = tuple(
            IndexPage(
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

        return IndexPagination(
            columns=column_tuple,
            pages=pages,
        )