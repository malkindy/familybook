#!/usr/bin/env python3
"""Verify the shared printer marks configuration mapping."""
from familybook.production.printer_marks import resolve_printer_marks


def main():
    assert resolve_printer_marks(None) is None
    print("[PASS] Omitted property remains unconfigured")
    for value, css, crop, registration in (
        ("NONE", "none", "PROHIBITED", "PROHIBITED"),
        ("CROP_MARKS", "crop", "REQUIRED", "PROHIBITED"),
        ("REGISTRATION_MARKS", "cross", "PROHIBITED", "REQUIRED"),
        ("CROP_AND_REGISTRATION_MARKS", "crop cross", "REQUIRED", "REQUIRED"),
    ):
        result = resolve_printer_marks(value)
        assert result.css_value == css
        assert tuple((r.kind, r.requirement) for r in result.requirements) == (
            ("CROP", crop), ("REGISTRATION", registration),
        )
        print(f"[PASS] {value}: {css}, {crop}, {registration}")
    for value in ("", "COLOR_BAR", "invalid", True, 1, []):
        try:
            resolve_printer_marks(value)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Invalid value accepted: {value!r}")
    print("[PASS] Unsupported explicit values rejected")
    print("[PASS] PD-06E5-E5A shared printer marks configuration")


if __name__ == "__main__":
    main()
