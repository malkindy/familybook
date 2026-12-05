"""
Family Book Database Subsystem

Persistence Contracts

Shared contracts used by the Database Subsystem.
"""

from datetime import datetime
from pathlib import Path


#
# Request Contracts
#

class PersistenceRequest:
    """
    Persistence Request.

    Base class for all persistence requests
    submitted to the Database Subsystem.
    """

    def __init__(
        self
    ) -> None:
        """
        Initialize a Persistence Request.
        """

        pass


class ImportGedcomRequest(
    PersistenceRequest
):
    """
    Import GEDCOM Request.

    Requests import of a GEDCOM file into
    the active Family Book project.
    """

    def __init__(
        self,
        gedcom_file: Path
    ) -> None:
        """
        Initialize an Import GEDCOM Request.
        """

        super().__init__()

        self._gedcom_file = gedcom_file

    @property
    def gedcom_file(
        self
    ) -> Path:
        """
        Return the GEDCOM file.
        """

        return self._gedcom_file


class RegisterImportRequest(
    PersistenceRequest
):
    """
    Register Import Request.

    Requests registration of an imported
    genealogy within the active Family Book
    project.
    """

    def __init__(
        self,
        original_filename: Path,
        source_hash: str,
        gedcom_version: str | None,
        character_encoding: str | None,
        source_application: str | None,
        imported_at: datetime,
        person_count: int,
        family_count: int,
        family_child_count: int,
    ) -> None:
        """
        Initialize a Register Import Request.
        """

        super().__init__()

        self._original_filename = original_filename
        self._source_hash = source_hash
        self._gedcom_version = gedcom_version
        self._character_encoding = character_encoding
        self._source_application = source_application
        self._imported_at = imported_at
        self._person_count = person_count
        self._family_count = family_count
        self._family_child_count = family_child_count

    @property
    def original_filename(
        self
    ) -> Path:
        """
        Return the original GEDCOM filename.
        """

        return self._original_filename

    @property
    def source_hash(
        self
    ) -> str:
        """
        Return the SHA-256 hash of the source file.
        """

        return self._source_hash

    @property
    def gedcom_version(
        self
    ) -> str | None:
        """
        Return the GEDCOM version.
        """

        return self._gedcom_version

    @property
    def character_encoding(
        self
    ) -> str | None:
        """
        Return the character encoding.
        """

        return self._character_encoding

    @property
    def source_application(
        self
    ) -> str | None:
        """
        Return the originating application.
        """

        return self._source_application

    @property
    def imported_at(
        self
    ) -> datetime:
        """
        Return the import timestamp.
        """

        return self._imported_at

    @property
    def person_count(
        self
    ) -> int:
        """
        Return the imported person count.
        """

        return self._person_count

    @property
    def family_count(
        self
    ) -> int:
        """
        Return the imported family count.
        """

        return self._family_count

    @property
    def family_child_count(
        self
    ) -> int:
        """
        Return the imported family-child count.
        """

        return self._family_child_count

class RegisterPersonRequest(
    PersistenceRequest
):
    """
    Register Person Request.

    Requests registration of a person within
    the active Family Book project.
    """

    def __init__(
        self,
        gedcom_id: str,
        sex: str,
        given_name: str | None,
        surname: str | None,
        name_original: str | None,
        birth_date_qualifier: str | None,
        birth_calendar: str | None,
        birth_year: int | None,
        birth_month: int | None,
        birth_day: int | None,
        birth_end_calendar: str | None,
        birth_end_year: int | None,
        birth_end_month: int | None,
        birth_end_day: int | None,
        birth_date_original: str | None,
        death_date_qualifier: str | None,
        death_calendar: str | None,
        death_year: int | None,
        death_month: int | None,
        death_day: int | None,
        death_end_calendar: str | None,
        death_end_year: int | None,
        death_end_month: int | None,
        death_end_day: int | None,
        death_date_original: str | None,
        publication_id: str,
    ) -> None:
        """
        Initialize a Register Person Request.
        """

        super().__init__()

        self._gedcom_id = gedcom_id
        self._sex = sex
        self._given_name = given_name
        self._surname = surname
        self._name_original = name_original

        self._birth_date_qualifier = birth_date_qualifier
        self._birth_calendar = birth_calendar
        self._birth_year = birth_year
        self._birth_month = birth_month
        self._birth_day = birth_day
        self._birth_end_calendar = birth_end_calendar
        self._birth_end_year = birth_end_year
        self._birth_end_month = birth_end_month
        self._birth_end_day = birth_end_day
        self._birth_date_original = birth_date_original

        self._death_date_qualifier = death_date_qualifier
        self._death_calendar = death_calendar
        self._death_year = death_year
        self._death_month = death_month
        self._death_day = death_day
        self._death_end_calendar = death_end_calendar
        self._death_end_year = death_end_year
        self._death_end_month = death_end_month
        self._death_end_day = death_end_day
        self._death_date_original = death_date_original

        self._publication_id = publication_id

    @property
    def gedcom_id(
        self
    ) -> str:
        """
        Return the GEDCOM identifier.
        """

        return self._gedcom_id

    @property
    def sex(
        self
    ) -> str:
        """
        Return the person's sex.
        """

        return self._sex

    @property
    def given_name(
        self
    ) -> str | None:
        """
        Return the given name.
        """

        return self._given_name

    @property
    def surname(
        self
    ) -> str | None:
        """
        Return the surname.
        """

        return self._surname

    @property
    def name_original(
        self
    ) -> str | None:
        """
        Return the original name.
        """

        return self._name_original

    @property
    def birth_date_qualifier(
        self
    ) -> str | None:
        """
        Return the birth date qualifier.
        """

        return self._birth_date_qualifier

    @property
    def birth_calendar(
        self
    ) -> str | None:
        """
        Return the birth calendar.
        """

        return self._birth_calendar

    @property
    def birth_year(
        self
    ) -> int | None:
        """
        Return the birth year.
        """

        return self._birth_year

    @property
    def birth_month(
        self
    ) -> int | None:
        """
        Return the birth month.
        """

        return self._birth_month

    @property
    def birth_day(
        self
    ) -> int | None:
        """
        Return the birth day.
        """

        return self._birth_day

    @property
    def birth_end_calendar(
        self
    ) -> str | None:
        """
        Return the birth end calendar.
        """

        return self._birth_end_calendar

    @property
    def birth_end_year(
        self
    ) -> int | None:
        """
        Return the birth end year.
        """

        return self._birth_end_year

    @property
    def birth_end_month(
        self
    ) -> int | None:
        """
        Return the birth end month.
        """

        return self._birth_end_month

    @property
    def birth_end_day(
        self
    ) -> int | None:
        """
        Return the birth end day.
        """

        return self._birth_end_day

    @property
    def birth_date_original(
        self
    ) -> str | None:
        """
        Return the original birth date.
        """

        return self._birth_date_original

    @property
    def death_date_qualifier(
        self
    ) -> str | None:
        """
        Return the death date qualifier.
        """

        return self._death_date_qualifier

    @property
    def death_calendar(
        self
    ) -> str | None:
        """
        Return the death calendar.
        """

        return self._death_calendar

    @property
    def death_year(
        self
    ) -> int | None:
        """
        Return the death year.
        """

        return self._death_year

    @property
    def death_month(
        self
    ) -> int | None:
        """
        Return the death month.
        """

        return self._death_month

    @property
    def death_day(
        self
    ) -> int | None:
        """
        Return the death day.
        """

        return self._death_day

    @property
    def death_end_calendar(
        self
    ) -> str | None:
        """
        Return the death end calendar.
        """

        return self._death_end_calendar

    @property
    def death_end_year(
        self
    ) -> int | None:
        """
        Return the death end year.
        """

        return self._death_end_year

    @property
    def death_end_month(
        self
    ) -> int | None:
        """
        Return the death end month.
        """

        return self._death_end_month

    @property
    def death_end_day(
        self
    ) -> int | None:
        """
        Return the death end day.
        """

        return self._death_end_day

    @property
    def death_date_original(
        self
    ) -> str | None:
        """
        Return the original death date.
        """

        return self._death_date_original

    @property
    def publication_id(
        self
    ) -> str:
        """
        Return the publication identifier.
        """

        return self._publication_id

