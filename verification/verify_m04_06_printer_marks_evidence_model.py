#!/usr/bin/env python3
"""FB-M04-06B1: conservative printer-mark evidence model verification."""
from familybook.production.printer_marks import (
    PrinterMarkRequirement, PrinterMarkObservation, PrinterMarksEvidence,
)


def main():
    required = PrinterMarkRequirement("CROP", "REQUIRED")
    assert required.requirement == "REQUIRED"
    unknown = PrinterMarkObservation(page_number=1, kind="CROP")
    assert unknown.present is None
    assert unknown.configuration_verified is None
    assert unknown.inspection_complete is False
    evidence = PrinterMarksEvidence(artifact_sha256="a" * 64, observations=(unknown,))
    assert evidence.inspection_supported is False
    assert evidence.artifact_coverage_complete is False
    assert evidence.inspected_pages == ()
    observed = PrinterMarkObservation(1, "REGISTRATION", True, False, True)
    assert observed.present is True and observed.configuration_verified is False
    unsupported = PrinterMarksEvidence("b" * 64, unsupported_configurations=("CUSTOM_BAR",))
    assert unsupported.unsupported_configurations == ("CUSTOM_BAR",)
    print("[PASS] M04-06B1 printer marks evidence model and conservative defaults")


if __name__ == "__main__":
    main()
