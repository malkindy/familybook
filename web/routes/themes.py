"""
Theme Workspace routes.

This module provides the web interface for
Theme management.
"""

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    session,
)

from datetime import date
from pathlib import Path
from config import THEMES_DIRECTORY
from familybook.application.project.project_service import (
    ProjectService,
)


themes = Blueprint(
    "themes",
    __name__,
    url_prefix="/themes",
)


@themes.get("/")
def index():
    """
    Display the Theme Workspace.
    """

    current_project = session.get(
        "current_project"
    )

    THEMES_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True,
    )

    theme_files = sorted(
        path.name
        for path in THEMES_DIRECTORY.glob("*.yaml")
        if path.is_file()
    )

    current_theme_properties = ()

    if current_project:

        service = ProjectService()

        current_theme_properties = (
            service.load_current_theme_properties(
                current_project
            )
        )

    return render_template(
        "themes/index.html",
        current_project=current_project,
        theme_files=theme_files,
        current_theme_properties=current_theme_properties,
    )

@themes.post("/load")
def load():
    """
    Load the selected Theme Definition File
    into the current Family Book project.
    """

    current_project = session.get(
        "current_project"
    )

    if not current_project:
        flash(
            "Open a project before loading a Theme.",
            "error",
        )
        return redirect("/themes")

    theme_file_name = request.form[
        "theme_file"
    ]

    theme_file = (
        THEMES_DIRECTORY
        / theme_file_name
    )

    service = ProjectService()

    try:

        service.load_theme(
            current_project,
            theme_file,
        )

        flash(
            f'Theme "{theme_file_name}" loaded successfully.',
            "success",
        )

    except Exception as exc:

        flash(
            f"Theme loading failed: {exc}",
            "error",
        )

    return redirect("/themes")

@themes.post("/save-as")
def save_as():
    """
    Save the current Theme as a reusable
    Theme Definition File.
    """

    current_project = session.get(
        "current_project"
    )

    if not current_project:
        flash(
            "Open a project before saving a Theme.",
            "error",
        )
        return redirect("/themes")

    file_name = request.form[
        "file_name"
    ].strip()

    theme_name = request.form[
        "theme_name"
    ].strip()

    description = request.form.get(
        "description",
        "",
    ).strip()

    author = request.form[
        "author"
    ].strip()

    version = request.form[
        "version"
    ].strip()

    if not file_name.endswith(
        ".yaml"
    ):
        file_name = f"{file_name}.yaml"

    output_file = (
        THEMES_DIRECTORY
        / Path(file_name).name
    )

    metadata = {
        "name": theme_name,
        "description": description,
        "version": version,
        "author": author,
        "creation_date": date.today().isoformat(),
        "family_book_version": "1.0",
    }

    service = ProjectService()

    try:

        service.save_theme_as(
            current_project,
            output_file,
            metadata,
        )

        flash(
            f'Theme "{file_name}" saved successfully.',
            "success",
        )

    except Exception as exc:

        flash(
            f"Theme saving failed: {exc}",
            "error",
        )

    return redirect("/themes")