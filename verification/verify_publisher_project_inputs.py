#!/usr/bin/env python3

"""
Publisher Project Input Boundary Verification.

Verifies that Project exposes the persistent
inputs required by Publisher without direct
Publisher access to Operations or Persistence.
"""


class FakeOperations:

    def execute(
        self,
        request,
    ):

        return request


class FakeProductionManager:

    def __init__(
        self,
        operations,
    ) -> None:

        self.operations = operations

    def get_profile_by_id(
        self,
        production_profile_id: int,
    ):

        return (
            "production-profile",
            production_profile_id,
        )


from familybook.db.project import (
    Project,
)

from familybook.db.contracts import (
    GetPublicationConfigurationRequest,
    GetPublicationContentRequest,
)


project = Project()

project._operations = FakeOperations()


configuration = (
    project.get_publication_configuration(
        12
    )
)

assert isinstance(
    configuration,
    GetPublicationConfigurationRequest,
)

assert configuration.publication_id == 12

print(
    "[PASS] Project exposes Publication configuration"
)


content = project.get_publication_content(
    12
)

assert isinstance(
    content,
    GetPublicationContentRequest,
)

assert content.publication_id == 12

print(
    "[PASS] Project exposes Publication content"
)