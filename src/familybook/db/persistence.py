"""
Family Book Database Subsystem

Persistence Component

Implements the Persistence Component defined by FB-1450.
"""

from pathlib import Path
import sqlite3
from datetime import datetime, timezone
from familybook.db.contracts import (
    PersistenceRequest,
    OperationResult,
    ImportGedcomRequest,
    RegisterImportRequest,
    RegisterPersonRequest,
    RegisterFamilyRequest,
    RegisterFamilyChildRequest,
    ReplaceCurrentThemeRequest,
    GetCurrentThemeRequest,
    CurrentThemeResult,
    ThemePropertyValue,
    GetPublicationGraphDataRequest,
    PublicationGraphDataResult,
    PublicationPersonData,
    PublicationFamilyData,
    PublicationFamilyChildData,
    ReplaceProductionProfileRequest,
    RegisterProductionArtifactRequest,
    RegisterProductionArtifactResult,
    CreatePreflightRunRequest,
    CreatePreflightRunResult,
    TransitionPreflightRunRequest,
    TransitionPreflightRunResult,
    ListArtifactPreflightRunsRequest,
    RecordPreflightFindingsRequest,
    ListPreflightFindingsRequest,
    ListArtifactPreflightRunsResult,
    PreflightFindingsResult,
    PreflightFindingRecord,
    ProductionPreflightRunHistoryRecord,
    RecordEvaluationWithFindingsRequest,
    RecordEvaluationWithFindingsResult,
    GetArtifactEvaluationHistoryRequest,
    GetArtifactEvaluationHistoryResult,
    ProductionEvaluationHistoryRecord,
    ProductionFindingHistoryRecord,
    GetProductionArtifactRequest,
    GetProductionArtifactResult,
    ListProductionArtifactsRequest,
    ProductionArtifactSummaryRecord,
    ListProductionArtifactsResult,
    GetProductionProfileRequest,
    ListProductionProfilesRequest,
    ProductionProfileSummaryRecord,
    ListProductionProfilesResult,
    ProductionProfileResult,
    ProductionProfileValue,
    GetPublicationConfigurationRequest,
    PublicationConfigurationResult,
    SetPublicationContentRequest,
    SetPublicationContentsRequest,
    SetPublicationContentResult,
    GetPublicationContentRequest,
    PublicationContentRecord,
    PublicationContentResult,
    GetProductionProfileByIdRequest,
    CreatePublicationRequest,
    CreatePublicationResult,
    ListPublicationsRequest,
    PublicationSummaryRecord,
    ListPublicationsResult,
)

from familybook.db.exceptions import (
    InvalidPersistenceRequestError,
    PersistenceConnectionAlreadyOpenError,
    PersistenceConnectionNotOpenError,
)

from familybook.db.project_schema import (
    install_project_schema,
    verify_project_schema,
)