#
# Result Contracts
#

class RegisterFamilyRequest(
    PersistenceRequest
):
    """
    Register Family Request.

    Requests registration of a family within
    the active Family Book project.
    """

    def __init__(
        self,
        gedcom_id: str,
        spouse_1_id: int | None,
        spouse_2_id: int | None,
        publication_id: str,
    ) -> None:
        """
        Initialize a Register Family Request.
        """

        super().__init__()

        self._gedcom_id = gedcom_id
        self._spouse_1_id = spouse_1_id
        self._spouse_2_id = spouse_2_id
        self._publication_id = publication_id

    @property
    def gedcom_id(self) -> str:
        return self._gedcom_id

    @property
    def spouse_1_id(self) -> int | None:
        return self._spouse_1_id

    @property
    def spouse_2_id(self) -> int | None:
        return self._spouse_2_id

    @property
    def publication_id(self) -> str:
        return self._publication_id
    
class RegisterFamilyChildRequest(
    PersistenceRequest
):
    """
    Register Family Child Request.

    Requests registration of a family-child
    relationship within the active Family
    Book project.
    """

    def __init__(
        self,
        family_id: int,
        child_person_id: int,
        child_order: int,
    ) -> None:
        """
        Initialize a Register Family Child
        Request.
        """

        super().__init__()

        self._family_id = family_id
        self._child_person_id = child_person_id
        self._child_order = child_order

    @property
    def family_id(
        self,
    ) -> int:
        """
        Return the family identifier.
        """

        return self._family_id

    @property
    def child_person_id(
        self,
    ) -> int:
        """
        Return the child person identifier.
        """

        return self._child_person_id

    @property
    def child_order(
        self,
    ) -> int:
        """
        Return the child order.
        """

        return self._child_order
    
class ThemePropertyValue:
    """
    Persistent Theme Property Value.

    Represents one complete Theme property
    prepared for persistence.
    """

    def __init__(
        self,
        code: str,
        property_group: str,
        data_type: str,
        unit: str | None,
        classification: str,
        value_boolean: int | None,
        value_integer: int | None,
        value_decimal: float | None,
        value_text: str | None,
        display_order: int | None,
        active: int,
        updated_at: str,
    ) -> None:

        self.code = code
        self.property_group = property_group
        self.data_type = data_type
        self.unit = unit
        self.classification = classification
        self.value_boolean = value_boolean
        self.value_integer = value_integer
        self.value_decimal = value_decimal
        self.value_text = value_text
        self.display_order = display_order
        self.active = active
        self.updated_at = updated_at


class ReplaceCurrentThemeRequest(
    PersistenceRequest
):
    """
    Replace Current Theme Request.

    Requests atomic replacement of the
    complete persistent Theme configuration.
    """

    def __init__(
        self,
        properties: tuple[ThemePropertyValue, ...],
    ) -> None:

        super().__init__()

        self._properties = properties

    @property
    def properties(
        self,
    ) -> tuple[ThemePropertyValue, ...]:

        return self._properties

