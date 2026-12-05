"""
Persistence Contracts Verification
"""

from datetime import datetime
from pathlib import Path

from familybook.db.contracts import (
    PersistenceRequest,
    ImportGedcomRequest,
    RegisterImportRequest,
    RegisterPersonRequest,
    OperationResult,
)


def verify_success_result() -> None:
    """
    Verify a successful operation result.
    """

    print(
        "Creating successful operation result..."
    )

    result = OperationResult(
        success=True
    )

    assert result.success is True
    assert result.message is None
    assert result.exception is None

    print(
        "✓ Success result verified"
    )

    print()


def verify_failure_result() -> None:
    """
    Verify a failed operation result.
    """

    print(
        "Creating failed operation result..."
    )

    error = RuntimeError(
        "Verification error"
    )

    result = OperationResult(
        success=False,
        message="Operation failed.",
        exception=error,
    )

    assert result.success is False
    assert result.message == "Operation failed."
    assert result.exception is error

    print(
        "✓ Failure result verified"
    )

    print()


def verify_import_gedcom_request() -> None:
    """
    Verify the Import GEDCOM Request.
    """

    print(
        "Creating Import GEDCOM Request..."
    )

    gedcom_file = Path(
        "family.ged"
    )

    request = ImportGedcomRequest(
        gedcom_file
    )

    assert isinstance(
        request,
        PersistenceRequest
    )

    assert (
        request.gedcom_file
        == gedcom_file
    )

    print(
        "✓ Import GEDCOM request verified"
    )

    print()


def verify_register_import_request() -> None:
    """
    Verify the Register Import Request.
    """

    print(
        "Creating Register Import Request..."
    )

    timestamp = datetime.now()

    request = RegisterImportRequest(
        original_filename=Path(
            "family.ged"
        ),
        source_hash="0123456789abcdef",
        gedcom_version="5.5.1",
        character_encoding="UTF-8",
        source_application="Gramps",
        imported_at=timestamp,
        person_count=100,
        family_count=40,
        family_child_count=80,
    )

    assert isinstance(
        request,
        PersistenceRequest
    )

    assert (
        request.original_filename
        == Path("family.ged")
    )

    assert (
        request.source_hash
        == "0123456789abcdef"
    )

    assert (
        request.gedcom_version
        == "5.5.1"
    )

    assert (
        request.character_encoding
        == "UTF-8"
    )

    assert (
        request.source_application
        == "Gramps"
    )

    assert (
        request.imported_at
        == timestamp
    )

    assert (
        request.person_count
        == 100
    )

    assert (
        request.family_count
        == 40
    )

    assert (
        request.family_child_count
        == 80
    )

    print(
        "✓ Register Import request verified"
    )

    print()

def verify_register_person_request() -> None:
    """
    Verify the Register Person Request.
    """

    print(
        "Creating Register Person Request..."
    )

    request = RegisterPersonRequest(
        gedcom_id="@I1@",
        sex="M",
        given_name="John",
        surname="Smith",
        name_original="John /Smith/",
        birth_date_qualifier="EXACT",
        birth_calendar="GREGORIAN",
        birth_year=1900,
        birth_month=1,
        birth_day=15,
        birth_end_calendar=None,
        birth_end_year=None,
        birth_end_month=None,
        birth_end_day=None,
        birth_date_original="15 JAN 1900",
        death_date_qualifier="EXACT",
        death_calendar="GREGORIAN",
        death_year=1980,
        death_month=5,
        death_day=10,
        death_end_calendar=None,
        death_end_year=None,
        death_end_month=None,
        death_end_day=None,
        death_date_original="10 MAY 1980",
        publication_id="P000001",
    )

    assert isinstance(
        request,
        PersistenceRequest
    )

    assert (
        request.gedcom_id
        == "@I1@"
    )

    assert (
        request.sex
        == "M"
    )

    assert (
        request.given_name
        == "John"
    )

    assert (
        request.surname
        == "Smith"
    )

    assert (
        request.name_original
        == "John /Smith/"
    )

    assert (
        request.birth_date_qualifier
        == "EXACT"
    )

    assert (
        request.birth_calendar
        == "GREGORIAN"
    )

    assert (
        request.birth_year
        == 1900
    )

    assert (
        request.birth_month
        == 1
    )

    assert (
        request.birth_day
        == 15
    )

    assert (
        request.birth_end_calendar
        is None
    )

    assert (
        request.birth_end_year
        is None
    )

    assert (
        request.birth_end_month
        is None
    )

    assert (
        request.birth_end_day
        is None
    )

    assert (
        request.birth_date_original
        == "15 JAN 1900"
    )

    assert (
        request.death_date_qualifier
        == "EXACT"
    )

    assert (
        request.death_calendar
        == "GREGORIAN"
    )

    assert (
        request.death_year
        == 1980
    )

    assert (
        request.death_month
        == 5
    )

    assert (
        request.death_day
        == 10
    )

    assert (
        request.death_end_calendar
        is None
    )

    assert (
        request.death_end_year
        is None
    )

    assert (
        request.death_end_month
        is None
    )

    assert (
        request.death_end_day
        is None
    )

    assert (
        request.death_date_original
        == "10 MAY 1980"
    )

    assert (
        request.publication_id
        == "P000001"
    )

    print(
        "✓ Register Person request verified"
    )

    print()

def main() -> None:

    print("--------------------------------")
    print("Persistence Contracts Verification")
    print("--------------------------------")

    verify_success_result()

    verify_failure_result()

    verify_import_gedcom_request()

    verify_register_import_request()
    
    verify_register_person_request()

    print("PASS")


if __name__ == "__main__":
    main()