class Persistence:
    """
    Persistence Component.

    Responsible for providing controlled access to
    persistent Family Book project information.
    """

    def __init__(
        self
    ) -> None:
        """
        Initialize the Persistence Component.
        """

        self._connection: sqlite3.Connection | None = None

    #
    # Public Operations
    #

    def connect(
        self,
        database_path: Path
    ) -> None:
        """
        Establish a connection to a Family Book project.
        """

        if self._connection is not None:
            raise PersistenceConnectionAlreadyOpenError()

        self._connection = sqlite3.connect(
            database_path
        )

        self._connection.execute(
            "PRAGMA foreign_keys = ON"
        )

    def disconnect(
        self
    ) -> None:
        """
        Disconnect from the active Family Book project.
        """

        if self._connection is not None:

            self._connection.close()

            self._connection = None
            
    def clear_genealogy(
        self,
    ) -> None:
        """
        Remove all imported genealogy from the
        current project.
        """

        self._connection.execute(
        """
        DELETE FROM family_child
        """
        )

        self._connection.execute(
        """
        DELETE FROM family
        """
        )

        self._connection.execute(
        """
        DELETE FROM person
        """
        )

        self._connection.execute(
        """
        DELETE FROM import
        """
        )

        self._connection.commit()
        cursor = self._connection.execute(
            """
            SELECT COUNT(*) FROM person
            """
        )

        cursor = self._connection.execute(
          """
        SELECT COUNT(*) FROM family
        """
        )

        cursor = self._connection.execute(
            """
            SELECT COUNT(*) FROM family_child
            """
        )
        
    def install_schema(
        self
    ) -> None:
        """
        Install the Family Book project schema.
        """

        install_project_schema(
            self._connection
        )

    def verify_schema(
        self
    ) -> None:
        """
        Verify the Family Book project schema.
        """

        verify_project_schema(
            self._connection
        )


    def person_id_for_gedcom(
        self,
        gedcom_id: str,
    ) -> int | None:
        """
        Resolve a GEDCOM person identifier to a database person identifier.
        """
        if self._connection is None:
            raise PersistenceConnectionNotOpenError()

        cursor = self._connection.execute(
            """
            SELECT person_id
            FROM person
            WHERE gedcom_id = ?
            """,
            (gedcom_id,),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return int(row[0])
    
    def family_id_for_gedcom(
        self,
        gedcom_id: str,
    ) -> int | None:
        """
        Resolve a GEDCOM family identifier
        to a database family identifier.
        """

        cursor = self._connection.execute(
            """
            SELECT family_id

            FROM family

            WHERE gedcom_id = ?
            """,
            (
                gedcom_id,
            ),
        )

        row = cursor.fetchone()

        if row is None:

            return None

        return row[0]

    def execute(
        self,
        request: PersistenceRequest
    ) -> None:
        """
        Execute a persistence request.
        """

        if self._connection is None:
            raise PersistenceConnectionNotOpenError()

        if isinstance(
            request,
            ImportGedcomRequest
        ):

            return self._execute_import_gedcom(
                request
            )

        if isinstance(
            request,
            RegisterImportRequest
        ):

            return self._execute_register_import(
                request
            )
            
        if isinstance(
            request,
            RegisterPersonRequest
        ):

            return self._execute_register_person(
                request
            )
        
        if isinstance(
            request,
            RegisterFamilyRequest
        ):

            return self._execute_register_family(
                request
            )
        
        if isinstance(
            request,
            RegisterFamilyChildRequest
        ):

            return self._execute_register_family_child(
                request
            )

        if isinstance(
            request,
            ReplaceCurrentThemeRequest
        ):

            return self._execute_replace_current_theme(
                request
            )

        if isinstance(
            request,
            GetCurrentThemeRequest
        ):

            return self._execute_get_current_theme(
                request
            )

        if isinstance(
            request,
            ReplaceProductionProfileRequest
        ):

            return self._execute_replace_production_profile(
                request
            )

        if isinstance(request, RecordEvaluationWithFindingsRequest):
            return self._execute_record_evaluation_with_findings(request)

        if isinstance(request, GetArtifactEvaluationHistoryRequest):
            return self._execute_get_artifact_evaluation_history(request)

        if isinstance(
            request,
            RegisterProductionArtifactRequest
        ):

            return self._execute_register_production_artifact(
                request
            )

        if isinstance(request, CreatePreflightRunRequest):
            return self._execute_create_preflight_run(request)

        if isinstance(request, TransitionPreflightRunRequest):
            return self._execute_transition_preflight_run(request)

        if isinstance(request, ListArtifactPreflightRunsRequest):
            return self._execute_list_artifact_preflight_runs(request)

        if isinstance(request, RecordPreflightFindingsRequest):
            return self._execute_record_preflight_findings(request)

        if isinstance(request, ListPreflightFindingsRequest):
            return self._execute_list_preflight_findings(request)

        if isinstance(request, GetProductionArtifactRequest):
            return self._execute_get_production_artifact(request)

        if isinstance(
            request,
            ListProductionArtifactsRequest
        ):

            return self._execute_list_production_artifacts(
                request
            )

        if isinstance(
            request,
            ListProductionProfilesRequest
        ):

            return self._execute_list_production_profiles(
                request
            )

        if isinstance(
            request,
            GetProductionProfileRequest
        ):

            return self._execute_get_production_profile(
                request
            )
        
        if isinstance(
            request,
            GetProductionProfileByIdRequest
        ):

            return self._execute_get_production_profile_by_id(
                request
            )

        if isinstance(
            request,
            CreatePublicationRequest
        ):

            return self._execute_create_publication(
                request
            )

        if isinstance(
            request,
            ListPublicationsRequest
        ):

            return self._execute_list_publications(
                request
            )
            
        if isinstance(
            request,
            GetPublicationConfigurationRequest
        ):

            return self._execute_get_publication_configuration(
                request
            )

        if isinstance(request, SetPublicationContentsRequest):
            return self._execute_set_publication_contents(request)

        if isinstance(
            request,
            SetPublicationContentRequest
        ):

            return self._execute_set_publication_content(
                request
            )

        if isinstance(
            request,
            GetPublicationContentRequest
        ):

            return self._execute_get_publication_content(
                request
            )

        if isinstance(
            request,
            GetPublicationGraphDataRequest
        ):

            return self._execute_get_publication_graph_data(
                request
            )

        raise InvalidPersistenceRequestError()

    #
    # Private Operations
    #

    def _execute_import_gedcom(
        self,
        request: ImportGedcomRequest
    ) -> None:
        """
        Execute an Import GEDCOM request.
        """

        raise NotImplementedError()

    def _execute_register_import(
        self,
        request: RegisterImportRequest
    ) -> None:
        """
        Execute a Register Import request.
        """

        self._connection.execute(
            """
            INSERT INTO import (
                original_filename,
                source_hash,
                gedcom_version,
                character_encoding,
                source_application,
                imported_at,
                person_count,
                family_count,
                family_child_count
            )
            VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            (
                str(
                    request.original_filename
                ),
                request.source_hash,
                request.gedcom_version,
                request.character_encoding,
                request.source_application,
                request.imported_at.isoformat(),
                request.person_count,
                request.family_count,
                request.family_child_count,
            ),
        )

        self._connection.commit()
    
    def _execute_register_person(
        self,
        request: RegisterPersonRequest
    ) -> None:
        """
        Execute a Register Person request.
        """

        self._connection.execute(
        """
        INSERT INTO person (

            gedcom_id,
            sex,
            given_name,
            surname,
            name_original,

            birth_date_qualifier,
            birth_calendar,
            birth_year,
            birth_month,
            birth_day,
            birth_end_calendar,
            birth_end_year,
            birth_end_month,
            birth_end_day,
            birth_date_original,

            death_date_qualifier,
            death_calendar,
            death_year,
            death_month,
            death_day,
            death_end_calendar,
            death_end_year,
            death_end_month,
            death_end_day,
            death_date_original,

            publication_id

        )
        VALUES (

            ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?,
            ?

        )
        """,
        (
            request.gedcom_id,
            request.sex,
            request.given_name,
            request.surname,
            request.name_original,

            request.birth_date_qualifier,
            request.birth_calendar,
            request.birth_year,
            request.birth_month,
            request.birth_day,
            request.birth_end_calendar,
            request.birth_end_year,
            request.birth_end_month,
            request.birth_end_day,
            request.birth_date_original,

            request.death_date_qualifier,
            request.death_calendar,
            request.death_year,
            request.death_month,
            request.death_day,
            request.death_end_calendar,
            request.death_end_year,
            request.death_end_month,
            request.death_end_day,
            request.death_date_original,

            request.publication_id,
        ),
    )

        self._connection.commit()
        
    def _execute_register_family(
        self,
        request: RegisterFamilyRequest,
    ) -> None:
        """
        Execute a Register Family request.
        """

        self._connection.execute(
            """
            INSERT INTO family (

                gedcom_id,
                spouse_1_id,
                spouse_2_id,
                publication_id
            )
            VALUES (

                ?, ?, ?, ?

            )
            """,
            (
                request.gedcom_id,
                request.spouse_1_id,
                request.spouse_2_id,
                request.publication_id,
            ),
        )

        self._connection.commit()
        
    def _execute_register_family_child(
        self,
        request: RegisterFamilyChildRequest,
    ) -> None:
        """
        Execute a Register Family Child request.
        """

        self._connection.execute(
            """
            INSERT INTO family_child (

                family_id,
                child_person_id,
                child_order

            )
            VALUES (

                ?, ?, ?

            )
            """,
            (
                request.family_id,
                request.child_person_id,
                request.child_order,
            ),
        )

        self._connection.commit()
        
    def _execute_replace_current_theme(
        self,
        request: ReplaceCurrentThemeRequest,
    ) -> None:
        """
        Execute a Replace Current Theme request.
        """

        self._connection.execute(
            """
            DELETE FROM theme_property
            """
        )

        for property_value in request.properties:

            self._connection.execute(
                """
                INSERT INTO theme_property (
                    code,
                    property_group,
                    data_type,
                    unit,
                    classification,
                    value_boolean,
                    value_integer,
                    value_decimal,
                    value_text,
                    display_order,
                    active,
                    updated_at
                )
                VALUES (
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                )
                """,
                (
                    property_value.code,
                    property_value.property_group,
                    property_value.data_type,
                    property_value.unit,
                    property_value.classification,
                    property_value.value_boolean,
                    property_value.value_integer,
                    property_value.value_decimal,
                    property_value.value_text,
                    property_value.display_order,
                    property_value.active,
                    property_value.updated_at,
                ),
            )

    def _execute_get_current_theme(
        self,
        request: GetCurrentThemeRequest,
    ) -> CurrentThemeResult:
        """
        Execute a Get Current Theme request.
        """

        cursor = self._connection.execute(
            """
            SELECT
                code,
                property_group,
                data_type,
                unit,
                classification,
                value_boolean,
                value_integer,
                value_decimal,
                value_text,
                display_order,
                active,
                updated_at
            FROM theme_property
            ORDER BY theme_property_id
            """
        )

        properties = []

        for row in cursor.fetchall():

            properties.append(
                ThemePropertyValue(
                    code=row[0],
                    property_group=row[1],
                    data_type=row[2],
                    unit=row[3],
                    classification=row[4],
                    value_boolean=row[5],
                    value_integer=row[6],
                    value_decimal=row[7],
                    value_text=row[8],
                    display_order=row[9],
                    active=row[10],
                    updated_at=row[11],
                )
            )

        return CurrentThemeResult(
            properties=tuple(properties)
        )

    def _execute_get_publication_graph_data(
        self,
        request: GetPublicationGraphDataRequest,
    ) -> PublicationGraphDataResult:
        """
        Retrieve the normalized persistent data
        required to build the Publication Graph.
        """

        person_cursor = self._connection.execute(
            """
            SELECT

                person_id,
                publication_id,
                gedcom_id,
                name_original,
                sex,

                birth_date_qualifier,
                birth_calendar,
                birth_year,
                birth_month,
                birth_day,
                birth_end_calendar,
                birth_end_year,
                birth_end_month,
                birth_end_day,

                death_date_qualifier,
                death_calendar,
                death_year,
                death_month,
                death_day,
                death_end_calendar,
                death_end_year,
                death_end_month,
                death_end_day

            FROM person

            ORDER BY publication_id
            """
        )

        persons = tuple(
            PublicationPersonData(
                person_id=row[0],
                publication_id=row[1],
                gedcom_id=row[2],
                name_original=row[3],
                sex=row[4],
                birth_date_qualifier=row[5],
                birth_calendar=row[6],
                birth_year=row[7],
                birth_month=row[8],
                birth_day=row[9],
                birth_end_calendar=row[10],
                birth_end_year=row[11],
                birth_end_month=row[12],
                birth_end_day=row[13],
                death_date_qualifier=row[14],
                death_calendar=row[15],
                death_year=row[16],
                death_month=row[17],
                death_day=row[18],
                death_end_calendar=row[19],
                death_end_year=row[20],
                death_end_month=row[21],
                death_end_day=row[22],
            )
            for row in person_cursor
        )

        family_cursor = self._connection.execute(
            """
            SELECT

                family_id,
                publication_id,
                spouse_1_id,
                spouse_2_id

            FROM family

            ORDER BY publication_id
            """
        )

        families = tuple(
            PublicationFamilyData(
                family_id=row[0],
                publication_id=row[1],
                spouse_1_id=row[2],
                spouse_2_id=row[3],
            )
            for row in family_cursor
        )

        family_child_cursor = self._connection.execute(
            """
            SELECT

                family_id,
                child_person_id,
                child_order

            FROM family_child

            ORDER BY
                family_id,
                child_order
            """
        )

        family_children = tuple(
            PublicationFamilyChildData(
                family_id=row[0],
                child_person_id=row[1],
                child_order=row[2],
            )
            for row in family_child_cursor
        )

        return PublicationGraphDataResult(
            persons=persons,
            families=families,
            family_children=family_children,
        )

    def _execute_replace_production_profile(
        self,
        request: ReplaceProductionProfileRequest,
    ) -> None:
        """
        Execute a Replace Production Profile request.
        """

        cursor = self._connection.execute(
            """
            SELECT production_profile_id
            FROM production_profile
            WHERE name = ?
            """,
            (
                request.name,
            ),
        )

        row = cursor.fetchone()

        if row is None:

            cursor = self._connection.execute(
                """
                INSERT INTO production_profile (
                    name,
                    description,
                    printer_name,
                    created_at,
                    updated_at
                )
                VALUES (
                    ?, ?, ?, ?, ?
                )
                """,
                (
                    request.name,
                    request.description,
                    request.printer_name,
                    request.updated_at.isoformat(),
                    request.updated_at.isoformat(),
                ),
            )

            production_profile_id = (
                cursor.lastrowid
            )

        else:

            production_profile_id = row[0]

            self._connection.execute(
                """
                UPDATE production_profile
                SET
                    description = ?,
                    printer_name = ?,
                    updated_at = ?
                WHERE production_profile_id = ?
                """,
                (
                    request.description,
                    request.printer_name,
                    request.updated_at.isoformat(),
                    production_profile_id,
                ),
            )

            self._connection.execute(
                """
                DELETE FROM production_profile_value
                WHERE production_profile_id = ?
                """,
                (
                    production_profile_id,
                ),
            )

        for value in request.values:

            self._connection.execute(
                """
                INSERT INTO production_profile_value (
                    production_profile_id,
                    code,
                    property_group,
                    data_type,
                    unit,
                    value_boolean,
                    value_integer,
                    value_decimal,
                    value_text,
                    updated_at
                )
                VALUES (
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                )
                """,
                (
                    production_profile_id,
                    value.code,
                    value.property_group,
                    value.data_type,
                    value.unit,
                    value.value_boolean,
                    value.value_integer,
                    value.value_decimal,
                    value.value_text,
                    value.updated_at.isoformat(),
                ),
            )

    def _execute_record_evaluation_with_findings(
        self,
        request: RecordEvaluationWithFindingsRequest,
    ) -> RecordEvaluationWithFindingsResult:
        """Insert one evaluation and all findings; Operations owns the transaction."""
        cursor = self._connection.execute(
            """
            INSERT INTO production_evaluation (
                production_artifact_id, evaluation_result, evaluator_name,
                evaluator_version, evaluated_at, requirements_reference,
                evidence_reference
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                request.production_artifact_id,
                request.evaluation_result,
                request.evaluator_name,
                request.evaluator_version,
                request.evaluated_at,
                request.requirements_reference,
                request.evidence_reference,
            ),
        )
        evaluation_id = cursor.lastrowid

        for finding in request.findings:
            self._connection.execute(
                """
                INSERT INTO production_finding (
                    production_evaluation_id, requirement_code,
                    evaluation_result, severity, is_blocking,
                    expected_condition, observed_condition,
                    evidence_reference, evidence_provenance,
                    page_or_location, message, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    evaluation_id,
                    finding.requirement_code,
                    finding.evaluation_result,
                    finding.severity,
                    int(finding.is_blocking),
                    finding.expected_condition,
                    finding.observed_condition,
                    finding.evidence_reference,
                    finding.evidence_provenance,
                    finding.page_or_location,
                    finding.message,
                    finding.created_at,
                ),
            )

        return RecordEvaluationWithFindingsResult(
            success=True,
            production_evaluation_id=evaluation_id,
        )

    def _execute_get_artifact_evaluation_history(
        self,
        request: GetArtifactEvaluationHistoryRequest,
    ) -> GetArtifactEvaluationHistoryResult:
        """Read stored evaluation history without changing its outcomes."""
        rows = self._connection.execute(
            """
            SELECT
                a.production_artifact_id,
                e.production_evaluation_id, e.evaluation_result,
                e.evaluator_name, e.evaluator_version, e.evaluated_at,
                e.requirements_reference, e.evidence_reference,
                f.production_finding_id, f.requirement_code,
                f.evaluation_result, f.severity, f.is_blocking,
                f.expected_condition, f.observed_condition,
                f.evidence_reference, f.evidence_provenance,
                f.page_or_location, f.message, f.created_at
            FROM production_artifact AS a
            LEFT JOIN production_evaluation AS e
              ON e.production_artifact_id = a.production_artifact_id
            LEFT JOIN production_finding AS f
              ON f.production_evaluation_id = e.production_evaluation_id
            WHERE a.production_artifact_id = ?
            ORDER BY e.evaluated_at, e.production_evaluation_id,
                     f.created_at, f.production_finding_id
            """,
            (request.production_artifact_id,),
        ).fetchall()

        if not rows:
            return GetArtifactEvaluationHistoryResult(
                success=False,
                production_artifact_id=request.production_artifact_id,
                message="Production Artifact not found",
            )

        evaluations = []
        current_id = None
        current_metadata = None
        findings = []

        def append_current() -> None:
            if current_metadata is not None:
                evaluations.append(
                    ProductionEvaluationHistoryRecord(
                        *current_metadata,
                        findings=tuple(findings),
                    )
                )

        for row in rows:
            artifact_id, evaluation_id = row[:2]
            if evaluation_id is None:
                continue
            if evaluation_id != current_id:
                append_current()
                current_id = evaluation_id
                current_metadata = (
                    evaluation_id, artifact_id, row[2], row[3], row[4],
                    row[5], row[6], row[7],
                )
                findings = []
            if row[8] is not None:
                findings.append(
                    ProductionFindingHistoryRecord(
                        production_finding_id=row[8],
                        production_evaluation_id=evaluation_id,
                        requirement_code=row[9],
                        evaluation_result=row[10],
                        severity=row[11],
                        is_blocking=bool(row[12]),
                        expected_condition=row[13],
                        observed_condition=row[14],
                        evidence_reference=row[15],
                        evidence_provenance=row[16],
                        page_or_location=row[17],
                        message=row[18],
                        created_at=row[19],
                    )
                )
        append_current()
        return GetArtifactEvaluationHistoryResult(
            success=True,
            production_artifact_id=request.production_artifact_id,
            evaluations=tuple(evaluations),
        )

    def _execute_register_production_artifact(
        self,
        request: RegisterProductionArtifactRequest,
    ) -> RegisterProductionArtifactResult:
        """
        Insert an immutable Production Artifact record.

        Operations owns the surrounding transaction. This method
        deliberately does not commit or roll back.
        """

        cursor = self._connection.execute(
            """
            INSERT INTO production_artifact (
                publication_id,
                artifact_type,
                artifact_purpose,
                file_reference,
                filename,
                checksum,
                file_size_bytes,
                generated_at,
                renderer_name,
                renderer_version,
                generation_state_version,
                generation_state
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                request.publication_id,
                request.artifact_type,
                request.artifact_purpose,
                request.file_reference,
                request.filename,
                request.checksum,
                request.file_size_bytes,
                request.generated_at,
                request.renderer_name,
                request.renderer_version,
                request.generation_state_version,
                request.generation_state,
            ),
        )

        return RegisterProductionArtifactResult(
            success=True,
            production_artifact_id=cursor.lastrowid,
        )

    def _execute_create_preflight_run(
        self,
        request: CreatePreflightRunRequest,
    ) -> CreatePreflightRunResult:
        """Register a PENDING preflight run; transaction belongs to Operations."""
        cursor = self._connection.execute(
            """
            INSERT INTO production_preflight_run (
                production_artifact_id,
                preflight_provider,
                preflight_version,
                preflight_profile_reference,
                execution_status,
                preflight_result
            ) VALUES (?, ?, ?, ?, 'PENDING', 'NOT_EVALUATED')
            """,
            (
                request.production_artifact_id,
                request.provider,
                request.provider_version,
                request.preflight_profile_reference,
            ),
        )
        return CreatePreflightRunResult(
            success=True,
            production_preflight_run_id=cursor.lastrowid,
        )

    def _execute_transition_preflight_run(
        self,
        request: TransitionPreflightRunRequest,
    ) -> TransitionPreflightRunResult:
        """Atomically claim a legal transition from the expected stored state.

        Operations owns commit/rollback. A stale or missing run is not changed.
        Existing provider, execution time, and report evidence are preserved
        when the request does not supply replacements.
        """
        cursor = self._connection.execute(
            """
            UPDATE production_preflight_run
            SET execution_status = ?,
                preflight_result = ?,
                preflight_provider = COALESCE(?, preflight_provider),
                executed_at = COALESCE(?, executed_at),
                report_reference = COALESCE(?, report_reference),
                report_checksum = COALESCE(?, report_checksum)
            WHERE production_preflight_run_id = ?
              AND execution_status = ?
              AND (? <> 'RUNNING' OR
                   COALESCE(?, preflight_provider) IS NOT NULL)
              AND (? <> 'RUNNING' OR
                   COALESCE(?, executed_at) IS NOT NULL)
              AND (? <> 'FAILED' OR
                   COALESCE(?, preflight_provider) IS NOT NULL)
              AND (? <> 'FAILED' OR
                   COALESCE(?, executed_at) IS NOT NULL)
            """,
            (
                request.target_status,
                request.preflight_result,
                request.provider,
                request.executed_at,
                request.report_reference,
                request.report_checksum,
                request.production_preflight_run_id,
                request.expected_status,
                request.target_status,
                request.provider,
                request.target_status,
                request.executed_at,
                request.target_status,
                request.provider,
                request.target_status,
                request.executed_at,
            ),
        )
        if cursor.rowcount != 1:
            return TransitionPreflightRunResult(
                success=False,
                message="Preflight run missing, stale, or required metadata absent",
                production_preflight_run_id=request.production_preflight_run_id,
            )
        return TransitionPreflightRunResult(
            success=True,
            production_preflight_run_id=request.production_preflight_run_id,
        )

    def _execute_list_artifact_preflight_runs(
        self,
        request: ListArtifactPreflightRunsRequest,
    ) -> ListArtifactPreflightRunsResult:
        """Read an artifact's preflight history in stable run-ID order."""
        artifact_exists = self._connection.execute(
            "SELECT 1 FROM production_artifact WHERE production_artifact_id = ?",
            (request.production_artifact_id,),
        ).fetchone()
        if artifact_exists is None:
            return ListArtifactPreflightRunsResult(
                success=False,
                production_artifact_id=request.production_artifact_id,
                message="Production Artifact not found",
            )

        rows = self._connection.execute(
            """
            SELECT production_preflight_run_id, production_artifact_id,
                   preflight_provider, preflight_version,
                   preflight_profile_reference, execution_status,
                   preflight_result, executed_at, report_reference,
                   report_checksum
            FROM production_preflight_run
            WHERE production_artifact_id = ?
            ORDER BY production_preflight_run_id ASC
            """,
            (request.production_artifact_id,),
        ).fetchall()
        return ListArtifactPreflightRunsResult(
            success=True,
            production_artifact_id=request.production_artifact_id,
            runs=tuple(ProductionPreflightRunHistoryRecord(*row) for row in rows),
        )

    def _execute_record_preflight_findings(self, request):
        """Insert only once, while run is RUNNING; Operations owns transaction."""
        run = self._connection.execute(
            "SELECT execution_status FROM production_preflight_run WHERE production_preflight_run_id = ?",
            (request.production_preflight_run_id,),
        ).fetchone()
        if run is None or run[0] != "RUNNING":
            return PreflightFindingsResult(False, "Preflight run must exist and be RUNNING")
        existing = self._connection.execute(
            "SELECT 1 FROM production_preflight_finding WHERE production_preflight_run_id = ? LIMIT 1",
            (request.production_preflight_run_id,),
        ).fetchone()
        if existing:
            return PreflightFindingsResult(False, "Findings already recorded")
        self._connection.executemany(
            """INSERT INTO production_preflight_finding
               (production_preflight_run_id, finding_order, severity, original_message, affected_pages)
               VALUES (?, ?, ?, ?, ?)""",
            [(request.production_preflight_run_id, i, *item)
             for i, item in enumerate(request.findings, 1)],
        )
        return PreflightFindingsResult(True)

    def _execute_list_preflight_findings(self, request):
        run = self._connection.execute(
            "SELECT 1 FROM production_preflight_run WHERE production_preflight_run_id = ?",
            (request.production_preflight_run_id,),
        ).fetchone()
        if run is None:
            return PreflightFindingsResult(False, "Preflight run not found")
        rows = self._connection.execute(
            """SELECT finding_order, severity, original_message, affected_pages
               FROM production_preflight_finding WHERE production_preflight_run_id = ?
               ORDER BY finding_order""",
            (request.production_preflight_run_id,),
        ).fetchall()
        return PreflightFindingsResult(True, findings=tuple(PreflightFindingRecord(*row) for row in rows))

    def _execute_get_production_artifact(
        self,
        request: GetProductionArtifactRequest,
    ) -> GetProductionArtifactResult:
        """Retrieve one registered artifact without modification."""

        row = self._connection.execute(
            """
            SELECT
                production_artifact_id,
                publication_id,
                artifact_type,
                artifact_purpose,
                file_reference,
                filename,
                checksum,
                file_size_bytes,
                generated_at,
                renderer_name,
                renderer_version,
                generation_state_version
            FROM production_artifact
            WHERE production_artifact_id = ?
            """,
            (request.production_artifact_id,),
        ).fetchone()

        if row is None:
            return GetProductionArtifactResult(
                success=False,
                message="Production Artifact not found",
            )

        return GetProductionArtifactResult(
            success=True,
            artifact=ProductionArtifactSummaryRecord(*row),
        )

    def _execute_list_production_artifacts(
        self,
        request: ListProductionArtifactsRequest,
    ) -> ListProductionArtifactsResult:
        """Retrieve registered artifact metadata without modifying records."""

        query = """
            SELECT
                production_artifact_id,
                publication_id,
                artifact_type,
                artifact_purpose,
                file_reference,
                filename,
                checksum,
                file_size_bytes,
                generated_at,
                renderer_name,
                renderer_version,
                generation_state_version
            FROM production_artifact
        """
        parameters = ()

        if request.publication_id is not None:
            query += " WHERE publication_id = ?"
            parameters = (request.publication_id,)

        query += " ORDER BY production_artifact_id DESC"
        rows = self._connection.execute(query, parameters).fetchall()

        artifacts = tuple(
            ProductionArtifactSummaryRecord(
                production_artifact_id=row[0],
                publication_id=row[1],
                artifact_type=row[2],
                artifact_purpose=row[3],
                file_reference=row[4],
                filename=row[5],
                checksum=row[6],
                file_size_bytes=row[7],
                generated_at=row[8],
                renderer_name=row[9],
                renderer_version=row[10],
                generation_state_version=row[11],
            )
            for row in rows
        )

        return ListProductionArtifactsResult(
            success=True,
            artifacts=artifacts,
            message="Production Artifacts retrieved.",
        )

    def _execute_list_production_profiles(
        self,
        request: ListProductionProfilesRequest,
    ) -> ListProductionProfilesResult:
        """
        Retrieve the installed Production Profiles
        available in the current Project.
        """

        rows = self._connection.execute(
            """
            SELECT
                production_profile_id,
                name,
                description,
                printer_name
            FROM production_profile
            ORDER BY production_profile_id
            """
        ).fetchall()

        profiles = tuple(
            ProductionProfileSummaryRecord(
                production_profile_id=row[0],
                name=row[1],
                description=row[2],
                printer_name=row[3],
            )
            for row in rows
        )

        return ListProductionProfilesResult(
            success=True,
            message="Production Profiles retrieved.",
            exception=None,
            profiles=profiles,
        )

    def _execute_get_production_profile(
        self,
        request: GetProductionProfileRequest,
    ) -> ProductionProfileResult:
        """
        Execute a Get Production Profile request.
        """

        profile_row = self._connection.execute(
            """
            SELECT
                production_profile_id,
                name,
                description,
                printer_name,
                created_at,
                updated_at
            FROM production_profile
            WHERE name = ?
            """,
            (
                request.name,
            ),
        ).fetchone()

        if profile_row is None:

            raise ValueError(
                f"Production Profile not found: "
                f"{request.name}"
            )

        production_profile_id = (
            profile_row[0]
        )

        value_rows = self._connection.execute(
            """
            SELECT
                code,
                property_group,
                data_type,
                unit,
                value_boolean,
                value_integer,
                value_decimal,
                value_text,
                updated_at
            FROM production_profile_value
            WHERE production_profile_id = ?
            ORDER BY production_profile_value_id
            """,
            (
                production_profile_id,
            ),
        ).fetchall()

        values = tuple(
            ProductionProfileValue(
                code=row[0],
                property_group=row[1],
                data_type=row[2],
                unit=row[3],
                value_boolean=(
                    None
                    if row[4] is None
                    else bool(row[4])
                ),
                value_integer=row[5],
                value_decimal=row[6],
                value_text=row[7],
                updated_at=datetime.fromisoformat(
                    row[8]
                ),
            )
            for row in value_rows
        )

        return ProductionProfileResult(
            production_profile_id=(
                production_profile_id
            ),
            name=profile_row[1],
            description=profile_row[2],
            printer_name=profile_row[3],
            created_at=datetime.fromisoformat(
                profile_row[4]
            ),
            updated_at=datetime.fromisoformat(
                profile_row[5]
            ),
            values=values,
        )
    
    def _execute_get_production_profile_by_id(
        self,
        request: GetProductionProfileByIdRequest,
    ) -> ProductionProfileResult:
            """
            Execute a Get Production Profile By ID request.
            """

            profile_row = self._connection.execute(
                """
                SELECT
                    production_profile_id,
                    name,
                    description,
                    printer_name,
                    created_at,
                    updated_at
                FROM production_profile
                WHERE production_profile_id = ?
                """,
                (
                    request.production_profile_id,
                ),
            ).fetchone()

            if profile_row is None:

                raise ValueError(
                    f"Production Profile not found: "
                    f"{request.production_profile_id}"
                )

            production_profile_id = (
                profile_row[0]
            )

            value_rows = self._connection.execute(
                """
                SELECT
                    code,
                    property_group,
                    data_type,
                    unit,
                    value_boolean,
                    value_integer,
                    value_decimal,
                    value_text,
                    updated_at
                FROM production_profile_value
                WHERE production_profile_id = ?
                ORDER BY production_profile_value_id
                """,
                (
                    production_profile_id,
                ),
            ).fetchall()

            values = tuple(
                ProductionProfileValue(
                    code=row[0],
                    property_group=row[1],
                    data_type=row[2],
                    unit=row[3],
                    value_boolean=(
                        None
                        if row[4] is None
                        else bool(row[4])
                    ),
                    value_integer=row[5],
                    value_decimal=row[6],
                    value_text=row[7],
                    updated_at=datetime.fromisoformat(
                        row[8]
                    ),
                )
                for row in value_rows
            )

            return ProductionProfileResult(
                production_profile_id=(
                    production_profile_id
                ),
                name=profile_row[1],
                description=profile_row[2],
                printer_name=profile_row[3],
                created_at=datetime.fromisoformat(
                    profile_row[4]
                ),
                updated_at=datetime.fromisoformat(
                    profile_row[5]
                ),
                values=values,
            )

    def _execute_create_publication(
        self,
        request: CreatePublicationRequest,
    ) -> CreatePublicationResult:
        """
        Create one persistent Publication.
        """

        now = datetime.now(
            timezone.utc
        ).isoformat()

        cursor = self._connection.execute(
            """
            INSERT INTO publication (
                production_profile_id,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?)
            """,
            (
                request.production_profile_id,
                now,
                now,
            ),
        )

        self._connection.commit()

        return CreatePublicationResult(
            success=True,
            message="Publication created.",
            exception=None,
            publication_id=cursor.lastrowid,
        )

    def _execute_create_publication(
        self,
        request: CreatePublicationRequest,
    ) -> CreatePublicationResult:
        """
        Create one persistent Publication.
        """

        now = datetime.now(
            timezone.utc
        ).isoformat()

        cursor = self._connection.execute(
            """
            INSERT INTO publication (
                production_profile_id,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?)
            """,
            (
                request.production_profile_id,
                now,
                now,
            ),
        )

        self._connection.commit()

        return CreatePublicationResult(
            success=True,
            message="Publication created.",
            exception=None,
            publication_id=cursor.lastrowid,
        )

    def _execute_list_publications(
        self,
        request: ListPublicationsRequest,
    ) -> ListPublicationsResult:
        """
        Retrieve the persistent Publications
        available in the current Project.
        """

        rows = self._connection.execute(
            """
            SELECT
                publication_id,
                production_profile_id,
                created_at,
                updated_at
            FROM publication
            ORDER BY publication_id
            """
        ).fetchall()

        publications = tuple(
            PublicationSummaryRecord(
                publication_id=row[0],
                production_profile_id=row[1],
                created_at=row[2],
                updated_at=row[3],
            )
            for row in rows
        )

        return ListPublicationsResult(
            success=True,
            message="Publications retrieved.",
            exception=None,
            publications=publications,
        )
        
    def _execute_get_publication_configuration(
        self,
        request: GetPublicationConfigurationRequest,
    ) -> PublicationConfigurationResult:
        """
        Retrieve one persistent Publication
        configuration by Publication ID.
        """

        cursor = self._connection.execute(
        """
        SELECT
            publication_id,
            production_profile_id,
            created_at,
            updated_at
        FROM publication
        WHERE publication_id = ?
        """,
            (
                request.publication_id,
            ),
        )

        row = cursor.fetchone()

        if row is None:

            raise ValueError(
                "Publication configuration not found: "
                f"{request.publication_id}"
            )

        return PublicationConfigurationResult(
            success=True,
            message="Publication configuration retrieved.",
            exception=None,
            publication_id=row[0],
            production_profile_id=row[1],
            created_at=row[2],
            updated_at=row[3],
        )

    def _execute_set_publication_content(
        self,
        request: SetPublicationContentRequest,
    ) -> SetPublicationContentResult:
        """
        Create or replace one authored
        Publication content item.
        """

        now = datetime.now(
            timezone.utc
        ).isoformat()

        existing = self._connection.execute(
            """
            SELECT
                publication_content_id
            FROM publication_content
            WHERE publication_id = ?
              AND content_type = ?
            """,
            (
                request.publication_id,
                request.content_type,
            ),
        ).fetchone()

        if existing:

            publication_content_id = existing[0]

            self._connection.execute(
                """
                UPDATE publication_content
                SET
                    content_text = ?,
                    updated_at = ?
                WHERE publication_content_id = ?
                """,
                (
                    request.content_text,
                    now,
                    publication_content_id,
                ),
            )

        else:

            cursor = self._connection.execute(
                """
                INSERT INTO publication_content (
                    publication_id,
                    content_type,
                    content_text,
                    created_at,
                    updated_at
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    request.publication_id,
                    request.content_type,
                    request.content_text,
                    now,
                    now,
                ),
            )

            publication_content_id = (
                cursor.lastrowid
            )

        self._connection.commit()

        return SetPublicationContentResult(
            success=True,
            message="Publication content saved.",
            exception=None,
            publication_content_id=publication_content_id,
        )

    def _execute_set_publication_contents(
        self, request: SetPublicationContentsRequest,
    ) -> OperationResult:
        """Perform all writes without committing; Operations owns transaction."""
        existing_publication = self._connection.execute(
            "SELECT 1 FROM publication WHERE publication_id = ?",
            (request.publication_id,),
        ).fetchone()
        if existing_publication is None:
            raise ValueError("Publication does not exist.")
        now = datetime.now(timezone.utc).isoformat()
        for content_type, content_text in request.contents:
            existing = self._connection.execute(
                "SELECT publication_content_id FROM publication_content "
                "WHERE publication_id = ? AND content_type = ?",
                (request.publication_id, content_type),
            ).fetchone()
            if existing:
                self._connection.execute(
                    "UPDATE publication_content SET content_text = ?, updated_at = ? "
                    "WHERE publication_content_id = ?",
                    (content_text, now, existing[0]),
                )
            else:
                self._connection.execute(
                    "INSERT INTO publication_content "
                    "(publication_id, content_type, content_text, created_at, updated_at) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (request.publication_id, content_type, content_text, now, now),
                )
        return OperationResult(success=True, message="Publication contents saved.")

    def _execute_get_publication_content(
        self,
        request: GetPublicationContentRequest,
    ) -> PublicationContentResult:
        """
        Retrieve the persistent authored content
        for one Publication.
        """

        cursor = self._connection.execute(
            """
            SELECT
                publication_content_id,
                publication_id,
                content_type,
                content_text,
                created_at,
                updated_at
            FROM publication_content
            WHERE publication_id = ?
            ORDER BY publication_content_id
            """,
            (
                request.publication_id,
            ),
        )

        rows = cursor.fetchall()

        contents = tuple(
            PublicationContentRecord(
                publication_content_id=row[0],
                publication_id=row[1],
                content_type=row[2],
                content_text=row[3],
                created_at=row[4],
                updated_at=row[5],
            )
            for row in rows
        )

        return PublicationContentResult(
            success=True,
            message="Publication content retrieved.",
            exception=None,
            publication_id=request.publication_id,
            contents=contents,
        )

    def begin_transaction(
        self,
    ) -> None:
        """
        Begin a persistence transaction.
        """

        if self._connection is None:
            raise PersistenceConnectionNotOpenError()

        self._connection.execute(
            "BEGIN"
        )

    def commit_transaction(
        self,
    ) -> None:
        """
        Commit the active persistence transaction.
        """

        if self._connection is None:
            raise PersistenceConnectionNotOpenError()

        self._connection.commit()

    def rollback_transaction(
        self,
    ) -> None:
        """
        Roll back the active persistence transaction.
        """

        if self._connection is None:
            raise PersistenceConnectionNotOpenError()

        self._connection.rollback()