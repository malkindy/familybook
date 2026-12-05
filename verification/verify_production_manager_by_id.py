#!/usr/bin/env python3

"""
Production Manager By ID Verification.
"""

from familybook.db.contracts import (
    GetProductionProfileByIdRequest,
)

from familybook.production.manager import (
    ProductionManager,
)


class FakeOperations:

    def __init__(
        self,
    ) -> None:

        self.request = None

    def execute(
        self,
        request,
    ):

        self.request = request

        return "production-profile-result"


operations = FakeOperations()

manager = ProductionManager(
    operations
)

result = manager.get_profile_by_id(
    7
)

assert isinstance(
    operations.request,
    GetProductionProfileByIdRequest,
)

assert (
    operations.request.production_profile_id
    == 7
)

assert result == "production-profile-result"

print(
    "[PASS] Production Manager retrieves profile by persistent ID"
)