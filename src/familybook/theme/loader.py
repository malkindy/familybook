from pathlib import Path
from familybook.theme.property_mapping import (
    THEME_PROPERTY_CATALOG,
    ResolvedThemeProperty,
)
from familybook.theme.property_mapping import (
    THEME_PROPERTY_CATALOG,
    ResolvedThemeProperty,
    ThemePropertyRecord,
)
import yaml
from datetime import datetime, timezone

class ThemeLoader:
    """
    Load Family Book Theme Definition Files.
    """

    def load_definition(
        self,
        path: Path,
    ) -> dict:

        with path.open(
            "r",
            encoding="utf-8",
        ) as theme_file:

            definition = yaml.safe_load(
                theme_file
            )

        return definition

    def separate_definition(
        self,
        definition: dict,
    ) -> tuple[dict, dict, dict]:

        metadata = definition.get(
            "metadata",
            {},
        )

        assets = definition.get(
            "assets",
            {},
        )

        presentation = {
            key: value
            for key, value in definition.items()
            if key not in (
                "metadata",
                "assets",
            )
        }

        return (
            metadata,
            assets,
            presentation,
        )

    def flatten_presentation(
        self,
        presentation: dict,
    ) -> dict:

        flattened = {}

        def walk(
            value,
            path="",
        ):

            if isinstance(
                value,
                dict,
            ):

                for key, child in value.items():

                    child_path = (
                        f"{path}.{key}"
                        if path
                        else key
                    )

                    walk(
                        child,
                        child_path,
                    )

                return

            flattened[path] = value

        walk(
            presentation
        )

        return flattened

    def resolve_presentation(
        self,
        presentation: dict,
    ) -> list[ResolvedThemeProperty]:

        flattened = self.flatten_presentation(
            presentation
        )

        return [
            THEME_PROPERTY_CATALOG.resolve(
                path,
                value,
            )
            for path, value in flattened.items()
        ]

    def build_property_records(
        self,
        presentation: dict,
    ) -> list[ThemePropertyRecord]:

        resolved = self.resolve_presentation(
            presentation
        )

        updated_at = datetime.now(
            timezone.utc
        ).isoformat()

        records = []

        for item in resolved:
            record = THEME_PROPERTY_CATALOG.to_record(
                item
            )

            records.append(
                ThemePropertyRecord(
                    code=record.code,
                    property_group=record.property_group,
                    data_type=record.data_type,
                    unit=record.unit,
                    classification=record.classification,
                    value_boolean=record.value_boolean,
                    value_integer=record.value_integer,
                    value_decimal=record.value_decimal,
                    value_text=record.value_text,
                    display_order=record.display_order,
                    active=record.active,
                    updated_at=updated_at,
                )
            )

        return records

    def build_theme_records(
        self,
        assets: dict,
        presentation: dict,
    ) -> list[ThemePropertyRecord]:
        """
        Build the complete persistent Theme
        property set.
        """

        combined = {
            "assets": assets,
            **presentation,
        }

        resolved = self.resolve_presentation(
            combined
        )

        updated_at = datetime.now(
            timezone.utc
        ).isoformat()

        records = []

        for item in resolved:

            record = THEME_PROPERTY_CATALOG.to_record(
                item
            )

            records.append(
                ThemePropertyRecord(
                    code=record.code,
                    property_group=record.property_group,
                    data_type=record.data_type,
                    unit=record.unit,
                    classification=record.classification,
                    value_boolean=record.value_boolean,
                    value_integer=record.value_integer,
                    value_decimal=record.value_decimal,
                    value_text=record.value_text,
                    display_order=record.display_order,
                    active=record.active,
                    updated_at=updated_at,
                )
            )

        return records