class GetCurrentThemeRequest(
    PersistenceRequest
):
    """
    Get Current Theme Request.

    Requests retrieval of the complete
    persistent Theme configuration.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__()

class ProductionProfileValue:
    """
    Persistent Production Profile Value.

    Represents one controlled Production requirement
    prepared for persistence.
    """

    def __init__(
        self,
        code: str,
        property_group: str,
        data_type: str,
        unit: str | None,
        value_boolean: bool | None = None,
        value_integer: int | None = None,
        value_decimal: float | None = None,
        value_text: str | None = None,
        updated_at: datetime | None = None,
    ) -> None:

        self._code = code
        self._property_group = property_group
        self._data_type = data_type
        self._unit = unit

        self._value_boolean = value_boolean
        self._value_integer = value_integer
        self._value_decimal = value_decimal
        self._value_text = value_text

        self._updated_at = updated_at

    @property
    def code(
        self,
    ) -> str:

        return self._code

    @property
    def property_group(
        self,
    ) -> str:

        return self._property_group

    @property
    def data_type(
        self,
    ) -> str:

        return self._data_type

    @property
    def unit(
        self,
    ) -> str | None:

        return self._unit

    @property
    def value_boolean(
        self,
    ) -> bool | None:

        return self._value_boolean

    @property
    def value_integer(
        self,
    ) -> int | None:

        return self._value_integer

    @property
    def value_decimal(
        self,
    ) -> float | None:

        return self._value_decimal

    @property
    def value_text(
        self,
    ) -> str | None:

        return self._value_text

    @property
    def updated_at(
        self,
    ) -> datetime | None:

        return self._updated_at


class ReplaceProductionProfileRequest(
    PersistenceRequest
):
    """
    Replace Production Profile Request.

    Requests atomic installation or replacement of one
    Production Profile and its complete Production Profile
    Value set.
    """

    def __init__(
        self,
        name: str,
        description: str | None,
        printer_name: str | None,
        values: tuple[
            ProductionProfileValue,
            ...
        ],
        updated_at: datetime,
    ) -> None:

        super().__init__()

        self._name = name
        self._description = description
        self._printer_name = printer_name
        self._values = values
        self._updated_at = updated_at

    @property
    def name(
        self,
    ) -> str:

        return self._name

    @property
    def description(
        self,
    ) -> str | None:

        return self._description

    @property
    def printer_name(
        self,
    ) -> str | None:

        return self._printer_name

    @property
    def values(
        self,
    ) -> tuple[
        ProductionProfileValue,
        ...
    ]:

        return self._values

    @property
    def updated_at(
        self,
    ) -> datetime:

        return self._updated_at

class EvaluationFindingInput:
    """One validated finding supplied for persistent evaluation recording."""

    def __init__(
        self,
        requirement_code: str,
        evaluation_result: str,
        severity: str,
        is_blocking: bool,
        evidence_provenance: str,
        message: str,
        created_at: str,
        expected_condition: str | None = None,
        observed_condition: str | None = None,
        evidence_reference: str | None = None,
        page_or_location: str | None = None,
    ) -> None:
        self.requirement_code = requirement_code
        self.evaluation_result = evaluation_result
        self.severity = severity
        self.is_blocking = is_blocking
        self.evidence_provenance = evidence_provenance
        self.message = message
        self.created_at = created_at
        self.expected_condition = expected_condition
        self.observed_condition = observed_condition
        self.evidence_reference = evidence_reference
        self.page_or_location = page_or_location


class RecordEvaluationWithFindingsRequest(PersistenceRequest):
    """Record one validated evaluation and all its findings atomically."""

    def __init__(
        self,
        production_artifact_id: int,
        evaluation_result: str,
        evaluator_name: str,
        evaluator_version: str,
        evaluated_at: str,
        requirements_reference: str,
        findings: tuple[EvaluationFindingInput, ...],
        evidence_reference: str | None = None,
    ) -> None:
        super().__init__()
        self.production_artifact_id = production_artifact_id
        self.evaluation_result = evaluation_result
        self.evaluator_name = evaluator_name
        self.evaluator_version = evaluator_version
        self.evaluated_at = evaluated_at
        self.requirements_reference = requirements_reference
        self.evidence_reference = evidence_reference
        self.findings = tuple(findings)


class RegisterProductionArtifactRequest(
    PersistenceRequest
):
    """
    Register one deliberately retained PDF as a Production Artifact.

    Production validates file and generation provenance before
    submitting this persistence request.
    """

    def __init__(
        self,
        publication_id: int,
        artifact_type: str,
        artifact_purpose: str,
        file_reference: str,
        filename: str,
        checksum: str,
        file_size_bytes: int,
        generated_at: str,
        renderer_name: str,
        renderer_version: str,
        generation_state_version: int,
        generation_state: str,
    ) -> None:

        super().__init__()

        self._publication_id = publication_id
        self._artifact_type = artifact_type
        self._artifact_purpose = artifact_purpose
        self._file_reference = file_reference
        self._filename = filename
        self._checksum = checksum
        self._file_size_bytes = file_size_bytes
        self._generated_at = generated_at
        self._renderer_name = renderer_name
        self._renderer_version = renderer_version
        self._generation_state_version = generation_state_version
        self._generation_state = generation_state

    @property
    def publication_id(self) -> int:
        return self._publication_id

    @property
    def artifact_type(self) -> str:
        return self._artifact_type

    @property
    def artifact_purpose(self) -> str:
        return self._artifact_purpose

    @property
    def file_reference(self) -> str:
        return self._file_reference

    @property
    def filename(self) -> str:
        return self._filename

    @property
    def checksum(self) -> str:
        return self._checksum

    @property
    def file_size_bytes(self) -> int:
        return self._file_size_bytes

    @property
    def generated_at(self) -> str:
        return self._generated_at

    @property
    def renderer_name(self) -> str:
        return self._renderer_name

    @property
    def renderer_version(self) -> str:
        return self._renderer_version

    @property
    def generation_state_version(self) -> int:
        return self._generation_state_version

    @property
    def generation_state(self) -> str:
        return self._generation_state


class CreatePreflightRunRequest(PersistenceRequest):
    """Register a PENDING preflight execution for an existing artifact.

    This request does not launch the external provider.
    """

    def __init__(
        self,
        production_artifact_id: int,
        provider: str | None = None,
        provider_version: str | None = None,
        preflight_profile_reference: str | None = None,
    ) -> None:
        super().__init__()
        if type(production_artifact_id) is not int or production_artifact_id <= 0:
            raise ValueError("production_artifact_id must be a positive integer")
        for name, value in (
            ("provider", provider),
            ("provider_version", provider_version),
            ("preflight_profile_reference", preflight_profile_reference),
        ):
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise ValueError(f"{name} must be a non-empty string or None")
        self._production_artifact_id = production_artifact_id
        self._provider = provider
        self._provider_version = provider_version
        self._preflight_profile_reference = preflight_profile_reference

    @property
    def production_artifact_id(self) -> int:
        return self._production_artifact_id

    @property
    def provider(self) -> str | None:
        return self._provider

    @property
    def provider_version(self) -> str | None:
        return self._provider_version

    @property
    def preflight_profile_reference(self) -> str | None:
        return self._preflight_profile_reference


class TransitionPreflightRunRequest(PersistenceRequest):
    """Request an expected-state transition of an existing preflight run.

    Persistence must enforce the expected status atomically; this contract
    validates the requested transition but does not change stored state.
    """

    ALLOWED_TRANSITIONS = frozenset({
        ("PENDING", "RUNNING"),
        ("RUNNING", "COMPLETED"),
        ("RUNNING", "FAILED"),
    })

    def __init__(
        self,
        production_preflight_run_id: int,
        expected_status: str,
        target_status: str,
        provider: str | None = None,
        executed_at: str | None = None,
        preflight_result: str = "NOT_EVALUATED",
        report_reference: str | None = None,
        report_checksum: str | None = None,
    ) -> None:
        super().__init__()
        if type(production_preflight_run_id) is not int or production_preflight_run_id <= 0:
            raise ValueError("production_preflight_run_id must be a positive integer")
        if (expected_status, target_status) not in self.ALLOWED_TRANSITIONS:
            raise ValueError("Unsupported preflight state transition")
        if preflight_result not in ("PASS", "FAIL", "NOT_EVALUATED"):
            raise ValueError("Invalid preflight_result")
        if target_status != "COMPLETED" and preflight_result != "NOT_EVALUATED":
            raise ValueError("Non-completed runs must be NOT_EVALUATED")
        for name, value in (
            ("provider", provider),
            ("executed_at", executed_at),
            ("report_reference", report_reference),
        ):
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise ValueError(f"{name} must be a non-empty string or None")
        if target_status == "COMPLETED" and (
            report_reference is None or report_checksum is None
        ):
            raise ValueError("Completed runs require report evidence")
        if report_checksum is not None and (
            not isinstance(report_checksum, str)
            or len(report_checksum) != 64
            or any(c not in "0123456789abcdefABCDEF" for c in report_checksum)
        ):
            raise ValueError("report_checksum must be a SHA-256 hex digest")

        self._production_preflight_run_id = production_preflight_run_id
        self._expected_status = expected_status
        self._target_status = target_status
        self._provider = provider
        self._executed_at = executed_at
        self._preflight_result = preflight_result
        self._report_reference = report_reference
        self._report_checksum = report_checksum

    @property
    def production_preflight_run_id(self) -> int:
        return self._production_preflight_run_id

    @property
    def expected_status(self) -> str:
        return self._expected_status

    @property
    def target_status(self) -> str:
        return self._target_status

    @property
    def provider(self) -> str | None:
        return self._provider

    @property
    def executed_at(self) -> str | None:
        return self._executed_at

    @property
    def preflight_result(self) -> str:
        return self._preflight_result

    @property
    def report_reference(self) -> str | None:
        return self._report_reference

    @property
    def report_checksum(self) -> str | None:
        return self._report_checksum


class ListArtifactPreflightRunsRequest(PersistenceRequest):
    """Read the recorded preflight executions for one Production Artifact.

    The request is read-only; persistence determines the stable ordering.
    """

    def __init__(self, production_artifact_id: int) -> None:
        super().__init__()
        if type(production_artifact_id) is not int or production_artifact_id <= 0:
            raise ValueError("production_artifact_id must be a positive integer")
        self._production_artifact_id = production_artifact_id

    @property
    def production_artifact_id(self) -> int:
        return self._production_artifact_id


class RecordPreflightFindingsRequest(PersistenceRequest):
    """Atomically record ordered external observations for one preflight run."""

    def __init__(self, production_preflight_run_id: int, findings: tuple):
        super().__init__()
        if type(production_preflight_run_id) is not int or production_preflight_run_id <= 0:
            raise ValueError("production_preflight_run_id must be positive")
        if not isinstance(findings, (tuple, list)):
            raise ValueError("findings must be a tuple or list")
        checked = []
        for item in findings:
            if not isinstance(item, (tuple, list)) or len(item) != 3:
                raise ValueError("Each finding must be (severity, original_message, affected_pages)")
            severity, message, pages = item
            if not isinstance(severity, str) or not severity.strip():
                raise ValueError("severity must be non-empty")
            if not isinstance(message, str) or not message.strip():
                raise ValueError("original_message must be non-empty")
            if pages is not None and not isinstance(pages, str):
                raise ValueError("affected_pages must be text or None")
            checked.append((severity, message, pages))
        self.production_preflight_run_id = production_preflight_run_id
        self.findings = tuple(checked)


class ListPreflightFindingsRequest(PersistenceRequest):
    """Retrieve provider-neutral findings belonging to one preflight run."""

    def __init__(self, production_preflight_run_id: int):
        super().__init__()
        if type(production_preflight_run_id) is not int or production_preflight_run_id <= 0:
            raise ValueError("production_preflight_run_id must be positive")
        self.production_preflight_run_id = production_preflight_run_id


class GetArtifactEvaluationHistoryRequest(PersistenceRequest):
    """Retrieve recorded evaluations and findings for one Production Artifact."""

    def __init__(self, production_artifact_id: int) -> None:
        super().__init__()
        if type(production_artifact_id) is not int or production_artifact_id <= 0:
            raise ValueError("production_artifact_id must be a positive integer")
        self._production_artifact_id = production_artifact_id

    @property
    def production_artifact_id(self) -> int:
        return self._production_artifact_id


class GetProductionArtifactRequest(PersistenceRequest):
    """Request metadata for one registered Production Artifact."""

    def __init__(self, production_artifact_id: int) -> None:
        super().__init__()
        if type(production_artifact_id) is not int or production_artifact_id <= 0:
            raise ValueError("production_artifact_id must be a positive integer")
        self._production_artifact_id = production_artifact_id

    @property
    def production_artifact_id(self) -> int:
        return self._production_artifact_id


class ListProductionArtifactsRequest(
    PersistenceRequest
):
    """Request a read-only list of registered Production Artifacts."""

    def __init__(
        self,
        publication_id: int | None = None,
    ) -> None:
        super().__init__()
        if publication_id is not None and (
            type(publication_id) is not int or publication_id <= 0
        ):
            raise ValueError("publication_id must be a positive integer")
        self._publication_id = publication_id

    @property
    def publication_id(self) -> int | None:
        return self._publication_id


class ListProductionProfilesRequest(
    PersistenceRequest
):
    """
    List Production Profiles Request.

    Requests the installed Production Profiles
    available in the current Project.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__()

