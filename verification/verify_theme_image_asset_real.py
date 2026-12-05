#!/usr/bin/env python3

from familybook.db.project import (
    Project,
)

from familybook.theme.manager import (
    ThemeManager,
)

from pathlib import Path

def main():

    print("=" * 70)
    print("FB-11000 — Real Theme Image Asset Verification")
    print("=" * 70)

    project = Project()

    project.open_project(
        "demo"
    )

    try:

        manager = ThemeManager(
            project._operations
        )

        resource = manager._image_asset_resource(
            "background"
        )

        assert resource == "cover-background.png"

        print(
            "[PASS] Real Theme background asset "
            "assignment persisted"
        )
        
        resolved = project.resolve_theme_image_asset(
            "background"
        )

        expected = (
            Path(__file__).resolve().parent.parent
            / "resources"
            / "themes"
            / "assets"
            / "images"
            / "cover-background.png"
        ).resolve()

        assert resolved == expected

        print(
            "[PASS] Real Theme background asset "
            "resolved to controlled physical resource"
        )

    finally:

        project.close_project()


if __name__ == "__main__":
    main()