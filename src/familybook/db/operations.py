"""
Family Book Database Subsystem

Operations Component

Implements the Operations Component defined by FB-1600.
"""

from pathlib import Path

from familybook.db.contracts import (
    PersistenceRequest,
    OperationResult,
    ReplaceCurrentThemeRequest,
    PublicationGraphDataResult,
    ReplaceProductionProfileRequest,
    RegisterProductionArtifactRequest,
    CreatePreflightRunRequest,
    TransitionPreflightRunRequest,
    ListArtifactPreflightRunsRequest,
    RecordPreflightFindingsRequest,
    ListPreflightFindingsRequest,
    RecordEvaluationWithFindingsRequest,
    SetPublicationContentsRequest,
)

from familybook.db.exceptions import (
    InvalidPersistenceRequestError,
)

from familybook.db.persistence import (
    Persistence,
)


class Operations:
    """
    Operations Component.

    Responsible for coordinating persistence
    operations within a Family Book project.
    """

    def __init__(
        self,
        persistence: Persistence,
    ) -> None:
        """
        Initialize the Operations Component.
        """

        self._persistence = persistence

    #
    # Project Lifecycle Operations
    #

    def connect(
        self,
        database_path: Path,
    ) -> None:
        """
        Connect to a Family Book project.
        """

        self._persistence.connect(
            database_path
        )

    def disconnect(
        self,
    ) -> None:
        """
        Disconnect from the active project.
        """

        self._persistence.disconnect()

    def install_schema(
        self,
    ) -> None:
        """
        Install the project schema.
        """

        self._persistence.install_schema()

    def verify_schema(
        self,
    ) -> None:
        """
        Verify the project schema.
        """

        self._persistence.verify_schema()


    #
    # Lookup Operations
    #

    def person_id_for_gedcom(
        self,
        gedcom_id: str,
    ) -> int | None:
        """
        Resolve a GEDCOM person identifier
        to a database person identifier.
        """
        return self._persistence.person_id_for_gedcom(
            gedcom_id
        )

    def family_id_for_gedcom(
        self,
        gedcom_id: str,
    ) -> int | None:
        """
        Resolve a GEDCOM family identifier
        to a database family identifier.
        """

        return self._persistence.family_id_for_gedcom(
            gedcom_id
        )
    
    #
    # Persistence Operations
    #

    def begin_transaction(
        self,
    ) -> None:
        """
        Begin a coordinated persistence transaction.
        """

        self._persistence.begin_transaction()

    def commit_transaction(
        self,
    ) -> None:
        """
        Commit the coordinated persistence transaction.
        """

        self._persistence.commit_transaction()

    def rollback_transaction(
        self,
    ) -> None:
        """
        Roll back the coordinated persistence transaction.
        """

        self._persistence.rollback_transaction()

    def execute(
        self,
        request: PersistenceRequest,
    ) -> OperationResult | PublicationGraphDataResult:
        """
        Execute a persistence request.
        """

        if not isinstance(
            request,
            PersistenceRequest,
        ):
            raise InvalidPersistenceRequestError()

        if isinstance(
            request,
            ReplaceCurrentThemeRequest,
        ):
            self.begin_transaction()

            try:
                result = self._persistence.execute(
                    request
                )

                self.commit_transaction()

                return result

            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(
            request,
            ReplaceProductionProfileRequest,
        ):
            self.begin_transaction()

            try:
                result = self._persistence.execute(
                    request
                )

                self.commit_transaction()

                return result

            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(request, SetPublicationContentsRequest):
            self.begin_transaction()
            try:
                result = self._persistence.execute(request)
                if not result.success:
                    self.rollback_transaction()
                    return result
                self.commit_transaction()
                return result
            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(
            request,
            RegisterProductionArtifactRequest,
        ):
            self.begin_transaction()

            try:
                result = self._persistence.execute(
                    request
                )

                if not result.success:
                    self.rollback_transaction()
                    return result

                self.commit_transaction()
                return result

            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(request, CreatePreflightRunRequest):
            self.begin_transaction()
            try:
                result = self._persistence.execute(request)
                if not result.success:
                    self.rollback_transaction()
                    return result
                self.commit_transaction()
                return result
            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(request, TransitionPreflightRunRequest):
            self.begin_transaction()
            try:
                result = self._persistence.execute(request)
                if not result.success:
                    self.rollback_transaction()
                    return result
                self.commit_transaction()
                return result
            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(request, RecordPreflightFindingsRequest):
            self.begin_transaction()
            try:
                result = self._persistence.execute(request)
                if not result.success:
                    self.rollback_transaction()
                    return result
                self.commit_transaction()
                return result
            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(request, ListPreflightFindingsRequest):
            return self._persistence.execute(request)

        if isinstance(request, RecordEvaluationWithFindingsRequest):
            self.begin_transaction()
            try:
                result = self._persistence.execute(request)
                if not result.success:
                    self.rollback_transaction()
                    return result
                self.commit_transaction()
                return result
            except Exception:
                self.rollback_transaction()
                raise

        if isinstance(request, ListArtifactPreflightRunsRequest):
            # Read-only history retrieval; no write transaction.
            return self._persistence.execute(request)

        return self._persistence.execute(
            request
        )

    def clear_genealogy(
        self,
    ) -> None:
        """
        Remove all imported genealogy from the
        current project.
        """

        self._persistence.clear_genealogy()