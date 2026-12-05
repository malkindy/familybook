"""
Family Book Web Application Configuration.

Application-wide configuration constants.
"""

from pathlib import Path


# ------------------------------------------------------------------
# Application
# ------------------------------------------------------------------

APPLICATION_ROOT = Path(__file__).resolve().parent.parent


# ------------------------------------------------------------------
# Standard Directories
# ------------------------------------------------------------------

CONF_DIRECTORY = APPLICATION_ROOT / "conf"

PROJECTS_DIRECTORY = APPLICATION_ROOT / "projects"

GENEALOGY_DIRECTORY = APPLICATION_ROOT / "genealogy"

PUBLICATIONS_DIRECTORY = APPLICATION_ROOT / "publications"

RESOURCES_DIRECTORY = APPLICATION_ROOT / "resources"

THEMES_DIRECTORY = RESOURCES_DIRECTORY / "themes"
