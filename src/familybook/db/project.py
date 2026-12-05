"""
Family Book Database Subsystem

Project Component

Implements the Project Component defined by FB-1300.
"""

from pathlib import Path

from familybook.db.exceptions import (
    ProjectAlreadyExistsError,
    ProjectNotFoundError,
)

from familybook.db.project_name import (
    validate_project_name,
)

from familybook.db.persistence import (
    Persistence,
)

from familybook.db.operations import (
    Operations,
)

from familybook.importer.import_service import (
    ImportService,
)

from familybook.theme.loader import (
    ThemeLoader,
)

from familybook.theme.manager import (
    ThemeManager,
)

from familybook.theme.asset_resolver import (
    ThemeAssetResolver,
)

from familybook.theme.writer import (
    ThemeDefinitionWriter,
)

from familybook.production.loader import (
    ProductionProfileLoader,
)

from familybook.production.manager import (
    ProductionManager,
)
from familybook.production.artifact_registration_service import (
    ProductionArtifactRegistrationService,
)

from familybook.db.contracts import (
    GetPublicationGraphDataRequest,
    PublicationGraphDataResult,
    GetPublicationConfigurationRequest,
    GetPublicationContentRequest,
    ListPublicationsRequest,
    CreatePublicationRequest,
    SetPublicationContentRequest,
    SetPublicationContentsRequest,
)


#
# Application Architecture
#

APPLICATION_ROOT = Path(__file__).resolve().parents[3]

PROJECT_DIRECTORY = APPLICATION_ROOT / "projects"

THEME_IMAGE_ASSET_DIRECTORY = (
    APPLICATION_ROOT
    / "resources"
    / "themes"
    / "assets"
    / "images"
)

PROJECT_DATABASE_EXTENSION = ".fbk"


