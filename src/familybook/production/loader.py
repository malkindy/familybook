from pathlib import Path

import yaml

from familybook.production.model import (
    ProductionProfileDefinition,
    ProductionPropertyRecord,
)

from familybook.production.property_catalog import (
    resolve_production_property,
)


class ProductionProfileLoader:
    """
    Load and validate Production Profile Definition resources.
    """

    def load_definition(
        self,
        path: Path,
    ) -> ProductionProfileDefinition:
        """
        Load one Production Profile Definition from YAML.
        """

        with path.open(
            "r",
            encoding="utf-8",
        ) as definition_file:

            definition = yaml.safe_load(
                definition_file
            )

        if not isinstance(
            definition,
            dict,
        ):
            raise ValueError(
                "Production Profile Definition must be a mapping."
            )

        profile_data = definition.get(
            "profile"
        )

        properties_data = definition.get(
            "properties"
        )

        if not isinstance(
            profile_data,
            dict,
        ):
            raise ValueError(
                "Production Profile Definition requires a profile mapping."
            )

        if not isinstance(
            properties_data,
            dict,
        ):
            raise ValueError(
                "Production Profile Definition requires a properties mapping."
            )

        name = profile_data.get(
            "name"
        )

        description = profile_data.get(
            "description"
        )

        printer_name = profile_data.get(
            "printer_name"
        )

        if not isinstance(
            name,
            str,
        ) or not name.strip():

            raise ValueError(
                "Production Profile requires a non-empty name."
            )

        property_records = []

        for code, raw_value in properties_data.items():

            if not isinstance(
                code,
                str,
            ):
                raise ValueError(
                    "Production property code must be text."
                )

            definition_record = (
                resolve_production_property(
                    code
                )
            )

            value = self._convert_value(
                data_type=definition_record.data_type,
                raw_value=raw_value,
                code=code,
            )

            property_records.append(
                ProductionPropertyRecord(
                    code=definition_record.code,
                    property_group=(
                        definition_record.property_group
                    ),
                    data_type=(
                        definition_record.data_type
                    ),
                    unit=definition_record.unit,
                    value=value,
                )
            )

        return ProductionProfileDefinition(
            name=name.strip(),
            description=description,
            printer_name=printer_name,
            properties=tuple(
                property_records
            ),
        )

    def _convert_value(
        self,
        data_type: str,
        raw_value,
        code: str,
    ) -> bool | int | float | str:
        """
        Convert one YAML value according to the controlled
        Production property data type.
        """

        if data_type == "BOOLEAN":

            if isinstance(
                raw_value,
                bool,
            ):
                return raw_value

            raise ValueError(
                f"{code} requires a BOOLEAN value."
            )

        if data_type == "INTEGER":

            if isinstance(
                raw_value,
                bool,
            ):
                raise ValueError(
                    f"{code} requires an INTEGER value."
                )

            if isinstance(
                raw_value,
                int,
            ):
                return raw_value

            raise ValueError(
                f"{code} requires an INTEGER value."
            )

        if data_type == "DECIMAL":

            if isinstance(
                raw_value,
                bool,
            ):
                raise ValueError(
                    f"{code} requires a DECIMAL value."
                )

            if isinstance(
                raw_value,
                int | float,
            ):
                return float(
                    raw_value
                )

            raise ValueError(
                f"{code} requires a DECIMAL value."
            )

        if data_type in (
            "TEXT",
            "ENUM",
        ):

            if isinstance(
                raw_value,
                str,
            ):
                return raw_value

            raise ValueError(
                f"{code} requires a {data_type} value."
            )

        raise ValueError(
            f"Unsupported Production property data type: "
            f"{data_type}"
        )