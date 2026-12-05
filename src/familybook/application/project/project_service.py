"""
Project Application Services.

This module provides the application-level services for the
Family Book Project subsystem.

Application services expose user capabilities to external clients,
such as the web application, while delegating project lifecycle
management to the Family Book engine.
"""

from pathlib import Path

from familybook.db.project import Project


class ProjectService:
    """
    Application services for Project Management.

    This service exposes project-related capabilities to the
    presentation layer while preserving the responsibilities of the
    underlying Project component.
    """

    def __init__(
        self,
        project: Project | None = None,
    ) -> None:
        """
        Initialize the project service.

        Parameters
        ----------
        project:
            Optional Project instance. If omitted, a default
            Project component is created.
        """
        self._project = project or Project()

    def create_project(
        self,
        project_name: str,
    ) -> None:
        """
        Create and open a new Family Book project.

        Parameters
        ----------
        project_name:
            Name of the project to create.
        """
        self._project.create_project(project_name)
        
    def open_project(
        self,
        project_name: str,
    ) -> None:

        self._project.open_project(project_name)
        
    def close_project(
        self,
    ) -> None:
        """
        Close the current project.
        """

        self._project.close_project()
        
    def delete_project(
        self,
        project_name: str,
    ) -> None:
        """
        Delete an existing Family Book project.
        """
        self._project.delete_project(
            project_name,
        )
   
    def import_gedcom(
        self,
        project_name: str,
        genealogy_file,
        progress_callback=None,
    ) -> None:
        """
        Import a genealogy into the specified project.

        Parameters
        ----------
        project_name:
        Name of the project into which the
        genealogy will be imported.

        genealogy_file:
        Path to the GEDCOM genealogy file.
        """

        self._project.open_project(
            project_name,
        )

        try:

            self._project.import_gedcom(
                genealogy_file,
                progress_callback,
            )

        finally:

            self._project.close_project()
    
    def load_theme(
        self,
        project_name: str,
        theme_file,
    ) -> None:
        """
        Load a Theme Definition File into the
        specified Family Book project.
        """

        self._project.open_project(
            project_name,
        )

        try:

            self._project.load_theme(
                theme_file,
            )

        finally:

            self._project.close_project()

    def load_production_profile(
        self,
        project_name: str,
        profile_file: Path,
    ) -> None:
        """
        Load and install a Production Profile
        into the specified project.
        """

        self._project.open_project(
            project_name
        )

        try:
            self._project.load_production_profile(
                profile_file
            )
        finally:
            self._project.close_project()
            
    def get_production_profile(
    self,
    project_name: str,
    name: str,
    ):
        """
        Retrieve one installed Production Profile
        from the specified project.
        """

        self._project.open_project(
        project_name
        )

        try:
            return self._project.get_production_profile(
                name
            )
        finally:
            self._project.close_project()

    def load_current_theme_properties(
        self,
        project_name: str,
    ):
        """
        Load the current Theme properties from
        the specified Family Book project.
        """

        self._project.open_project(
            project_name,
        )

        try:

            return self._project.load_current_theme_properties()

        finally:

            self._project.close_project()

    def save_theme_as(
        self,
        project_name: str,
        output_file,
        metadata: dict,
    ) -> None:
        """
        Save the current Theme of the specified
        Family Book project as a Theme Definition File.
        """

        self._project.open_project(
            project_name,
        )

        try:

            self._project.save_theme_as(
                output_file,
                metadata,
            )

        finally:

            self._project.close_project()
