#!/usr/bin/env python3

"""
Production Profile By ID Contract Verification.
"""

from familybook.db.contracts import (
    GetProductionProfileByIdRequest,
)


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


print(
    "=" * 70
)

print(
    "PRODUCTION PROFILE BY ID CONTRACT VERIFICATION"
)

print(
    "=" * 70
)


request = GetProductionProfileByIdRequest(
    production_profile_id=7,
)

assert request.production_profile_id == 7

pass_check(
    "GetProductionProfileByIdRequest"
)


print()

print(
    "=" * 70
)

print(
    "[PASS] Production Profile By ID contract verification complete."
)

print(
    "=" * 70
)