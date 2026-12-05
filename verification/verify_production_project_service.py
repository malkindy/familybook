#!/usr/bin/env python3

"""
Production Project Service Verification.

Verifies that ProjectService correctly exposes
Production Profile loading and retrieval through
the Project boundary.
"""

from pathlib import Path

from familybook.application.project.project_service import (
    ProjectService,
)


class FakeProject:

    def __init__(self):

        self.opened_project = None
        self.closed = False
        self.loaded_profile_file = None
        self.requested_profile_name = None

    def open_project(
        self,
        project_name: str,
    ) -> None:

        self.opened_project = project_name

    def close_project(
        self,
    ) -> None:

        self.closed = True

    def load_production_profile(
        self,
        profile_file: Path,
    ) -> None:

        self.loaded_profile_file = profile_file

    def get_production_profile(
        self,
        name: str,
    ):

        self.requested_profile_name = name

        return {
            "name": name,
        }


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


# ==========================================================
# Load Production Profile
# ==========================================================

fake_project = FakeProject()

service = ProjectService(
    project=fake_project,
)

profile_file = Path(
    "example-production-profile.yaml"
)

service.load_production_profile(
    "demo",
    profile_file,
)

assert fake_project.opened_project == "demo"
assert fake_project.loaded_profile_file == profile_file
assert fake_project.closed is True

pass_check(
    "Production Profile loading exposed through ProjectService"
)


# ==========================================================
# Retrieve Production Profile
# ==========================================================

fake_project = FakeProject()

service = ProjectService(
    project=fake_project,
)

result = service.get_production_profile(
    "demo",
    "Press Profile",
)

assert fake_project.opened_project == "demo"
assert fake_project.requested_profile_name == "Press Profile"
assert fake_project.closed is True
assert result["name"] == "Press Profile"

pass_check(
    "Production Profile retrieval exposed through ProjectService"
)


print(
    "[PASS] Production Project Service verification complete."
)