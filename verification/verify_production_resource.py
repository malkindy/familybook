#!/usr/bin/env python3

"""
Controlled Production Profile Resource Verification.

Verifies that the repository-controlled Production
Profile Definition can be loaded and resolved through
the Production Profile Loader.
"""

from pathlib import Path

from familybook.production.loader import (
    ProductionProfileLoader,
)


PROJECT_ROOT = Path(
    __file__
).resolve().parent.parent

PROFILE_FILE = (
    PROJECT_ROOT
    / "resources"
    / "production"
    / "testing.yaml"
)


def pass_check(
    label: str,
) -> None:

    print(
        f"[PASS] {label}"
    )


loader = ProductionProfileLoader()

profile = loader.load_definition(
    PROFILE_FILE
)

assert profile.name == "Testing Production Profile"
assert profile.printer_name == "Testing Printer"
assert len(profile.properties) == 10

pass_check(
    "Controlled Production Profile loaded"
)


properties = {
    item.code: item
    for item in profile.properties
}

assert properties[
    "PDF_STANDARD"
].value == "PDF/X-4"

assert properties[
    "FINISHED_WIDTH"
].value == 297.0

assert properties[
    "MIXED_ORIENTATION_ALLOWED"
].value is True

assert properties[
    "MINIMUM_IMAGE_DPI"
].value == 300

assert properties[
    "HUMAN_APPROVAL_REQUIRED"
].value is False

pass_check(
    "Controlled Production properties resolved"
)


assert properties[
    "PDF_STANDARD"
].data_type == "ENUM"

assert properties[
    "FINISHED_WIDTH"
].data_type == "DECIMAL"

assert properties[
    "MIXED_ORIENTATION_ALLOWED"
].data_type == "BOOLEAN"

assert properties[
    "MINIMUM_IMAGE_DPI"
].data_type == "INTEGER"

pass_check(
    "Multiple Production property types verified"
)


print(
    "[PASS] Controlled Production Profile Resource verification complete."
)