class GetProductionProfileRequest(
    PersistenceRequest
):
    """
    Get Production Profile Request.

    Requests retrieval of one installed
    Production Profile by name.
    """

    def __init__(
        self,
        name: str,
    ) -> None:

        super().__init__()

        self._name = name

    @property
    def name(
        self,
    ) -> str:

        return self._name

class GetProductionProfileByIdRequest(
    PersistenceRequest
):
    """
    Get Production Profile By ID Request.

    Requests retrieval of one persistent
    Production Profile by its database ID.
    """

    def __init__(
        self,
        production_profile_id: int,
    ) -> None:

        super().__init__()

        self._production_profile_id = (
            production_profile_id
        )

    @property
    def production_profile_id(
        self,
    ) -> int:

        return self._production_profile_id

class ListPublicationsRequest(
    PersistenceRequest
):
    """
    List Publications Request.

    Requests the persistent Publications
    available in the current Project.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__()

class CreatePublicationRequest(
    PersistenceRequest
):
    """
    Create Publication Request.

    Requests creation of one persistent
    Publication using an installed
    Production Profile.
    """

    def __init__(
        self,
        production_profile_id: int,
    ) -> None:

        super().__init__()

        self._production_profile_id = (
            production_profile_id
        )

    @property
    def production_profile_id(
        self,
    ) -> int:

        return self._production_profile_id

class GetPublicationConfigurationRequest(
    PersistenceRequest
):
    """
    Get Publication Configuration Request.

    Requests retrieval of the persistent
    Publication configuration.
    """

    def __init__(
        self,
        publication_id: int,
    ) -> None:

        super().__init__()

        self._publication_id = publication_id

    @property
    def publication_id(
        self,
    ) -> int:

        return self._publication_id

class SetPublicationContentRequest(
    PersistenceRequest
):
    """
    Set Publication Content Request.

    Creates or replaces one authored content
    item belonging to a Publication.
    """

    def __init__(
        self,
        publication_id: int,
        content_type: str,
        content_text: str,
    ) -> None:

        super().__init__()

        self._publication_id = publication_id
        self._content_type = content_type
        self._content_text = content_text

    @property
    def publication_id(
        self,
    ) -> int:

        return self._publication_id

    @property
    def content_type(
        self,
    ) -> str:

        return self._content_type

    @property
    def content_text(
        self,
    ) -> str:

        return self._content_text

class SetPublicationContentsRequest(PersistenceRequest):
    """Atomically replace multiple authored items for one Publication."""

    def __init__(self, publication_id: int, contents: dict[str, str]) -> None:
        super().__init__()
        if type(publication_id) is not int or publication_id <= 0:
            raise ValueError("A positive publication ID is required.")
        if not isinstance(contents, dict) or not contents:
            raise ValueError("At least one content item is required.")
        allowed = {
            "TITLE", "SUBTITLE", "INTRODUCTION", "ACKNOWLEDGEMENTS",
            "DEDICATION", "EXPLANATORY_TEXT", "BACK_COVER_TEXT", "REFERENCES",
        }
        if any(
            not isinstance(key, str) or key not in allowed or not isinstance(value, str)
            for key, value in contents.items()
        ):
            raise ValueError("Invalid Publication content type or text.")
        self._publication_id = publication_id
        self._contents = tuple(contents.items())

    @property
    def publication_id(self) -> int:
        return self._publication_id

    @property
    def contents(self) -> tuple[tuple[str, str], ...]:
        return self._contents


class GetPublicationContentRequest(
    PersistenceRequest
):
    """
    Get Publication Content Request.

    Requests retrieval of the persistent
    authored content for one Publication.
    """

    def __init__(
        self,
        publication_id: int,
    ) -> None:

        super().__init__()

        self._publication_id = publication_id

    @property
    def publication_id(
        self,
    ) -> int:

        return self._publication_id

class GetPublicationGraphDataRequest(
    PersistenceRequest
):
    """
    Get Publication Graph Data Request.

    Requests the normalized genealogy data
    required to construct the in-memory
    Publication Graph.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__()


