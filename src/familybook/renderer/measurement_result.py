from dataclasses import dataclass


@dataclass(frozen=True)
class MeasurementBox:
    """
    Renderer-neutral physical measurement of one publication element.

    Coordinates and dimensions are expressed in points.
    """

    element_id: str
    page_number: int
    x: float
    y: float
    width: float
    height: float


@dataclass(frozen=True)
class MeasurementResult:
    """
    Result of measuring publication elements through a renderer.

    Measurements preserve the requested element order.
    """

    success: bool
    boxes: tuple[MeasurementBox, ...]
    exit_code: int
    stdout: str
    stderr: str