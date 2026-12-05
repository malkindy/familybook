"""
Persistence Component Verification
"""

from datetime import datetime
from pathlib import Path

from familybook.db.contracts import (
    PersistenceRequest,
    ImportGedcomRequest,
    RegisterImportRequest,
    RegisterPersonRequest,
)

from familybook.db.exceptions import (
    InvalidPersistenceRequestError,
    PersistenceConnectionNotOpenError,
)

from familybook.db.persistence import (
    Persistence,
)


DATABASE = Path(
    "verification-persistence.db"
)


def verify_connection_required() -> None:
    """
    Verify that execute() requires an
    active database connection.
    """

    print(
        "Verifying connection requirement..."
    )

    persistence = Persistence()

    try:

        persistence.execute(
            PersistenceRequest()
        )

    except PersistenceConnectionNotOpenError:

        print(
            "✓ Connection required"
        )

    else:

        raise RuntimeError(
            "Expected PersistenceConnectionNotOpenError"
        )

    print()


def verify_unknown_request() -> None:
    """
    Verify rejection of an unsupported
    persistence request.
    """

    print(
        "Verifying unknown request..."
    )

    persistence = Persistence()

    if DATABASE.exists():

        DATABASE.unlink()

    persistence.connect(
        DATABASE
    )

    persistence.install_schema()

    try:

        persistence.execute(
            PersistenceRequest()
        )

    except InvalidPersistenceRequestError:

        print(
            "✓ Unknown request rejected"
        )

    else:

        raise RuntimeError(
            "Expected InvalidPersistenceRequestError"
        )

    finally:

        persistence.disconnect()

        if DATABASE.exists():

            DATABASE.unlink()

    print()


def verify_import_dispatch() -> None:
    """
    Verify Import GEDCOM dispatch.
    """

    print(
        "Verifying Import GEDCOM dispatch..."
    )

    persistence = Persistence()

    if DATABASE.exists():

        DATABASE.unlink()

    persistence.connect(
        DATABASE
    )

    persistence.install_schema()

    try:

        persistence.execute(
            ImportGedcomRequest(
                Path("family.ged")
            )
        )

    except NotImplementedError:

        print(
            "✓ Import GEDCOM dispatch verified"
        )

    else:

        raise RuntimeError(
            "Expected NotImplementedError"
        )

    finally:

        persistence.disconnect()

        if DATABASE.exists():

            DATABASE.unlink()

    print()


def verify_register_import_insert() -> None:
    """
    Verify Register Import insertion.
    """

    print(
        "Verifying Register Import insertion..."
    )

    persistence = Persistence()

    if DATABASE.exists():

        DATABASE.unlink()

    persistence.connect(
        DATABASE
    )

    persistence.install_schema()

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

    persistence.execute(
        request
    )

    cursor = persistence._connection.execute(
        """
        SELECT
            original_filename,
            source_hash,
            gedcom_version,
            character_encoding,
            source_application,
            imported_at,
            person_count,
            family_count,
            family_child_count
        FROM import
        """
    )

    row = cursor.fetchone()

    assert row is not None

    assert row[0] == "family.ged"
    assert row[1] == "0123456789abcdef"
    assert row[2] == "5.5.1"
    assert row[3] == "UTF-8"
    assert row[4] == "Gramps"
    assert row[5] == timestamp.isoformat()
    assert row[6] == 100
    assert row[7] == 40
    assert row[8] == 80

    print(
        "✓ Register Import insertion verified"
    )

    persistence.disconnect()

    if DATABASE.exists():

        DATABASE.unlink()

    print()

def verify_register_person_insert() -> None:
    """
    Verify Register Person insertion.
    """

    print(
        "Verifying Register Person insertion..."
    )

    persistence = Persistence()

    if DATABASE.exists():

        DATABASE.unlink()

    persistence.connect(
        DATABASE
    )

    persistence.install_schema()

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

    persistence.execute(
        request
    )

    cursor = persistence._connection.execute(
        """
        SELECT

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

        FROM person
        """
    )

    row = cursor.fetchone()

    assert row is not None

    assert row[0] == "@I1@"
    assert row[1] == "M"
    assert row[2] == "John"
    assert row[3] == "Smith"
    assert row[4] == "John /Smith/"

    assert row[5] == "EXACT"
    assert row[6] == "GREGORIAN"
    assert row[7] == 1900
    assert row[8] == 1
    assert row[9] == 15
    assert row[10] is None
    assert row[11] is None
    assert row[12] is None
    assert row[13] is None
    assert row[14] == "15 JAN 1900"

    assert row[15] == "EXACT"
    assert row[16] == "GREGORIAN"
    assert row[17] == 1980
    assert row[18] == 5
    assert row[19] == 10
    assert row[20] is None
    assert row[21] is None
    assert row[22] is None
    assert row[23] is None
    assert row[24] == "10 MAY 1980"

    assert row[25] == "P000001"

    print(
        "✓ Register Person insertion verified"
    )

    persistence.disconnect()

    if DATABASE.exists():

        DATABASE.unlink()

    print()

def main() -> None:

    print("--------------------------------")
    print("Persistence Component Verification")
    print("--------------------------------")

    verify_connection_required()

    verify_unknown_request()

    verify_import_dispatch()

    verify_register_import_insert()
    
    verify_register_person_insert()

    print("PASS")


if __name__ == "__main__":
    main()