class PublicationPersonData:
    """
    Persistent Person data required by the
    Publication Graph builder.
    """

    def __init__(
        self,
        person_id: int,
        publication_id: str,
        gedcom_id: str,
        name_original: str | None,
        sex: str,
        birth_date_qualifier: str | None,
        birth_calendar: str | None,
        birth_year: int | None,
        birth_month: int | None,
        birth_day: int | None,
        birth_end_calendar: str | None,
        birth_end_year: int | None,
        birth_end_month: int | None,
        birth_end_day: int | None,
        death_date_qualifier: str | None,
        death_calendar: str | None,
        death_year: int | None,
        death_month: int | None,
        death_day: int | None,
        death_end_calendar: str | None,
        death_end_year: int | None,
        death_end_month: int | None,
        death_end_day: int | None,
    ) -> None:

        self.person_id = person_id
        self.publication_id = publication_id
        self.gedcom_id = gedcom_id
        self.name_original = name_original
        self.sex = sex

        self.birth_date_qualifier = birth_date_qualifier
        self.birth_calendar = birth_calendar
        self.birth_year = birth_year
        self.birth_month = birth_month
        self.birth_day = birth_day
        self.birth_end_calendar = birth_end_calendar
        self.birth_end_year = birth_end_year
        self.birth_end_month = birth_end_month
        self.birth_end_day = birth_end_day

        self.death_date_qualifier = death_date_qualifier
        self.death_calendar = death_calendar
        self.death_year = death_year
        self.death_month = death_month
        self.death_day = death_day
        self.death_end_calendar = death_end_calendar
        self.death_end_year = death_end_year
        self.death_end_month = death_end_month
        self.death_end_day = death_end_day


