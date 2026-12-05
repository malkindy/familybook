"""
Publisher Theme definitions.

Defines the resolved Theme areas consumed by the
Publisher subsystem.

Theme loading and property resolution remain the
responsibility of the Theme subsystem.
"""

from familybook.theme.property_mapping import (
    THEME_PROPERTY_CATALOG,
)


PUBLISHER_THEME_AREAS = (
    "PAGE",
    "PUBLICATION_ELEMENTS.COVER",
    "PUBLICATION_ELEMENTS.TEXT_SECTIONS",
    "PUBLICATION_ELEMENTS.REFERENCES",
    "PUBLICATION_ELEMENTS.FOOTER",
    "PUBLICATION_ELEMENTS.PAGE_NUMBERS",
    "PUBLICATION_ELEMENTS.INDEX",
)


def _extract_persistent_value(
    property_value,
):
    """
    Extract the effective value from one persistent
    Theme property.
    """

    if property_value.active == 0:
        return None

    if property_value.data_type == "BOOLEAN":
        return bool(
            property_value.value_boolean
        )

    if property_value.data_type == "INTEGER":
        return property_value.value_integer

    if property_value.data_type == "DECIMAL":

        value = property_value.value_decimal

        if value is None:
            return None

        if value.is_integer():
            return int(value)

        return value

    if property_value.data_type in (
        "TEXT",
        "ENUM",
        "COLOR",
        "FONT",
    ):
        return property_value.value_text

    raise ValueError(
        "Unsupported Theme data type: "
        f"{property_value.data_type}"
    )


def select_publisher_theme_properties(
    properties,
):
    """
    Select Theme properties owned by the Publisher
    subsystem and expose them as resolved Theme
    properties.
    """

    selected = []

    for property_value in properties:

        if not any(
            property_value.code.startswith(
                f"{area}."
            )
            for area in PUBLISHER_THEME_AREAS
        ):
            continue

        mapping = (
            THEME_PROPERTY_CATALOG
            .require_by_code(
                property_value.code
            )
        )

        selected.append(
            THEME_PROPERTY_CATALOG.resolve(
                mapping.path,
                _extract_persistent_value(
                    property_value
                ),
            )
        )

    return tuple(selected)