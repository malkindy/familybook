from dataclasses import dataclass

@dataclass(frozen=True)
class FontInspection:
    """
    Observed evidence for a font used by the PDF artifact.
    """

    base_font: str | None
    subtype: str | None
    embedded: bool
    font_file_type: str | None

@dataclass(frozen=True)
class OverprintInspection:
    """
    Observed painting operation from a PDF artifact.

    The values represent the effective graphics state
    at the time the operation paints content, including
    inherited/default overprint state.

    This is artifact evidence only. It does not determine
    whether the observed behaviour is Production-compliant.
    """

    page_number: int
    operation: str
    stroking: bool
    overprint: bool
    overprint_mode: int
    color_space: str | None
    color_components: tuple[float, ...] | None

    # M04-04B: explicit evidence, not inferred from overprint flags.
    # None means the inspector has not established the fact.
    paints: bool | None = None
    white_ink: bool | None = None
    color_interpretation_supported: bool | None = None
    operation_coverage_complete: bool | None = None
    exception_verified: bool | None = None

@dataclass(frozen=True)
class WhiteOverprintEvidence:
    """PDF-bound observations; coverage is independent of identity."""

    artifact_sha256: str
    observations: tuple[OverprintInspection, ...]
    artifact_coverage_complete: bool = False
    unsupported_features: tuple[str, ...] = ()
    overprint_absence_outcome: str | None = None
    overprint_absence_issues: tuple[str, ...] = ()


@dataclass(frozen=True)
class TotalInkCoverageEvidence:
    """M04-05B1: normalized final-output TAC measurement evidence.

    This is an evidence container, not proof of authoritative measurement.
    The measurement method and its coverage must be validated separately.
    Percentages use 0..400 for four-process-ink coverage where applicable.
    None means the corresponding fact has not been established.
    """

    artifact_sha256: str
    source: str
    tool_version: str
    configuration: str
    output_condition: str
    created_at: str
    limit_percent: float
    observed_max_percent: float | None = None
    uncertainty_percent: float | None = None
    worst_page: int | None = None
    worst_location: tuple[float, float] | None = None
    measurement_precision_percent: float | None = None
    coverage_complete: bool = False
    authoritative: bool = False
    unsupported_features: tuple[str, ...] = ()
    evidence_integrity_reference: str | None = None


@dataclass(frozen=True)
class ImageInspection:
    """
    Observed evidence for a raster image used by the
    finished PDF artifact.

    Effective resolution is expressed in dots per inch
    at the size at which the image is painted on a page.
    """

    page_number: int
    pixel_width: int
    pixel_height: int
    effective_dpi_x: float
    effective_dpi_y: float
    resource_path: tuple[str, ...] = ()
    width_inches: float | None = None
    height_inches: float | None = None

@dataclass(frozen=True)
class ArtifactInspection:
    """
    Observed facts from a finished PDF artifact.

    This model records artifact evidence only.
    It does not determine Production compliance.
    """

    pdf_version: str
    page_count: int
    encrypted: bool
    pdfx_version: str | None
    trapped: str | None
    media_boxes: tuple[tuple[float, float, float, float] | None, ...]
    trim_boxes: tuple[tuple[float, float, float, float] | None, ...]
    bleed_boxes: tuple[tuple[float, float, float, float] | None, ...]
    output_intent_count: int
    output_condition_identifier: str | None
    output_intent_info: str | None
    embedded_icc: bool
    embedded_icc_size: int | None
    embedded_icc_sha256: str | None
    fonts: tuple[FontInspection, ...]
    has_embedded_files: bool
    has_acroform: bool
    has_javascript: bool
    has_open_action: bool
    has_additional_actions: bool
    has_collection: bool
    annotation_types: tuple[tuple[str, int], ...]
    transfer_function_count: int
    alternate_image_count: int
    three_d_annotation_count: int
    movie_annotation_count: int
    sound_annotation_count: int
    screen_annotation_count: int
    live_transparency_count: int
    images: tuple[
        ImageInspection,
        ...
    ]
    overprint_evidence: tuple[
        OverprintInspection,
        ...
    ]

    structural_inspection_issues: tuple[str, ...] | None = None
    multimedia_object_count: int | None = None
    transparency_inspection_issues: tuple[str, ...] = ()
    page_geometry_issues: tuple[str, ...] = ()
    font_inspection_issues: tuple[str, ...] = ()
    white_overprint_evidence: WhiteOverprintEvidence | None = None
    total_ink_coverage_evidence: TotalInkCoverageEvidence | None = None

    image_artifact_sha256: str | None = None
    image_coverage_complete: bool = False
    image_inspection_issues: tuple[str, ...] = ()

    pdfx_output_intent_count: int | None = None
    output_intent_inspection_issues: tuple[str, ...] | None = None
    icc_validation_issues: tuple[str, ...] | None = None
