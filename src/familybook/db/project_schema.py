"""
Family Book Database Subsystem

Project Schema Component

Implements the Family Book database schema management.
"""

from pathlib import Path
import sqlite3

from familybook.db.exceptions import (
    InvalidProjectError,
    ProjectSchemaNotFoundError,
)


#
# Application Architecture
#

APPLICATION_ROOT = Path(__file__).resolve().parents[3]

SCHEMA_DIRECTORY = (
    APPLICATION_ROOT
    / "resources"
    / "database"
)

SCHEMA_FILENAME = "schema.sql"

PROJECT_SCHEMA_TABLES = {
    "person",
    "family",
    "family_child",
    "import",
    "production_profile",
    "publication",
    "publication_content",
    "theme_property",
    "production_profile_value",
    "production_artifact",
    "production_evaluation",
    "production_finding",
    "production_preflight_run",
    "production_preflight_finding",
    "production_authorization",
    "production_artifact_event",
}


def get_project_schema_path() -> Path:
    """
    Return the full path of the
    Family Book schema file.
    """

    return SCHEMA_DIRECTORY / SCHEMA_FILENAME


def install_project_schema(
    connection: sqlite3.Connection
) -> None:
    """
    Install the Family Book database schema.
    """

    schema_path = get_project_schema_path()

    if not schema_path.exists():

        raise ProjectSchemaNotFoundError()

    with open(
        schema_path,
        "r",
        encoding="utf-8"
    ) as schema_file:

        schema = schema_file.read()

    connection.executescript(
        schema
    )

    connection.commit()


def verify_project_schema(
    connection: sqlite3.Connection
) -> None:
    """
    Verify that the connected database conforms
    to the Family Book physical schema.

    Raises
    ------
    InvalidProjectError
        If the database schema is invalid.
    """

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        """
    )

    database_tables = {

        row[0]

        for row in cursor.fetchall()

        if not row[0].startswith(
            "sqlite_"
        )
    }

    if database_tables != PROJECT_SCHEMA_TABLES:

        raise InvalidProjectError()

def upgrade_preflight_finding_schema(
    connection: sqlite3.Connection,
) -> bool:
    """Add the M05 finding table to a verified legacy project.

    Returns True if upgraded, False if already current. Never modifies
    a database with an unexpected table inventory. Caller controls backup.
    """
    cursor = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table'"
    )
    tables = {row[0] for row in cursor if not row[0].startswith("sqlite_")}
    legacy_tables = PROJECT_SCHEMA_TABLES - {"production_preflight_finding"}
    if tables == PROJECT_SCHEMA_TABLES:
        verify_project_schema(connection)
        return False
    if tables != legacy_tables:
        raise InvalidProjectError()

    schema = get_project_schema_path().read_text(encoding="utf-8")
    marker = "CREATE TABLE production_preflight_finding ("
    start = schema.find(marker)
    if start < 0:
        raise ProjectSchemaNotFoundError()
    end = schema.find(";", start)
    if end < 0:
        raise ProjectSchemaNotFoundError()
    statement = schema[start:end + 1]
    # One DDL statement, committed atomically by SQLite.
    with connection:
        connection.execute(statement)
    verify_project_schema(connection)
    return True
