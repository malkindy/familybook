from dataclasses import dataclass


@dataclass(frozen=True)
class ProductionPropertyDefinition:
    """
    Controlled definition of one Production Profile property.
    """

    code: str
    property_group: str
    data_type: str
    unit: str | None


PRODUCTION_PROPERTY_CATALOG = {

    # PDF
    "PDF_STANDARD": ProductionPropertyDefinition(
        code="PDF_STANDARD",
        property_group="PDF",
        data_type="ENUM",
        unit=None,
    ),

    # Page
    "FINISHED_WIDTH": ProductionPropertyDefinition(
        code="FINISHED_WIDTH",
        property_group="PAGE",
        data_type="DECIMAL",
        unit="mm",
    ),

    "FINISHED_HEIGHT": ProductionPropertyDefinition(
        code="FINISHED_HEIGHT",
        property_group="PAGE",
        data_type="DECIMAL",
        unit="mm",
    ),

    "MIXED_ORIENTATION_ALLOWED": ProductionPropertyDefinition(
        code="MIXED_ORIENTATION_ALLOWED",
        property_group="PAGE",
        data_type="BOOLEAN",
        unit=None,
    ),

    # Bleed
    "BLEED_TOP": ProductionPropertyDefinition(
        code="BLEED_TOP",
        property_group="BLEED",
        data_type="DECIMAL",
        unit="mm",
    ),

    "BLEED_RIGHT": ProductionPropertyDefinition(
        code="BLEED_RIGHT",
        property_group="BLEED",
        data_type="DECIMAL",
        unit="mm",
    ),

    "BLEED_BOTTOM": ProductionPropertyDefinition(
        code="BLEED_BOTTOM",
        property_group="BLEED",
        data_type="DECIMAL",
        unit="mm",
    ),

    "BLEED_LEFT": ProductionPropertyDefinition(
        code="BLEED_LEFT",
        property_group="BLEED",
        data_type="DECIMAL",
        unit="mm",
    ),

    # Marks
    "PRINTER_MARKS": ProductionPropertyDefinition(
        code="PRINTER_MARKS",
        property_group="MARKS",
        data_type="ENUM",
        unit=None,
    ),

    # Color
    "ICC_PROFILE_REFERENCE": ProductionPropertyDefinition(
        code="ICC_PROFILE_REFERENCE",
        property_group="COLOR",
        data_type="TEXT",
        unit=None,
    ),

    "ICC_PROFILE_CHECKSUM": ProductionPropertyDefinition(
        code="ICC_PROFILE_CHECKSUM",
        property_group="COLOR",
        data_type="TEXT",
        unit=None,
    ),

    "MAXIMUM_TOTAL_INK_COVERAGE": ProductionPropertyDefinition(
        code="MAXIMUM_TOTAL_INK_COVERAGE",
        property_group="COLOR",
        data_type="DECIMAL",
        unit="percent",
    ),

    # Image
    "MINIMUM_IMAGE_DPI": ProductionPropertyDefinition(
        code="MINIMUM_IMAGE_DPI",
        property_group="IMAGE",
        data_type="INTEGER",
        unit="dpi",
    ),

    # Line
    "MINIMUM_LINE_WIDTH": ProductionPropertyDefinition(
        code="MINIMUM_LINE_WIDTH",
        property_group="LINE",
        data_type="DECIMAL",
        unit="pt",
    ),

    # Transparency
    "TRANSPARENCY_POLICY": ProductionPropertyDefinition(
        code="TRANSPARENCY_POLICY",
        property_group="TRANSPARENCY",
        data_type="ENUM",
        unit=None,
    ),

    # Overprint
    "OVERPRINT_POLICY": ProductionPropertyDefinition(
        code="OVERPRINT_POLICY",
        property_group="OVERPRINT",
        data_type="ENUM",
        unit=None,
    ),

    # Font
    "FONT_EMBEDDING_POLICY": ProductionPropertyDefinition(
        code="FONT_EMBEDDING_POLICY",
        property_group="FONT",
        data_type="ENUM",
        unit=None,
    ),

    # Preflight
    "PREFLIGHT_PROFILE_REFERENCE": ProductionPropertyDefinition(
        code="PREFLIGHT_PROFILE_REFERENCE",
        property_group="PREFLIGHT",
        data_type="TEXT",
        unit=None,
    ),

    # Approval
    "HUMAN_APPROVAL_REQUIRED": ProductionPropertyDefinition(
        code="HUMAN_APPROVAL_REQUIRED",
        property_group="APPROVAL",
        data_type="BOOLEAN",
        unit=None,
    ),
}


def resolve_production_property(
    code: str,
) -> ProductionPropertyDefinition:
    """
    Resolve a controlled Production property by code.

    Raises KeyError when the code is not part of the
    approved Production Property Catalog.
    """

    return PRODUCTION_PROPERTY_CATALOG[code]