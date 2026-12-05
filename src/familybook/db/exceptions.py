"""
Family Book Database Subsystem

Exception hierarchy for the Database Subsystem.
"""


class FamilyBookError(Exception):
    """
    Base exception for all Family Book errors.
    """

    pass


class DatabaseSubsystemError(FamilyBookError):
    """
    Base exception for all Database Subsystem errors.
    """

    pass

#
# Database Subsystem
#

class DatabaseSubsystemError(Exception):
    """
    Base exception for all Database Subsystem errors.
    """

    pass


#
# Project Component
#

class ProjectError(DatabaseSubsystemError):
    """
    Base exception for all Project Component errors.
    """

    pass


class ProjectAlreadyExistsError(ProjectError):
    """
    Raised when attempting to create a project
    that already exists.
    """

    pass


class ProjectNotFoundError(ProjectError):
    """
    Raised when the requested project
    cannot be found.
    """

    pass


class ProjectAlreadyOpenError(ProjectError):
    """
    Raised when attempting to create or open
    a project while another project session
    is already active.
    """

    pass


class NoProjectOpenError(ProjectError):
    """
    Raised when no project is currently open.
    """

    pass


class InvalidProjectError(ProjectError):
    """
    Raised when the project is not a valid
    Family Book project.
    """

    pass


class ProjectCreationError(ProjectError):
    """
    Raised when a project cannot be created.
    """

    pass


class InvalidProjectNameError(ProjectError):
    """
    Raised when a project name violates the
    Family Book naming standard.
    """

    pass


#
# Persistence Component
#

class PersistenceError(DatabaseSubsystemError):
    """
    Base exception for all Persistence Component errors.
    """

    pass


class PersistenceConnectionAlreadyOpenError(PersistenceError):
    """
    Raised when attempting to open a database
    connection while another connection is
    already active.
    """

    pass


#
# Operations Component
#

class OperationsError(DatabaseSubsystemError):
    """
    Base exception for all Operations Component errors.
    """

    pass


#
# Project Schema Component
#

class ProjectSchemaError(DatabaseSubsystemError):
    """
    Base exception for all Project Schema Component errors.
    """

    pass


class ProjectSchemaNotFoundError(ProjectSchemaError):
    """
    Raised when the Family Book schema file
    cannot be found.
    """

    pass

class InvalidPersistenceRequestError(OperationsError):
    """
    Raised when an invalid persistence request
    is submitted to the Operations Component.
    """

    pass

class PersistenceConnectionNotOpenError(PersistenceError):
    """
    Raised when attempting to execute a persistence
    operation without an active database connection.
    """

    pass

class UnsupportedPersistenceRequestError(
    PersistenceError):
    """
    Raised when the Persistence Component
    receives a request type that it does
    not support.
    """

    pass