class PublicationFamilyData:
    """
    Persistent Family data required by the
    Publication Graph builder.
    """

    def __init__(
        self,
        family_id: int,
        publication_id: str,
        spouse_1_id: int | None,
        spouse_2_id: int | None,
    ) -> None:

        self.family_id = family_id
        self.publication_id = publication_id
        self.spouse_1_id = spouse_1_id
        self.spouse_2_id = spouse_2_id


class PublicationFamilyChildData:
    """
    Persistent Family-Child relationship data
    required by the Publication Graph builder.
    """

    def __init__(
        self,
        family_id: int,
        child_person_id: int,
        child_order: int,
    ) -> None:

        self.family_id = family_id
        self.child_person_id = child_person_id
        self.child_order = child_order


class OperationResult:
    """
    Operation Result.

    Represents the outcome of a persistence
    operation coordinated by the Database
    Subsystem.
    """

    def __init__(
        self,
        success: bool,
        message: str | None = None,
        exception: Exception | None = None,
    ) -> None:
        """
        Initialize an Operation Result.
        """

        self._success = success
        self._message = message
        self._exception = exception

    @property
    def success(
        self
    ) -> bool:
        """
        Return whether the operation
        completed successfully.
        """

        return self._success

    @property
    def message(
        self
    ) -> str | None:
        """
        Return the operation message.
        """

        return self._message

    @property
    def exception(
        self
    ) -> Exception | None:
        """
        Return the exception associated
        with the operation, if any.
        """

        return self._exception

class PublicationConfigurationResult(
    OperationResult
):
    """
    Publication Configuration Result.

    Contains the persistent Publication
    configuration retrieved by Publisher.
    """

    def __init__(
        self,
        success: bool,
        message: str,
        exception,
        publication_id: int | None,
        production_profile_id: int | None,
        created_at: str | None,
        updated_at: str | None,
    ) -> None:

        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )

        self._publication_id = publication_id
        self._production_profile_id = production_profile_id
        self._created_at = created_at
        self._updated_at = updated_at

    @property
    def publication_id(
        self,
    ) -> int | None:

        return self._publication_id

    @property
    def production_profile_id(
        self,
    ) -> int | None:

        return self._production_profile_id

    @property
    def created_at(
        self,
    ) -> str | None:

        return self._created_at

    @property
    def updated_at(
        self,
    ) -> str | None:

        return self._updated_at

class RecordEvaluationWithFindingsResult(OperationResult):
    """Identity returned after atomic evaluation/finding recording."""

    def __init__(
        self,
        success: bool,
        message: str | None = None,
        exception: Exception | None = None,
        production_evaluation_id: int | None = None,
    ) -> None:
        super().__init__(success=success, message=message, exception=exception)
        self._production_evaluation_id = production_evaluation_id

    @property
    def production_evaluation_id(self) -> int | None:
        return self._production_evaluation_id


class PreflightFindingRecord:
    """Read-only snapshot of a provider-neutral external finding."""

    def __init__(self, finding_order, severity, original_message, affected_pages):
        self.finding_order = finding_order
        self.severity = severity
        self.original_message = original_message
        self.affected_pages = affected_pages


class PreflightFindingsResult(OperationResult):
    def __init__(self, success, message=None, findings=()):
        super().__init__(success=success, message=message)
        self.findings = tuple(findings)


class CreatePreflightRunResult(OperationResult):
    """Result of registering one PENDING external preflight execution."""

    def __init__(
        self,
        success: bool,
        message: str | None = None,
        exception: Exception | None = None,
        production_preflight_run_id: int | None = None,
    ) -> None:
        super().__init__(success=success, message=message, exception=exception)
        self._production_preflight_run_id = production_preflight_run_id

    @property
    def production_preflight_run_id(self) -> int | None:
        return self._production_preflight_run_id


class TransitionPreflightRunResult(OperationResult):
    """Result of an expected-state preflight run transition."""

    def __init__(
        self,
        success: bool,
        message: str | None = None,
        exception: Exception | None = None,
        production_preflight_run_id: int | None = None,
    ) -> None:
        super().__init__(success=success, message=message, exception=exception)
        self._production_preflight_run_id = production_preflight_run_id

    @property
    def production_preflight_run_id(self) -> int | None:
        return self._production_preflight_run_id


class ProductionPreflightRunHistoryRecord:
    """Read-only snapshot of one persisted external preflight execution."""

    def __init__(
        self,
        production_preflight_run_id: int,
        production_artifact_id: int,
        preflight_provider: str | None,
        preflight_version: str | None,
        preflight_profile_reference: str | None,
        execution_status: str,
        preflight_result: str,
        executed_at: str | None,
        report_reference: str | None,
        report_checksum: str | None,
    ) -> None:
        self.production_preflight_run_id = production_preflight_run_id
        self.production_artifact_id = production_artifact_id
        self.preflight_provider = preflight_provider
        self.preflight_version = preflight_version
        self.preflight_profile_reference = preflight_profile_reference
        self.execution_status = execution_status
        self.preflight_result = preflight_result
        self.executed_at = executed_at
        self.report_reference = report_reference
        self.report_checksum = report_checksum


