"""
Family Book Layout Subsystem

Layout Analysis Report.

Defines the consolidated immutable result produced by
Family Book Layout Analysis.

The report combines:

- the current geometry configuration;
- factual Publication and Family geometry statistics;
- current Chart Chunk packing results;
- exceptional oversized Families; and
- optional geometry scenario results.

The report performs no analysis, Theme modification,
placement, routing, or rendering.

It is intended to be suitable for verification,
application services, and future Web UI presentation.
"""

from dataclasses import dataclass

from familybook.layout.analysis.geometry_scenario import (
    GeometryScenario,
)

from familybook.layout.analysis.geometry_scenario_result import (
    GeometryScenarioResult,
)

from familybook.layout.analysis.layout_profile import (
    LayoutProfile,
)


@dataclass(frozen=True)
class OversizedFamily:
    """
    One Family Unit that cannot fit within a single
    Chart Chunk under the current geometry.

    The Family may later be handled through controlled
    Family continuation across Chart Chunks.
    """

    family_id: str

    spouse_1_name: str | None
    spouse_2_name: str | None

    child_count: int

    required_width: float
    required_height: float

    available_width: float
    available_height: float


@dataclass(frozen=True)
class LayoutAnalysisReport:
    """
    Consolidated Family Book Layout analysis result.

    current_geometry
        Geometry currently being evaluated.

    layout_profile
        Factual Publication statistics and aggregate
        Family Unit geometry statistics.

    current_packing
        Chart Chunk packing outcome under the current
        geometry.

    oversized_families
        Family Units requiring controlled continuation
        or another exceptional layout treatment.

    scenario_results
        Optional alternative geometry simulations.
        These results do not modify the current Theme.
    """

    current_geometry: GeometryScenario

    layout_profile: LayoutProfile

    current_packing: GeometryScenarioResult

    oversized_families: tuple[
        OversizedFamily,
        ...,
    ]

    scenario_results: tuple[
        GeometryScenarioResult,
        ...,
    ]