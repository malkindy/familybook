#!/usr/bin/env python3

"""
FB-11000 — Theme Asset Resolver Verification

Verify controlled Theme image resource resolution independently
from ThemeManager, Publisher, and Production.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from familybook.theme.asset_resolver import (
    ThemeAssetResolutionError,
    ThemeAssetResolver,
)


def separator():
    print("=" * 70)


def pass_check(label):
    print(f"[PASS] {label}")


def main():

    separator()
    print("FB-11000 — Theme Asset Resolver Verification")
    separator()

    with TemporaryDirectory() as temporary_directory:

        image_directory = (
            Path(temporary_directory) /
            "images"
        )

        image_directory.mkdir()

        resolver = ThemeAssetResolver(
            image_directory=image_directory,
        )

        assert resolver.image_directory == image_directory.resolve()

        pass_check(
            "Resolver created with controlled image directory"
        )
        background_image = (
            image_directory /
            "cover-background.jpg"
        )

        background_image.write_bytes(
            b"test-image"
        )

        resolved = resolver.resolve_image(
            "cover-background.jpg"
        )

        assert resolved == background_image.resolve()

        pass_check(
            "JPEG image resource resolved"
        )
        
        logo_image = (
            image_directory /
            "publisher-logo.png"
        )

        logo_image.write_bytes(
            b"test-image"
        )

        resolved = resolver.resolve_image(
            "publisher-logo.png"
        )

        assert resolved == logo_image.resolve()

        pass_check(
            "PNG image resource resolved"
        )
        
        try:
            resolver.resolve_image(
                "missing-background.jpg"
            )
        except ThemeAssetResolutionError:
            pass_check(
                "Missing image resource rejected"
            )
        else:
            raise AssertionError(
                "Missing image resource was not rejected"
            )
        
        unsupported_image = (
            image_directory /
            "cover-background.svg"
        )

        unsupported_image.write_text(
            "<svg></svg>",
            encoding="utf-8",
        )

        try:
            resolver.resolve_image(
                "cover-background.svg"
            )
        except ThemeAssetResolutionError:
            pass_check(
                "Unsupported image resource type rejected"
            )
        else:
            raise AssertionError(
                "Unsupported image resource type was not rejected"
            )
        
        outside_image = (
            Path(temporary_directory) /
            "outside.jpg"
        )

        outside_image.write_bytes(
            b"test-image"
        )

        try:
            resolver.resolve_image(
                "../outside.jpg"
            )
        except ThemeAssetResolutionError:
            pass_check(
                "Image resource scope escape rejected"
            )
        else:
            raise AssertionError(
                "Image resource escaped controlled Theme asset scope"
            )
        
        try:
            resolver.resolve_image(
                str(outside_image.resolve())
            )
        except ThemeAssetResolutionError:
            pass_check(
                "Absolute image resource path rejected"
            )
        else:
            raise AssertionError(
                "Absolute image resource path was not rejected"
            )
            
        fake_image_directory = (
            image_directory /
            "not-an-image.jpg"
        )

        fake_image_directory.mkdir()

        try:
            resolver.resolve_image(
                "not-an-image.jpg"
            )
        except ThemeAssetResolutionError:
            pass_check(
                "Non-file image resource rejected"
            )
        else:
            raise AssertionError(
                "Non-file image resource was not rejected"
            )    
        try:
            resolver.resolve_image(
                ""
            )
        except ThemeAssetResolutionError:
            pass_check(
                "Empty image resource rejected"
            )
        else:
            raise AssertionError(
                "Empty image resource was not rejected"
            )


if __name__ == "__main__":
    main()