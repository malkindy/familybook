#!/usr/bin/env python3

"""
Publisher Service Input Verification.

Verifies that PublisherService obtains all
persistent publication inputs through Project.
"""

from familybook.application.publisher.publisher_service import (
    PublisherService,
)


class Configuration:

    production_profile_id = 7


class FakeProject:

    def __init__(
        self,
    ) -> None:

        self.calls = []

    def get_publication_configuration(
        self,
        publication_id: int,
    ):

        self.calls.append(
            (
                "configuration",
                publication_id,
            )
        )

        return Configuration()

    def get_publication_content(
        self,
        publication_id: int,
    ):

        self.calls.append(
            (
                "content",
                publication_id,
            )
        )

        return "publication-content"

    def get_production_profile_by_id(
        self,
        production_profile_id: int,
    ):

        self.calls.append(
            (
                "production",
                production_profile_id,
            )
        )

        return "production-profile"


project = FakeProject()

service = PublisherService(
    project=project
)

(
    configuration,
    content,
    production_profile,
) = service.get_publication_inputs(
    12
)

assert (
    configuration.production_profile_id
    == 7
)

assert content == "publication-content"

assert production_profile == (
    "production-profile"
)

assert project.calls == [
    (
        "configuration",
        12,
    ),
    (
        "content",
        12,
    ),
    (
        "production",
        7,
    ),
]

print(
    "[PASS] PublisherService obtains Publication configuration"
)

print(
    "[PASS] PublisherService obtains Publication content"
)

print(
    "[PASS] PublisherService resolves selected Production Profile"
)

print(
    "[PASS] PublisherService uses Project boundary only"
)