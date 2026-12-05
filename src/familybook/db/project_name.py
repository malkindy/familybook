"""
Family Book Database Subsystem

Project Name Component

Implements the Family Book project naming standard.
"""

from familybook.db.exceptions import (
    InvalidProjectNameError,
)


#
# Project Name Standard
#

MIN_PROJECT_NAME_LENGTH = 3

MAX_PROJECT_NAME_LENGTH = 64

RESERVED_PROJECT_NAMES = {
    "con",
    "prn",
    "aux",
    "nul",
    "com1",
    "com2",
    "com3",
    "com4",
    "com5",
    "com6",
    "com7",
    "com8",
    "com9",
    "lpt1",
    "lpt2",
    "lpt3",
    "lpt4",
    "lpt5",
    "lpt6",
    "lpt7",
    "lpt8",
    "lpt9",
}


def validate_project_name(
    project_name: str
) -> None:
    """
    Validate a Family Book project name.

    Raises
    ------
    InvalidProjectNameError
        If the project name violates the
        Family Book naming standard.
    """

    if (
        len(project_name) < MIN_PROJECT_NAME_LENGTH
        or
        len(project_name) > MAX_PROJECT_NAME_LENGTH
    ):
        raise InvalidProjectNameError()

    if not project_name[0].islower():
        raise InvalidProjectNameError()

    if not project_name[0].isalpha():
        raise InvalidProjectNameError()

    if project_name.endswith("-"):
        raise InvalidProjectNameError()

    if "--" in project_name:
        raise InvalidProjectNameError()

    if project_name in RESERVED_PROJECT_NAMES:
        raise InvalidProjectNameError()

    for character in project_name:

        if (
            character.islower()
            or
            character.isdigit()
            or
            character == "-"
        ):
            continue

        raise InvalidProjectNameError()