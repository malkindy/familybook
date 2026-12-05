"""FB-M04-06B1: printer-mark requirements and finished-PDF evidence.

Observations are not compliance decisions. Unknown is not absent.
"""
from dataclasses import dataclass
from typing import Literal

MarkKind = Literal["CROP", "REGISTRATION", "COLOR_BAR"]
MarkRequirement = Literal["REQUIRED", "PROHIBITED", "OPTIONAL"]


@dataclass(frozen=True)
class PrinterMarkRequirement:
    kind: MarkKind
    requirement: MarkRequirement


@dataclass(frozen=True)
class PrinterMarkObservation:
    page_number: int
    kind: MarkKind
    present: bool | None = None
    configuration_verified: bool | None = None
    inspection_complete: bool = False
    details: str | None = None


@dataclass(frozen=True)
class PrinterMarksEvidence:
    """PDF-bound observations with explicitly unproven coverage by default."""
    artifact_sha256: str
    observations: tuple[PrinterMarkObservation, ...] = ()
    inspected_pages: tuple[int, ...] = ()
    artifact_coverage_complete: bool = False
    inspection_supported: bool = False
    unsupported_configurations: tuple[str, ...] = ()
    inspector_name: str | None = None


@dataclass(frozen=True)
class PrinterMarksConfiguration:
    css_value: str
    requirements: tuple[PrinterMarkRequirement, ...]


def resolve_printer_marks(value: str | None) -> PrinterMarksConfiguration | None:
    """Map one profile value to renderer CSS and independent requirements.

    None means unconfigured; invalid explicit values must not be ignored.
    Color bars are outside the supported configuration vocabulary.
    """
    if value is None:
        return None
    modes = {
        "NONE": ("none", False, False),
        "CROP_MARKS": ("crop", True, False),
        "REGISTRATION_MARKS": ("cross", False, True),
        "CROP_AND_REGISTRATION_MARKS": ("crop cross", True, True),
    }
    if not isinstance(value, str) or value not in modes:
        raise ValueError(f"Unsupported PRINTER_MARKS value: {value!r}")
    css, crop, registration = modes[value]
    return PrinterMarksConfiguration(css, (
        PrinterMarkRequirement("CROP", "REQUIRED" if crop else "PROHIBITED"),
        PrinterMarkRequirement("REGISTRATION", "REQUIRED" if registration else "PROHIBITED"),
    ))