class ListArtifactPreflightRunsResult(OperationResult):
    """Read-only preflight history; an empty tuple means no recorded runs."""

    def __init__(
        self,
        success: bool,
        production_artifact_id: int,
        runs: tuple[ProductionPreflightRunHistoryRecord, ...] = (),
        message: str | None = None,
        exception: Exception | None = None,
    ) -> None:
        super().__init__(success=success, message=message, exception=exception)
        self._production_artifact_id = production_artifact_id
        self._runs = tuple(runs)

    @property
    def production_artifact_id(self) -> int:
        return self._production_artifact_id

    @property
    def runs(self) -> tuple[ProductionPreflightRunHistoryRecord, ...]:
        return self._runs


class RegisterProductionArtifactResult(
    OperationResult
):
    """
    Result of registering one persistent Production Artifact.
    """

    def __init__(
        self,
        success: bool,
        message: str | None = None,
        exception: Exception | None = None,
        production_artifact_id: int | None = None,
    ) -> None:

        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )
        self._production_artifact_id = production_artifact_id

    @property
    def production_artifact_id(self) -> int | None:
        return self._production_artifact_id


class CreatePublicationResult(
    OperationResult
):
    """
    Create Publication Result.

    Contains the identity of the newly
    created persistent Publication.
    """

    def __init__(
        self,
        success: bool,
        message: str,
        exception,
        publication_id: int | None,
    ) -> None:

        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )

        self._publication_id = publication_id

    @property
    def publication_id(
        self,
    ) -> int | None:

        return self._publication_id

class PublicationSummaryRecord:
    """
    One persistent Publication summary.
    """

    def __init__(
        self,
        publication_id: int,
        production_profile_id: int,
        created_at: str,
        updated_at: str,
    ) -> None:

        self._publication_id = publication_id
        self._production_profile_id = production_profile_id
        self._created_at = created_at
        self._updated_at = updated_at

    @property
    def publication_id(
        self,
    ) -> int:

        return self._publication_id

    @property
    def production_profile_id(
        self,
    ) -> int:

        return self._production_profile_id

    @property
    def created_at(
        self,
    ) -> str:

        return self._created_at

    @property
    def updated_at(
        self,
    ) -> str:

        return self._updated_at


class ListPublicationsResult(
    OperationResult
):
    """
    List Publications Result.

    Contains the persistent Publications
    available in the current Project.
    """

    def __init__(
        self,
        success: bool,
        message: str,
        exception,
        publications: tuple[
            PublicationSummaryRecord,
            ...
        ],
    ) -> None:

        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )

        self._publications = publications

    @property
    def publications(
        self,
    ) -> tuple[
        PublicationSummaryRecord,
        ...
    ]:

        return self._publications

class SetPublicationContentResult(
    OperationResult
):
    """
    Result for setting one Publication
    content item.
    """

    def __init__(
        self,
        success: bool,
        message: str,
        exception,
        publication_content_id: int | None,
    ) -> None:

        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )

        self._publication_content_id = (
            publication_content_id
        )

    @property
    def publication_content_id(
        self,
    ) -> int | None:

        return self._publication_content_id

class PublicationContentRecord:
    """
    One persistent Publication Content record.
    """

    def __init__(
        self,
        publication_content_id: int,
        publication_id: int,
        content_type: str,
        content_text: str,
        created_at: str,
        updated_at: str,
    ) -> None:

        self._publication_content_id = publication_content_id
        self._publication_id = publication_id
        self._content_type = content_type
        self._content_text = content_text
        self._created_at = created_at
        self._updated_at = updated_at

    @property
    def publication_content_id(
        self,
    ) -> int:

        return self._publication_content_id

    @property
    def publication_id(
        self,
    ) -> int:

        return self._publication_id

    @property
    def content_type(
        self,
    ) -> str:

        return self._content_type

    @property
    def content_text(
        self,
    ) -> str:

        return self._content_text

    @property
    def created_at(
        self,
    ) -> str:

        return self._created_at

    @property
    def updated_at(
        self,
    ) -> str:

        return self._updated_at


class PublicationContentResult(
    OperationResult
):
    """
    Publication Content Result.

    Contains the complete authored content
    set for one Publication.
    """

    def __init__(
        self,
        success: bool,
        message: str,
        exception,
        publication_id: int | None,
        contents: tuple[PublicationContentRecord, ...],
    ) -> None:

        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )

        self._publication_id = publication_id
        self._contents = contents

    @property
    def publication_id(
        self,
    ) -> int | None:

        return self._publication_id

    @property
    def contents(
        self,
    ) -> tuple[PublicationContentRecord, ...]:

        return self._contents

class PublicationGraphDataResult(
    OperationResult
):
    """
    Publication Graph Data Result.

    Contains the normalized persistent data
    required to construct the Publication Graph.
    """

    def __init__(
        self,
        persons: tuple[
            PublicationPersonData,
            ...
        ],
        families: tuple[
            PublicationFamilyData,
            ...
        ],
        family_children: tuple[
            PublicationFamilyChildData,
            ...
        ],
    ) -> None:

        super().__init__(
            success=True
        )

        self.persons = persons
        self.families = families
        self.family_children = family_children

class ProductionProfileSummaryRecord:
    """
    Summary information for one installed
    Production Profile.
    """

    def __init__(
        self,
        production_profile_id: int,
        name: str,
        description: str | None,
        printer_name: str | None,
    ) -> None:

        self._production_profile_id = (
            production_profile_id
        )

        self._name = name
        self._description = description
        self._printer_name = printer_name

    @property
    def production_profile_id(
        self,
    ) -> int:

        return self._production_profile_id

    @property
    def name(
        self,
    ) -> str:

        return self._name

    @property
    def description(
        self,
    ) -> str | None:

        return self._description

    @property
    def printer_name(
        self,
    ) -> str | None:

        return self._printer_name

