#!/usr/bin/env python3

"""
Publisher Service Publication List Verification.

Verifies that PublisherService obtains the
Publication list through the Project boundary.
"""

from familybook.application.publisher.publisher_service import (
    PublisherService,
)


class FakeProject:

    def __init__(
        self,
    ) -> None:

        self.called = False

    def list_publications(
        self,
    ):

        self.called = True

        return "publication-list"


project = FakeProject()

service = PublisherService(
    project=project
)

result = service.list_publications()

assert project.called is True

assert result == "publication-list"

print(
    "[PASS] PublisherService obtains Publication list through Project"
)