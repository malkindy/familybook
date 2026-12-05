#!/usr/bin/env python3

from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.theme.asset_resolver import (
    ThemeAssetResolver,
)
from familybook.theme.manager import (
    ThemeManager,
)


class DummyOperations:
    """
    Minimal Operations substitute.

    Persistence is not exercised by this verification.
    """


def separator():
    print("=" * 70)


def pass_check(label):
    print(f"[PASS] {label}")


def main():

    separator()
    print("FB-11000 — Theme Manager Asset Resolution Verification")
    separator()

    with TemporaryDirectory() as temporary_directory:

        image_directory = (
            Path(temporary_directory) /
            "images"
        )

        image_directory.mkdir()

        image_path = (
            image_directory /
            "cover-background.jpg"
        )

        image_path.write_bytes(
            b"test-image"
        )

        resolver = ThemeAssetResolver(
            image_directory
        )

        manager = ThemeManager(
            operations=DummyOperations(),
            asset_resolver=resolver,
        )

        expected_codes = {
            "background": "ASSETS.IMAGE_BACKGROUND",
            "back_background": "ASSETS.IMAGE_BACK_BACKGROUND",
            "watermark": "ASSETS.IMAGE_WATERMARK",
            "publisher_logo": "ASSETS.IMAGE_PUBLISHER_LOGO",
            "family_crest": "ASSETS.IMAGE_FAMILY_CREST",
        }

        for logical_asset, expected_code in expected_codes.items():

            actual_code = manager._image_asset_property_code(
                logical_asset
            )

            assert actual_code == expected_code

        pass_check(
            "Logical image assets map to Theme property codes"
        )

        resolved = manager.resolve_image_asset(
            "cover-background.jpg"
        )

        assert resolved == image_path.resolve()

        pass_check(
            "Theme Manager resolved image through Theme Asset Resolver"
        )

        manager._image_asset_resource = (
            lambda logical_asset: (
                "cover-background.jpg"
                if logical_asset == "background"
                else None
            )
        )

        resolved = (
            manager.resolve_theme_image_asset(
                "background"
            )
        )

        assert resolved == image_path.resolve()

        pass_check(
            "Logical Theme image asset resolved to physical resource"
        )

if __name__ == "__main__":
    main()