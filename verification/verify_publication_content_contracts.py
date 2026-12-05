#!/usr/bin/env python3

"""
Publication Content Persistence Contract Verification.
"""

from familybook.db.contracts import (
    GetPublicationContentRequest,
    PublicationContentRecord,
    PublicationContentResult,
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
    "PUBLICATION CONTENT CONTRACT VERIFICATION"
)

print(
    "=" * 70
)


request = GetPublicationContentRequest(
    publication_id=12,
)

assert request.publication_id == 12

pass_check(
    "GetPublicationContentRequest"
)


record = PublicationContentRecord(
    publication_content_id=7,
    publication_id=12,
    content_type="TITLE",
    content_text="Family Book",
    created_at="2026-09-05T08:00:00+00:00",
    updated_at="2026-09-05T09:00:00+00:00",
)

assert record.publication_content_id == 7
assert record.publication_id == 12
assert record.content_type == "TITLE"
assert record.content_text == "Family Book"

pass_check(
    "PublicationContentRecord"
)


result = PublicationContentResult(
    success=True,
    message="Publication content retrieved.",
    exception=None,
    publication_id=12,
    contents=(
        record,
    ),
)

assert result.success is True
assert result.publication_id == 12
assert len(result.contents) == 1
assert result.contents[0].content_type == "TITLE"

pass_check(
    "PublicationContentResult"
)


print()

print(
    "=" * 70
)

print(
    "[PASS] Publication Content contract verification complete."
)

print(
    "=" * 70
)