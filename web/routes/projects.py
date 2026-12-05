"""
Project Workspace routes.

This module provides the web interface for project management.
"""
from familybook.db.exceptions import (
    InvalidProjectError,
    InvalidProjectNameError,
    NoProjectOpenError,
    ProjectAlreadyExistsError,
    ProjectAlreadyOpenError,
    ProjectNotFoundError,
)
from flask import flash
from familybook.db.exceptions import ProjectNotFoundError
from flask import (
    Blueprint,
    redirect,
    render_template,
    request,
    url_for,
    session,
)

from familybook.application.project.project_service import ProjectService

projects = Blueprint(
    "projects",
    __name__,
    url_prefix="/projects",
)


@projects.get("/")
def index():
    """
    Display the Project Workspace.
    """
    return render_template(
        "projects/index.html"
    )


@projects.post("/create")
def create():

    project_name = request.form["project_name"]

    service = ProjectService()

    try:

        service.create_project(project_name)

        flash(
            f'Project "{project_name}" created successfully.',
            "success",
        )

    except ProjectAlreadyExistsError:

        flash(
            f'Project "{project_name}" already exists.',
            "error",
        )

    except InvalidProjectNameError:

        flash(
            f'"{project_name}" is not a valid project name.',
            "error",
        )

    except ProjectAlreadyOpenError:

        flash(
            "Another project is already open.",
            "error",
        )

    return redirect("/projects")

@projects.post("/open")
def open():

    project_name = request.form["project_name"]

    service = ProjectService()

    try:

        service.open_project(project_name)

        flash(
            f'Project "{project_name}" opened successfully.',
            "success",
        )
        session["current_project"] = project_name
        
    except InvalidProjectNameError:

        flash(
            f'"{project_name}" is not a valid project name.',
            "error",
        )

    except ProjectNotFoundError:

        flash(
            f'Project "{project_name}" was not found.',
            "error",
        )

    except InvalidProjectError:

        flash(
            f'"{project_name}" is not a valid Family Book project.',
            "error",
        )

    except ProjectAlreadyOpenError:

        flash(
            "Another project is already open.",
            "error",
        )

    return redirect("/projects")

@projects.post("/close")
def close():

    service = ProjectService()

    try:

        service.close_project()

        flash(
            "Project closed successfully.",
            "success",
        )
        session.pop("current_project", None)

    except NoProjectOpenError:

        flash(
            "No project is currently open.",
            "error",
        )

    return redirect("/projects")