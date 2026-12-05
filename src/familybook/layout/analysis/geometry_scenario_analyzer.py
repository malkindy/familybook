"""
Family Book Layout Subsystem

Geometry Scenario Analyzer.

Runs one GeometryScenario against a complete Publication
using the existing FamilyStream and Chart Chunk planning
components.

The analyzer produces comparative geometry measurements
without modifying the authoritative Theme.

It performs no rendering or permanent Theme changes.
"""

from statistics import mean, median

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.analysis.geometry_scenario import (
    GeometryScenario,
)

from familybook.layout.analysis.geometry_scenario_result import (
    GeometryScenarioResult,
)

from familybook.layout.geometry.chart_chunk_planner import (
    ChartChunkPlanner,
)

from familybook.layout.publication.model import (
    Publication,
)

from familybook.layout.structure.family_stream_builder import (
    FamilyStreamBuilder,
)

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
)


class GeometryScenarioAnalyzer:
    """
    Analyze one candidate geometry scenario against
    a complete Publication.
    """

    def __init__(
        self,
        family_geometry_analyzer: (
            FamilyGeometryAnalyzer | None
        ) = None,
        family_stream_builder: (
            FamilyStreamBuilder | None
        ) = None,
        chart_chunk_planner: (
            ChartChunkPlanner | None
        ) = None,
    ) -> None:

        self._family_geometry_analyzer = (
            family_geometry_analyzer
            if family_geometry_analyzer is not None
            else FamilyGeometryAnalyzer()
        )

        self._family_stream_builder = (
            family_stream_builder
            if family_stream_builder is not None
            else FamilyStreamBuilder()
        )

        self._chart_chunk_planner = (
            chart_chunk_planner
            if chart_chunk_planner is not None
            else ChartChunkPlanner()
        )

    def analyze(
        self,
        publication: Publication,
        branches,
        root_selector,
        scenario: GeometryScenario,
    ) -> GeometryScenarioResult:
        """
        Run one GeometryScenario against all supplied
        Publication Branches.
        """

        all_chunks = []

        all_rows = []

        total_families = 0

        oversized_families = 0

        for branch in branches:

            root_family = root_selector(
                branch
            )

            generation_index = (
                GenerationTraversal().traverse(
                    branch,
                    root_family,
                )
            )

            stream = (
                self._family_stream_builder.build(
                    root_family=root_family,
                    generation_index=generation_index,
                    families=publication.families,
                )
            )

            profiles = tuple(
                self._family_geometry_analyzer.analyze(
                    family=family,
                    chart_width=scenario.chart_width,
                    chart_height=scenario.chart_height,
                    box_width=scenario.box_width,
                    box_height=scenario.box_height,
                    spouse_gap=scenario.spouse_gap,
                    sibling_gap=scenario.sibling_gap,
                    generation_gap=(
                        scenario.generation_gap
                    ),
                    child_row_gap=(
                        scenario.child_row_gap
                    ),
                    child_row_routing_corridor=(
                        scenario.child_row_routing_corridor
                    ),
                )
                for family in stream.families
            )

            total_families += len(
                profiles
            )

            profile_position = 0

            while profile_position < len(
                profiles
            ):

                remaining_profiles = profiles[
                    profile_position:
                ]

                first_profile = (
                    remaining_profiles[0]
                )

                if (
                    first_profile.required_width
                    > scenario.chart_width
                    or
                    first_profile.required_height
                    > scenario.chart_height
                ):

                    oversized_families += 1

                    profile_position += 1

                    continue

                chunk = (
                    self._chart_chunk_planner.plan(
                        profiles=remaining_profiles,
                        families=publication.families,
                        available_width=(
                            scenario.chart_width
                        ),
                        available_height=(
                            scenario.chart_height
                        ),
                        family_gap=(
                            scenario.family_gap
                        ),
                    )
                )

                all_chunks.append(
                    chunk
                )

                all_rows.extend(
                    chunk.rows
                )

                profile_position += (
                    chunk.family_count
                )

        families_per_chunk = [
            chunk.family_count
            for chunk in all_chunks
        ]

        rows_per_chunk = [
            chunk.row_count
            for chunk in all_chunks
        ]

        row_used_widths = [
            row.used_width
            for row in all_rows
        ]

        row_remaining_widths = [
            row.remaining_width
            for row in all_rows
        ]

        chunk_used_heights = [
            chunk.used_height
            for chunk in all_chunks
        ]

        chunk_remaining_heights = [
            chunk.remaining_height
            for chunk in all_chunks
        ]

        single_family_chunks = sum(
            1
            for value in families_per_chunk
            if value == 1
        )

        multi_family_chunks = (
            len(all_chunks)
            - single_family_chunks
        )

        return GeometryScenarioResult(
            scenario_name=scenario.name,

            total_families=(
                total_families
            ),

            oversized_families=(
                oversized_families
            ),

            total_chart_chunks=(
                len(all_chunks)
            ),

            single_family_chunks=(
                single_family_chunks
            ),

            multi_family_chunks=(
                multi_family_chunks
            ),

            mean_families_per_chunk=(
                mean(families_per_chunk)
                if families_per_chunk
                else 0.0
            ),

            median_families_per_chunk=(
                median(families_per_chunk)
                if families_per_chunk
                else 0.0
            ),

            maximum_families_per_chunk=(
                max(families_per_chunk)
                if families_per_chunk
                else 0
            ),

            total_rows=(
                len(all_rows)
            ),

            mean_rows_per_chunk=(
                mean(rows_per_chunk)
                if rows_per_chunk
                else 0.0
            ),

            median_rows_per_chunk=(
                median(rows_per_chunk)
                if rows_per_chunk
                else 0.0
            ),

            maximum_rows_per_chunk=(
                max(rows_per_chunk)
                if rows_per_chunk
                else 0
            ),

            mean_used_width=(
                mean(row_used_widths)
                if row_used_widths
                else 0.0
            ),

            median_used_width=(
                median(row_used_widths)
                if row_used_widths
                else 0.0
            ),

            mean_remaining_width=(
                mean(row_remaining_widths)
                if row_remaining_widths
                else 0.0
            ),

            median_remaining_width=(
                median(row_remaining_widths)
                if row_remaining_widths
                else 0.0
            ),

            mean_used_height=(
                mean(chunk_used_heights)
                if chunk_used_heights
                else 0.0
            ),

            median_used_height=(
                median(chunk_used_heights)
                if chunk_used_heights
                else 0.0
            ),

            mean_remaining_height=(
                mean(chunk_remaining_heights)
                if chunk_remaining_heights
                else 0.0
            ),

            median_remaining_height=(
                median(chunk_remaining_heights)
                if chunk_remaining_heights
                else 0.0
            ),
        )