#!/usr/bin/env python3
"""B4A controlled Prince 16.2 PDF inspection acceptance cases."""
import sys
import tempfile
import pikepdf
from familybook.production.printer_marks_inspector import _registration_geometry
from pathlib import Path
from familybook.production.printer_marks_inspector import inspect_printer_marks


def main():
    fixtures = [
        ("/tmp/fb-m04-06-no-marks.pdf", False, False),
        ("/tmp/fb-m04-06-crop-only.pdf", True, False),
        ("/tmp/fb-m04-06-marks.pdf", True, True),
    ]
    for filename, crop, registration in fixtures:
        if not Path(filename).exists():
            raise SystemExit(f"[MISSING] Controlled fixture: {filename}")
        evidence = inspect_printer_marks(filename)
        print(Path(filename).name, evidence.inspected_pages,
              evidence.unsupported_configurations)
        assert evidence.artifact_coverage_complete
        observed = {o.kind: o.present for o in evidence.observations}
        assert observed["CROP"] is crop, observed
        assert observed["REGISTRATION"] is registration, observed
        assert not any(o.kind == "COLOR_BAR" for o in evidence.observations)
    # Reject a corrupted registration arc even when the first point matches.
    with pikepdf.Pdf.open(fixtures[2][0]) as pdf:
        operations = list(pikepdf.parse_content_stream(pdf.pages[0]))
        paths, current = [], []
        for instruction in operations:
            op = str(instruction.operator)
            if op in {"m", "l", "c"}:
                current.append((op, tuple(float(v) for v in instruction.operands)))
            elif op == "S":
                paths.append(current)
                current = []
        trim = tuple(float(v) for v in pdf.pages[0].TrimBox)
        media = tuple(float(v) for v in pdf.pages[0].MediaBox)
        assert _registration_geometry(paths[1], trim, media)
        damaged = list(paths[1])
        op, coords = damaged[5]
        coords = list(coords)
        coords[0] += 2.0
        damaged[5] = (op, tuple(coords))
        assert not _registration_geometry(damaged, trim, media)
    print("[PASS] M04-06B4A controlled PDF printer marks inspection and arc rejection")


if __name__ == "__main__":
    main()
