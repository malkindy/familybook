"""
Family Book Production Subsystem

Production Manager.
"""

from datetime import datetime, timezone

from familybook.db.operations import (
    Operations,
)

from familybook.db.contracts import (
    ProductionProfileValue,
    ReplaceProductionProfileRequest,
    GetProductionProfileRequest,
    ProductionProfileResult,
    ListProductionArtifactsRequest,
)

from familybook.production.model import (
    ProductionProfileDefinition,
    ProductionPropertyRecord,
)


class ProductionManager:
    """
    Controlled boundary between the Production
    subsystem and persistent Production storage.
    """

    def __init__(
        self,
        operations: Operations,
    ) -> None:
        """
        Initialize the Production Manager.

        The Operations instance represents the
        currently established Family Book project
        context.
        """

        self._operations = operations

    def list_artifacts(
        self,
        publication_id: int | None = None,
    ):
        """List registered Production Artifacts without changing storage."""

        request = ListProductionArtifactsRequest(
            publication_id=publication_id,
        )
        return self._operations.execute(request)

    def install_profile(
        self,
        profile: ProductionProfileDefinition,
    ) -> None:
        """
        Install or replace one persistent
        Production Profile.
        """

        updated_at = datetime.now(
            timezone.utc
        )

        values = tuple(
            self._to_persistence_value(
                record=record,
                updated_at=updated_at,
            )
            for record in profile.properties
        )

        request = ReplaceProductionProfileRequest(
            name=profile.name,
            description=profile.description,
            printer_name=profile.printer_name,
            values=values,
            updated_at=updated_at,
        )

        self._operations.execute(
            request
        )

    def get_profile(
        self,
        name: str,
    ) -> ProductionProfileResult:
        """
        Retrieve one installed Production Profile.
        """

        request = GetProductionProfileRequest(
            name=name,
        )

        return self._operations.execute(
            request
        )

    def get_profile_by_id(
        self,
        production_profile_id: int,
    ):
        """
        Retrieve one installed Production Profile
        by persistent database ID.
        """

        from familybook.db.contracts import (
            GetProductionProfileByIdRequest,
        )

        return self._operations.execute(
            GetProductionProfileByIdRequest(
                production_profile_id=production_profile_id,
            )
        )

    def list_profiles(
        self,
    ):
        """
        Retrieve the installed Production Profiles
        available in the current Project.
        """

        from familybook.db.contracts import (
            ListProductionProfilesRequest,
        )

        return self._operations.execute(
            ListProductionProfilesRequest()
        )

    def to_definition(
        self,
        profile: ProductionProfileResult,
    ) -> ProductionProfileDefinition:
        """
        Convert one persistent Production Profile
        into its Production domain representation.
        """

        return ProductionProfileDefinition(
            name=profile.name,
            description=profile.description,
            printer_name=profile.printer_name,
            properties=tuple(
                self._from_persistence_value(
                    value
                )
                for value in profile.values
            ),
        )

    def _to_persistence_value(
        self,
        record: ProductionPropertyRecord,
        updated_at: datetime,
    ) -> ProductionProfileValue:
        """
        Convert one resolved Production property
        into its persistence contract representation.
        """

        value_boolean = None
        value_integer = None
        value_decimal = None
        value_text = None

        if record.data_type == "BOOLEAN":

            value_boolean = record.value

        elif record.data_type == "INTEGER":

            value_integer = record.value

        elif record.data_type == "DECIMAL":

            value_decimal = record.value

        elif record.data_type in (
            "TEXT",
            "ENUM",
        ):

            value_text = record.value

        else:

            raise ValueError(
                "Unsupported Production property "
                f"data type: {record.data_type}"
            )

        return ProductionProfileValue(
            code=record.code,
            property_group=record.property_group,
            data_type=record.data_type,
            unit=record.unit,
            value_boolean=value_boolean,
            value_integer=value_integer,
            value_decimal=value_decimal,
            value_text=value_text,
            updated_at=updated_at,
        )

    def _from_persistence_value(
        self,
        value: ProductionProfileValue,
    ) -> ProductionPropertyRecord:
        """
        Convert one persistent Production Profile value
        into its Production domain representation.
        """

        if value.data_type == "BOOLEAN":

            resolved_value = value.value_boolean

        elif value.data_type == "INTEGER":

            resolved_value = value.value_integer

        elif value.data_type == "DECIMAL":

            resolved_value = value.value_decimal

        elif value.data_type in (
            "TEXT",
            "ENUM",
        ):

            resolved_value = value.value_text

        else:

            raise ValueError(
                "Unsupported Production property "
                f"data type: {value.data_type}"
            )

        return ProductionPropertyRecord(
            code=value.code,
            property_group=value.property_group,
            data_type=value.data_type,
            unit=value.unit,
            value=resolved_value,
        )