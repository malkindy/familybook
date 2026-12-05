"""Immutable source-geometry evidence for Family Book-generated PDF strokes.

This is a transport/validation contract, not a PDF inspection or a compliance
finding. Generation must supply evidence for the exact retained PDF artifact.
"""

from dataclasses import dataclass
from math import isfinite
import re


STROKE_KINDS = frozenset({
    "PARENT_CHILD", "SPOUSE", "MALE_BOX_BORDER", "FEMALE_BOX_BORDER",
})


@dataclass(frozen=True)
class StrokeMeasurement:
    kind: str
    width_pt: float
    present: bool

    def __post_init__(self):
        if self.kind not in STROKE_KINDS:
            raise ValueError("Unrecognized stroke kind")
        if not isinstance(self.present, bool):
            raise ValueError("present must be boolean")
        if isinstance(self.width_pt, bool) or not isinstance(self.width_pt, (int, float)):
            raise ValueError("Stroke width must be numeric")
        if not isfinite(self.width_pt) or self.width_pt < 0:
            raise ValueError("Stroke width must be finite and nonnegative")
        if self.present and self.width_pt == 0:
            raise ValueError("A present stroke must have positive width")


@dataclass(frozen=True)
class StrokeGeometryEvidence:
    """Source evidence bound by SHA-256 to a particular retained PDF.

    Coverage is limited to the four Family Book-generated stroke categories;
    this model makes no claim about embedded or externally supplied vectors.
    """

    artifact_sha256: str
    source: str
    measurements: tuple[StrokeMeasurement, ...]

    def __post_init__(self):
        if not isinstance(self.artifact_sha256, str) or not re.fullmatch(
            r"[0-9a-f]{64}", self.artifact_sha256
        ):
            raise ValueError("artifact_sha256 must be lowercase SHA-256 hex")
        if self.source != "FAMILYBOOK_RENDER_GEOMETRY":
            raise ValueError("Unrecognized geometry evidence source")
        if not isinstance(self.measurements, tuple):
            raise ValueError("Measurements must be an immutable tuple")
        if not all(isinstance(m, StrokeMeasurement) for m in self.measurements):
            raise ValueError("Invalid stroke measurement")
        kinds = [m.kind for m in self.measurements]
        if len(kinds) != len(set(kinds)) or set(kinds) != STROKE_KINDS:
            raise ValueError("Exactly one measurement per stroke kind is required")