class Project:
    """
    Project Component.

    Responsible for the lifecycle of Family Book projects.
    """

    def __init__(
        self
    ) -> None:
        """
        Initialize the Project Component.
        """

        #
        # Current Project Session
        #
        #
        # Component Collaboration
        #

        persistence = Persistence()

        self._operations = Operations(
            persistence
        )

    #
    # Public Operations
    #

    def create_project(
        self,
        project_name: str
    ) -> None:
        """
        Create a new Family Book project.
        """

        validate_project_name(
            project_name
        )

        self._verify_project_not_exists(
            project_name
        )

        try:

            self._connect_project(
                project_name
            )

            self._operations.install_schema()

            self._operations.verify_schema()

        except Exception:

            self._operations.disconnect()

            self._current_project_path = None

            raise

    def open_project(
        self,
        project_name: str
    ) -> None:
        """
        Open an existing Family Book project.
        """

        validate_project_name(
            project_name
        )

        self._verify_project_exists(
            project_name
        )

        try:

            self._connect_project(
                project_name
            )

            self._operations.verify_schema()

        except Exception:

            self._operations.disconnect()

            self._current_project_path = None

            raise

    def close_project(
        self
    ) -> None:
        """
        Close the current Family Book project.
        """

        self._operations.disconnect()

    def clear_genealogy(
        self,
    ) -> None:
        """
        Remove all imported genealogy from the
        current project.
        """

        self._operations.clear_genealogy()

    def get_publication_graph_data(
        self,
    ) -> PublicationGraphDataResult:
        """
        Retrieve the normalized persistent data
        required to construct the Publication Graph.
        """

        return self._operations.execute(
            GetPublicationGraphDataRequest()
        )
    
    def delete_project(
        self,
        project_name: str
    ) -> None:
        """
        Delete an existing Family Book project.
        """

        validate_project_name(
            project_name
        )

        self._verify_project_exists(
            project_name
        )

        database_path = (
            self._get_project_database_path(
                project_name
            )
        )

        database_path.unlink()
        
    #
    # Private Support Methods
    #

    def _get_project_database_path(
        self,
        project_name: str
    ) -> Path:
        """
        Return the full database path of a project.
        """

        return (
            PROJECT_DIRECTORY
            / f"{project_name}{PROJECT_DATABASE_EXTENSION}"
        )

    def _verify_project_exists(
        self,
        project_name: str
    ) -> None:
        """
        Verify that a project exists.
        """

        database_path = (
            self._get_project_database_path(
                project_name
            )
        )

        if not database_path.exists():
            raise ProjectNotFoundError()

    def _verify_project_not_exists(
        self,
        project_name: str
    ) -> None:
        """
        Verify that a project does not exist.
        """

        database_path = (
            self._get_project_database_path(
                project_name
            )
        )

        if database_path.exists():
            raise ProjectAlreadyExistsError()

    def _connect_project(
        self,
        project_name: str
    ) -> None:
        """
        Connect the Operations Component
        to the project's database.
        """

        PROJECT_DIRECTORY.mkdir(
            parents=True,
            exist_ok=True
        )

        database_path = (
            self._get_project_database_path(
                project_name
            )
        )

        self._operations.connect(
            database_path
        )
    
    def import_gedcom(
        self,
        gedcom_file: Path,
        progress_callback=None,
    ) -> None:
        """
        Import a GEDCOM file into the currently
        open Family Book project.
        """

        self.clear_genealogy()

        service = ImportService(
            self._operations,
            progress_callback=progress_callback,
        )
        service.import_gedcom(
            gedcom_file
        )
        
    def load_theme(
        self,
        theme_file: Path,
    ) -> None:
        """
        Load a Theme Definition File into the
        currently open Family Book project.
        """

        loader = ThemeLoader()
        manager = ThemeManager(
            self._operations
        )

        definition = loader.load_definition(
            theme_file
        )

        _, assets, presentation = loader.separate_definition(
            definition
        )

        records = loader.build_theme_records(
            assets,
            presentation,
        )

        manager.replace_current_theme(
            records
        )

    def load_production_profile(
        self,
        profile_file: Path,
    ) -> None:
        """
        Load and install a Production Profile
        definition into the current project.
        """

        loader = ProductionProfileLoader()

        manager = ProductionManager(
            self._operations
        )

        profile = loader.load_definition(
            profile_file
        )

        manager.install_profile(
            profile
        )

    def get_production_profile(
        self,
        name: str,
    ):
        """
        Retrieve one installed Production Profile
        from the current project.
        """

        manager = ProductionManager(
            self._operations
        )

        return manager.get_profile(
            name
        )

    def list_production_profiles(
        self,
    ):
        """
        Retrieve the installed Production Profiles
        available in the current Project.
        """

        manager = ProductionManager(
            self._operations
        )

        return manager.list_profiles()

    def get_production_artifact(self, production_artifact_id: int):
        """Read one registered artifact through the existing Operations contract."""
        from familybook.db.contracts import GetProductionArtifactRequest

        return self._operations.execute(
            GetProductionArtifactRequest(production_artifact_id)
        )

    def list_production_artifacts(self, publication_id: int | None = None):
        """List retained Production Artifacts in the open project."""
        manager = ProductionManager(self._operations)
        return manager.list_artifacts(publication_id=publication_id)

    def register_production_pdf(
        self,
        *,
        project_name: str,
        publication_id: int,
        source_pdf: Path,
        artifact_purpose: str,
        renderer_name: str,
        renderer_version: str,
        generation_state_version: int,
        generation_state: str,
    ):
        """Retain and register a PDF using this project's Operations."""
        validate_project_name(project_name)
        project_directory = PROJECT_DIRECTORY / "output" / project_name
        return ProductionArtifactRegistrationService(
            operations=self._operations,
            project_directory=project_directory,
        ).register_pdf(
            publication_id=publication_id,
            source_pdf=source_pdf,
            artifact_purpose=artifact_purpose,
            renderer_name=renderer_name,
            renderer_version=renderer_version,
            generation_state_version=generation_state_version,
            generation_state=generation_state,
        )

    def get_publication_configuration(
        self,
        publication_id: int,
    ):
        """
        Retrieve the persistent configuration
        for one Publication.
        """

        return self._operations.execute(
            GetPublicationConfigurationRequest(
                publication_id=publication_id,
            )
        )

    def list_publications(
        self,
    ):
        """
        Retrieve the persistent Publications
        available in the current Project.
        """

        return self._operations.execute(
            ListPublicationsRequest()
        )

    def get_publication_content(
        self,
        publication_id: int,
    ):
        """
        Retrieve the persistent authored
        content for one Publication.
        """

        return self._operations.execute(
            GetPublicationContentRequest(
                publication_id=publication_id,
            )
        )

    def get_production_profile_by_id(
        self,
        production_profile_id: int,
    ):
        """
        Retrieve one installed Production Profile
        by persistent database ID.
        """

        manager = ProductionManager(
            self._operations
        )

        return manager.get_profile_by_id(
            production_profile_id
        )

    def get_production_profile_definition_by_id(
        self,
        production_profile_id: int,
    ):
        """
        Retrieve one installed Production Profile
        as its Production domain definition.
        """

        manager = ProductionManager(
            self._operations
        )

        profile = manager.get_profile_by_id(
            production_profile_id
        )

        return manager.to_definition(
            profile
        )

    def create_publication(
        self,
        production_profile_id: int,
    ):
        """
        Create one Publication using an installed
        Production Profile.
        """

        return self._operations.execute(
            CreatePublicationRequest(
                production_profile_id=production_profile_id,
            )
        )

    def set_publication_content(
        self,
        publication_id: int,
        content_type: str,
        content_text: str,
    ):
        """
        Create or replace one authored
        Publication content item.
        """

        return self._operations.execute(
            SetPublicationContentRequest(
                publication_id=publication_id,
                content_type=content_type,
                content_text=content_text,
            )
        )

    def set_publication_contents(self, publication_id: int, contents: dict[str, str]):
        return self._operations.execute(
            SetPublicationContentsRequest(publication_id, contents)
        )

    def save_theme_as(
        self,
        output_file: Path,
        metadata: dict,
    ) -> None:
        """
        Save the current Theme as a Theme
        Definition File.
        """

        manager = ThemeManager(
            self._operations
        )

        writer = ThemeDefinitionWriter()

        properties = manager.load_current_theme_properties()

        assets = writer.build_assets(
            properties
        )

        presentation = writer.build_presentation(
            properties
        )

        writer.write_definition(
            output_file,
            metadata,
            assets,
            presentation,
        )

    def load_current_theme_properties(
        self,
    ):
        """
        Load the current persistent Theme
        properties from the open project.
        """

        manager = ThemeManager(
            self._operations
        )

        return manager.load_current_theme_properties()
    
    def resolve_theme_image_asset(
    self,
    logical_asset: str,
    ):
        """
        Resolve a logical image asset from the
        current persistent Theme.
        """

        resolver = ThemeAssetResolver(
            THEME_IMAGE_ASSET_DIRECTORY
        )

        manager = ThemeManager(
            self._operations,
            asset_resolver=resolver,
        )

        return manager.resolve_theme_image_asset(
            logical_asset
        )