class ProductionFindingHistoryRecord:
    """Read-only snapshot of one persisted finding."""

    def __init__(
        self,
        production_finding_id: int,
        production_evaluation_id: int,
        requirement_code: str,
        evaluation_result: str,
        severity: str,
        is_blocking: bool,
        expected_condition: str | None,
        observed_condition: str | None,
        evidence_reference: str | None,
        evidence_provenance: str,
        page_or_location: str | None,
        message: str,
        created_at: str,
    ) -> None:
        self.production_finding_id = production_finding_id
        self.production_evaluation_id = production_evaluation_id
        self.requirement_code = requirement_code
        self.evaluation_result = evaluation_result
        self.severity = severity
        self.is_blocking = is_blocking
        self.expected_condition = expected_condition
        self.observed_condition = observed_condition
        self.evidence_reference = evidence_reference
        self.evidence_provenance = evidence_provenance
        self.page_or_location = page_or_location
        self.message = message
        self.created_at = created_at


class ProductionEvaluationHistoryRecord:
    """Read-only snapshot of one evaluation and its recorded findings."""

    def __init__(
        self,
        production_evaluation_id: int,
        production_artifact_id: int,
        evaluation_result: str,
        evaluator_name: str,
        evaluator_version: str,
        evaluated_at: str,
        requirements_reference: str,
        evidence_reference: str | None,
        findings: tuple[ProductionFindingHistoryRecord, ...],
    ) -> None:
        self.production_evaluation_id = production_evaluation_id
        self.production_artifact_id = production_artifact_id
        self.evaluation_result = evaluation_result
        self.evaluator_name = evaluator_name
        self.evaluator_version = evaluator_version
        self.evaluated_at = evaluated_at
        self.requirements_reference = requirements_reference
        self.evidence_reference = evidence_reference
        self.findings = tuple(findings)


class GetArtifactEvaluationHistoryResult(OperationResult):
    """Read-only evaluation history; success with empty evaluations means none exist."""

    def __init__(
        self,
        success: bool,
        production_artifact_id: int,
        evaluations: tuple[ProductionEvaluationHistoryRecord, ...] = (),
        message: str | None = None,
        exception: Exception | None = None,
    ) -> None:
        super().__init__(success=success, message=message, exception=exception)
        self._production_artifact_id = production_artifact_id
        self._evaluations = tuple(evaluations)

    @property
    def production_artifact_id(self) -> int:
        return self._production_artifact_id

    @property
    def evaluations(self) -> tuple[ProductionEvaluationHistoryRecord, ...]:
        return self._evaluations


class ProductionArtifactSummaryRecord:
    """Read-only metadata for one registered Production Artifact."""

    def __init__(
        self,
        production_artifact_id: int,
        publication_id: int,
        artifact_type: str,
        artifact_purpose: str,
        file_reference: str,
        filename: str,
        checksum: str,
        file_size_bytes: int,
        generated_at: str,
        renderer_name: str,
        renderer_version: str,
        generation_state_version: int,
    ) -> None:
        self.production_artifact_id = production_artifact_id
        self.publication_id = publication_id
        self.artifact_type = artifact_type
        self.artifact_purpose = artifact_purpose
        self.file_reference = file_reference
        self.filename = filename
        self.checksum = checksum
        self.file_size_bytes = file_size_bytes
        self.generated_at = generated_at
        self.renderer_name = renderer_name
        self.renderer_version = renderer_version
        self.generation_state_version = generation_state_version


class GetProductionArtifactResult(OperationResult):
    """Result of looking up a single registered Production Artifact."""

    def __init__(
        self,
        success: bool,
        artifact: ProductionArtifactSummaryRecord | None = None,
        message: str | None = None,
        exception: Exception | None = None,
    ) -> None:
        super().__init__(success=success, message=message, exception=exception)
        self._artifact = artifact

    @property
    def artifact(self) -> ProductionArtifactSummaryRecord | None:
        return self._artifact


class ListProductionArtifactsResult(OperationResult):
    """Result of listing registered Production Artifacts."""

    def __init__(
        self,
        success: bool,
        artifacts: tuple[ProductionArtifactSummaryRecord, ...] = (),
        message: str | None = None,
        exception: Exception | None = None,
    ) -> None:
        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )
        self._artifacts = artifacts

    @property
    def artifacts(self) -> tuple[ProductionArtifactSummaryRecord, ...]:
        return self._artifacts


class ListProductionProfilesResult(
    OperationResult
):
    """
    Result containing installed
    Production Profiles.
    """

    def __init__(
        self,
        success: bool,
        message: str,
        exception,
        profiles: tuple[
            ProductionProfileSummaryRecord,
            ...
        ],
    ) -> None:

        super().__init__(
            success=success,
            message=message,
            exception=exception,
        )

        self._profiles = profiles

    @property
    def profiles(
        self,
    ) -> tuple[
        ProductionProfileSummaryRecord,
        ...
    ]:

        return self._profiles

class ProductionProfileResult(
    OperationResult
):
    """
    Production Profile Result.

    Represents one installed Production Profile
    and its complete persistent value set.
    """

    def __init__(
        self,
        production_profile_id: int,
        name: str,
        description: str | None,
        printer_name: str | None,
        created_at: datetime,
        updated_at: datetime,
        values: tuple[
            ProductionProfileValue,
            ...
        ],
    ) -> None:

        super().__init__(
            success=True
        )

        self.production_profile_id = production_profile_id
        self.name = name
        self.description = description
        self.printer_name = printer_name
        self.created_at = created_at
        self.updated_at = updated_at
        self.values = values

class CurrentThemeResult(
    OperationResult
):
    """
    Current Theme Result.

    Represents the complete persistent
    Theme configuration returned by the
    Database Subsystem.
    """

    def __init__(
        self,
        properties: tuple[ThemePropertyValue, ...],
    ) -> None:

        super().__init__(
            success=True
        )

        self._properties = properties

    @property
    def properties(
        self,
    ) -> tuple[ThemePropertyValue, ...]:

        return self._properties
