from dataclasses import dataclass


@dataclass(frozen=True)
class ProductionPropertyRecord:
    """
    One configured Production Profile property.

    Represents a resolved Production requirement after
    the property code has been validated against the
    Production Property Catalog.
    """

    code: str
    property_group: str
    data_type: str
    unit: str | None
    value: bool | int | float | str


@dataclass(frozen=True)
class ProductionProfileDefinition:
    """
    Complete validated Production Profile Definition.

    Represents one reusable Production Profile ready for
    controlled installation into a Family Book project.
    """

    name: str
    description: str | None
    printer_name: str | None

    properties: tuple[
        ProductionPropertyRecord,
        ...,
    ]