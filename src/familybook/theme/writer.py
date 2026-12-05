"""
Family Book Theme Subsystem

Theme Definition Writer

Reconstructs Theme Definition structures from
persistent Theme properties.
"""

from pathlib import Path

import yaml

from familybook.db.contracts import (
    ThemePropertyValue,
)

from familybook.theme.property_mapping import (
    THEME_PROPERTY_CATALOG,
)

class ThemeDefinitionWriter:
    """
    Theme Definition Writer.

    Reconstructs Theme Definition structures
    from persistent Theme properties and writes
    complete Theme Definition Files.
    """

    def build_presentation(
        self,
        properties: tuple[ThemePropertyValue, ...],
    ) -> dict:

        presentation = {}

        for property_value in properties:

            mapping = THEME_PROPERTY_CATALOG.require_by_code(
                property_value.code
            )

            if mapping.path.startswith(
                "assets."
            ):
                continue

            path_parts = mapping.path.split(".")

            value = self._extract_value(
                property_value
            )

            current = presentation

            for part in path_parts[:-1]:

                current = current.setdefault(
                    part,
                    {}
                )

            current[path_parts[-1]] = value

        relationship_lines = presentation.setdefault(
            "relationship_lines",
            {}
        )

        relationship_lines.setdefault(
            "relationship_types",
            {
                "parent_child": {},
                "spouse": {},
            }
        )

        return presentation

    def build_assets(
        self,
        properties: tuple[ThemePropertyValue, ...],
    ) -> dict:

        assets = {}

        for property_value in properties:

            mapping = THEME_PROPERTY_CATALOG.require_by_code(
                property_value.code
            )

            if not mapping.path.startswith(
                "assets."
            ):
                continue

            path_parts = mapping.path.split(".")[1:]

            value = self._extract_value(
                property_value
            )

            current = assets

            for part in path_parts[:-1]:

                current = current.setdefault(
                    part,
                    {}
                )

            current[path_parts[-1]] = value

        return assets

    def _extract_value(
        self,
        property_value: ThemePropertyValue,
    ) -> object:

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
            f"Unsupported Theme data type: {property_value.data_type}"
        )

    def write_definition(
        self,
        output_file: Path,
        metadata: dict,
        assets: dict,
        presentation: dict,
    ) -> None:
        """
        Write a complete Theme Definition File.
        """

        definition = {
            "metadata": metadata,
            "assets": assets,
            **presentation,
        }

        with output_file.open(
            "w",
            encoding="utf-8",
        ) as theme_file:

            yaml.safe_dump(
                definition,
                theme_file,
                sort_keys=False,
                allow_unicode=True,
                default_flow_style=False,
            )