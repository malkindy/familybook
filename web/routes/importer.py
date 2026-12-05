"""
Import Workspace.
"""

from email import message

from flask import Blueprint, render_template
from flask import request, redirect, url_for, session
from flask import flash
from werkzeug.utils import secure_filename
from config import GENEALOGY_DIRECTORY
from familybook.application.project.project_service import ProjectService
from familybook.application.background_runner import (
    BackgroundRunner,
)

def _valid_genealogy_filename(filename):
    return (
        isinstance(filename, str)
        and bool(filename)
        and filename == secure_filename(filename)
        and filename.lower().endswith(".ged")
    )


_current_progress = "Idle"
_last_import_summary = None


def _update_progress(
    message: str,
) -> None:
    """
    Update the current import progress.
    """

    global _current_progress
    global _last_import_summary

    _current_progress = message

    if message.startswith("Import complete"):

        _last_import_summary = message
        
def _run_import(
    project_name,
    gedcom_file,
) -> None:
    """
    Execute a GEDCOM import.
    """

    service = ProjectService()

    service.import_gedcom(
        project_name,
        gedcom_file,
        progress_callback=_update_progress,
    )
 
    
importer = Blueprint(
    "importer",
    __name__,
    url_prefix="/import",
)

@importer.route("/")
def index():

    genealogy_files = sorted(
        GENEALOGY_DIRECTORY.glob("*.ged")
    )

    return render_template(
        "importer/index.html",
        genealogy_files=genealogy_files,
        last_import_summary=_last_import_summary,
    )

@importer.post("/upload")
def upload():

    file = request.files.get(
        "genealogy"
    )

    if file is None or file.filename == "":

        flash(
            "No genealogy file selected.",
            "error",
        )

        return redirect(
            url_for("importer.index")
        )

    filename = secure_filename(
        file.filename
    )

    if not filename.lower().endswith(
        ".ged"
    ):

        flash(
            "Only GEDCOM (.ged) files are allowed.",
            "error",
        )

        return redirect(
            url_for("importer.index")
        )

    destination = (
        GENEALOGY_DIRECTORY / filename
    )

    try:
        with destination.open("xb") as target:
            file.save(target)
    except FileExistsError:
        flash("A genealogy with this filename already exists.", "error")
        return redirect(url_for("importer.index"))

    flash(
        "Genealogy uploaded successfully.",
        "success",
    )

    return redirect(
        url_for("importer.index")
    )

@importer.post("/delete")
def delete():

    genealogy = request.form.get(
        "genealogy"
    )
    if not _valid_genealogy_filename(genealogy):
        return redirect(
            url_for("importer.index")
        )

    genealogy_file = (
        GENEALOGY_DIRECTORY / genealogy
    )

    if genealogy_file.is_file() and not genealogy_file.is_symlink():
        genealogy_file.unlink()

        flash(
            "Genealogy deleted successfully.",
            "success",
        )
    else:
        flash(
            "Genealogy file not found.",
            "error",
        )

    return redirect(
        url_for("importer.index")
    )

@importer.post("/start")
def start():
    current_project = session.get(
        "current_project"
    )
    genealogy = request.form.get(
        "genealogy"
    )
    service = ProjectService()
    service.open_project(
        current_project
    )
    service.close_project()
    return render_template(
        "importer/running.html",
        current_message="Importing persons...",
        action=url_for(
            "importer.import_persons",
        ),
        fields={
            "project": current_project,
            "genealogy": genealogy,
        },
    )

@importer.post("/persons")
def import_persons():
    """
    Start a GEDCOM import in the background.
    """

    current_project = session.get("current_project")

    genealogy = request.form.get(
        "genealogy"
    )

    if not _valid_genealogy_filename(genealogy):
        return {"status": "error", "message": "Invalid genealogy filename"}, 400

    gedcom_file = GENEALOGY_DIRECTORY / genealogy

    if (
        not current_project
        or not gedcom_file.is_file()
        or gedcom_file.is_symlink()
    ):
        return {"status": "error", "message": "Invalid project or genealogy"}, 400

    runner = BackgroundRunner()

    runner.run(
        target=_run_import,
        args=(
            current_project,
            gedcom_file,
        ),
    )

    return {
        "status": "started",
    }
    
@importer.get("/progress")
def progress():

    return {
        "message": _current_progress,
    }