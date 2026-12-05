"""
Family Book Layout Subsystem

Geometry Scenario Result.

Defines the measured outcome of running one
GeometryScenario against a complete Publication
FamilyStream.

This model contains comparative analysis results only.
It performs no geometry calculation, packing, placement,
routing, or rendering.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class GeometryScenarioResult:
    """
    Measured outcome for one GeometryScenario.
    """

    scenario_name: str

    total_families: int

    oversized_families: int

    total_chart_chunks: int

    single_family_chunks: int
    multi_family_chunks: int

    mean_families_per_chunk: float
    median_families_per_chunk: float
    maximum_families_per_chunk: int

    total_rows: int

    mean_rows_per_chunk: float
    median_rows_per_chunk: float
    maximum_rows_per_chunk: int

    mean_used_width: float
    median_used_width: float
    mean_remaining_width: float
    median_remaining_width: float

    mean_used_height: float
    median_used_height: float
    mean_remaining_height: float
    median_remaining_height: float