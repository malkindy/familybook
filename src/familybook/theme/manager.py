"""
Family Book Theme Subsystem

Theme Manager

Implements the Theme Manager defined by FB-8400.
"""

from familybook.db.operations import Operations
from familybook.db.contracts import (
    ThemePropertyValue,
    ReplaceCurrentThemeRequest,
    GetCurrentThemeRequest,
    CurrentThemeResult,
)

from familybook.theme.property_mapping import (
    ThemePropertyRecord,
    THEME_PROPERTY_CATALOG,
)

from familybook.theme.asset_resolver import (
    ThemeAssetResolver,
)

class ThemeManager:
    """
    Theme Manager.

    Provides the controlled boundary between
    the Theme subsystem and persistent Theme
    storage.
    """

    IMAGE_ASSET_PATHS = {
        "background": "assets.images.background",
        "back_background": "assets.images.back_background",
        "watermark": "assets.images.watermark",
        "publisher_logo": "assets.images.publisher_logo",
        "family_crest": "assets.images.family_crest",
    }
    
    def _image_asset_property_code(
        self,
        logical_asset: str,
    ) -> str:

        try:
            property_path = self.IMAGE_ASSET_PATHS[
                logical_asset
            ]
        except KeyError as exc:
            raise ValueError(
                f"Unknown Theme image asset: {logical_asset}"
            ) from exc

        try:
            property_record = (
                THEME_PROPERTY_CATALOG.require(
                    property_path
                )
            )
        except KeyError as exc:
            raise RuntimeError(
                "Theme image asset is not defined "
                f"in the Theme Property Catalog: {logical_asset}"
            ) from exc

        return property_record.code

    def _image_asset_resource(
        self,
        logical_asset: str,
    ) -> str | None:

        property_code = (
            self._image_asset_property_code(
                logical_asset
            )
        )

        properties = (
            self.load_current_theme_properties()
        )

        for property_value in properties:

            if property_value.code == property_code:
                return property_value.value_text

        raise RuntimeError(
            "Theme image asset property is missing "
            f"from the current Theme: {property_code}"
        )
        
    def resolve_theme_image_asset(
        self,
        logical_asset: str,
    ):
        """
        Resolve a logical Theme image asset.
        """

        resource = self._image_asset_resource(
            logical_asset
        )

        if resource is None:
            raise RuntimeError(
                "Theme image asset is not assigned: "
                f"{logical_asset}"
            )

        return self.resolve_image_asset(
            resource
        )

    def __init__(
        self,
        operations: Operations,
        asset_resolver: ThemeAssetResolver | None = None,
    ) -> None:
        """
        Initialize the Theme Manager.

        The Operations instance represents the
        currently established Family Book project
        context.
        """

        self._operations = operations
        self._asset_resolver = asset_resolver
        
    def resolve_image_asset(
        self,
        resource: str,
    ):
        """
        Resolve a configured Theme image resource.
        """

        if self._asset_resolver is None:
            raise RuntimeError(
                "Theme image asset resolver is not configured."
            )

        return self._asset_resolver.resolve_image(
            resource
        )
        
    def replace_current_theme(
        self,
        records: list[ThemePropertyRecord],
    ) -> None:
        """
        Replace the current persistent Theme.
        """

        properties = []

        for record in records:

            if record.updated_at is None:
                raise ValueError(
                    f"Theme property has no updated_at: {record.code}"
                )

            properties.append(
                ThemePropertyValue(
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
                    updated_at=record.updated_at,
                )
            )

        request = ReplaceCurrentThemeRequest(
            properties=tuple(properties)
        )

        self._operations.execute(
            request
        )

    def load_current_theme_properties(
        self,
    ) -> tuple[ThemePropertyValue, ...]:
        """
        Load the complete current persistent
        Theme configuration.
        """

        result = self._operations.execute(
            GetCurrentThemeRequest()
        )

        if not isinstance(
            result,
            CurrentThemeResult,
        ):
            raise TypeError(
                "Unexpected result for GetCurrentThemeRequest"
            )

        return result.properties
