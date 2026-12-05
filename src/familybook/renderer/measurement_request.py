from dataclasses import dataclass


@dataclass(frozen=True)
class MeasurementRequest:
    """
    Renderer-neutral request to measure publication elements.

    The supplied HTML represents the publication to be laid out.
    element_ids identify the elements whose rendered boxes are required.
    """

    html: str
    element_ids: tuple[str, ...]
    base_url: str | None = None