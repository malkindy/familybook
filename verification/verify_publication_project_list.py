#!/usr/bin/env python3

"""
Publication Project List Verification.

Verifies that Project exposes Publication
listing through the approved Project boundary.
"""

from familybook.db.contracts import (
    ListPublicationsRequest,
)

from familybook.db.project import (
    Project,
)


class FakeOperations:

    def execute(
        self,
        request,
    ):

        return request


project = Project()

project._operations = FakeOperations()

result = project.list_publications()

assert isinstance(
    result,
    ListPublicationsRequest,
)

print(
    "[PASS] Project exposes Publication listing"
)