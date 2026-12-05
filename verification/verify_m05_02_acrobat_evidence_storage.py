#!/usr/bin/env python3
"""FB-M05-02B1: controlled Acrobat evidence retention verification."""

import hashlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from familybook.production.acrobat_preflight_evidence_storage import (
    AcrobatPreflightEvidenceStorage,
)
from familybook.production.acrobat_preflight_report_parser import (
    AcrobatPreflightReportError,
)


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python verification/verify_m05_02_acrobat_evidence_storage.py PASS_REPORT.pdf FAIL_REPORT.pdf")
    inputs = [Path(value).resolve(strict=True) for value in sys.argv[1:]]
    with TemporaryDirectory() as directory:
        project = Path(directory)
        storage = AcrobatPreflightEvidenceStorage(project)
        records = [storage.retain(path) for path in inputs]
        assert records[0].report.outcome == "PASS"
        assert records[1].report.outcome == "FAIL"
        assert len(records[1].report.findings) == 5
        for source, record in zip(inputs, records):
            retained = project / record.file_reference
            assert retained.is_file()
            assert retained.read_bytes() == source.read_bytes()
            assert record.checksum == hashlib.sha256(source.read_bytes()).hexdigest()
            assert record.file_size_bytes == source.stat().st_size
            assert record.file_reference.startswith("production/preflight/")
        duplicate = storage.retain(inputs[0])
        assert duplicate.file_reference != records[0].file_reference
        bad = project / "invalid.pdf"
        bad.write_bytes(b"%PDF-invalid")
        before = set((project / "production" / "preflight").iterdir())
        try:
            storage.retain(bad)
        except AcrobatPreflightReportError:
            pass
        else:
            raise AssertionError("Invalid Acrobat report was accepted")
        assert set((project / "production" / "preflight").iterdir()) == before
    print("[PASS] Acrobat evidence retention, checksums, unique names, and rejection")


if __name__ == "__main__":
    main()
