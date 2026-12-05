#!/usr/bin/env python3

"""
Publication List Persistence Contract Verification.
"""

from familybook.db.contracts import (
    ListPublicationsRequest,
    PublicationSummaryRecord,
    ListPublicationsResult,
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
    "PUBLICATION LIST CONTRACT VERIFICATION"
)

print(
    "=" * 70
)


request = ListPublicationsRequest()

assert isinstance(
    request,
    ListPublicationsRequest,
)

pass_check(
    "ListPublicationsRequest"
)


record = PublicationSummaryRecord(
    publication_id=12,
    production_profile_id=7,
    created_at="2026-09-05T08:00:00+00:00",
    updated_at="2026-09-05T09:00:00+00:00",
)

assert record.publication_id == 12
assert record.production_profile_id == 7

pass_check(
    "PublicationSummaryRecord"
)


result = ListPublicationsResult(
    success=True,
    message="Publications retrieved.",
    exception=None,
    publications=(
        record,
    ),
)

assert result.success is True
assert len(result.publications) == 1
assert result.publications[0].publication_id == 12

pass_check(
    "ListPublicationsResult"
)


print()

print(
    "=" * 70
)

print(
    "[PASS] Publication List contract verification complete."
)

print(
    "=" * 70
)