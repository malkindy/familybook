#!/usr/bin/env python3

"""
Publication Configuration Persistence Contract Verification.
"""

from familybook.db.contracts import (
    GetPublicationConfigurationRequest,
    PublicationConfigurationResult,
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
    "PUBLICATION CONFIGURATION CONTRACT VERIFICATION"
)

print(
    "=" * 70
)


request = GetPublicationConfigurationRequest(
    publication_id=12,
)

assert request.publication_id == 12

pass_check(
    "GetPublicationConfigurationRequest"
)


result = PublicationConfigurationResult(
    success=True,
    message="Publication configuration retrieved.",
    exception=None,
    publication_id=12,
    production_profile_id=4,
    created_at="2026-09-05T08:00:00+00:00",
    updated_at="2026-09-05T09:00:00+00:00",
)

assert result.success is True
assert result.publication_id == 12
assert result.production_profile_id == 4
assert result.created_at == "2026-09-05T08:00:00+00:00"
assert result.updated_at == "2026-09-05T09:00:00+00:00"

pass_check(
    "PublicationConfigurationResult"
)


print()

print(
    "=" * 70
)

print(
    "[PASS] Publication Configuration contract verification complete."
)

print(
    "=" * 70
)