"""FB-M04-06B4A: bounded recognition of Prince 16.2 printer marks.

Only the controlled, untransformed Prince drawing grammar is recognized.
Unrecognized graphics never become proof of absence or complete coverage.
"""
from __future__ import annotations

from hashlib import sha256
from math import isfinite
from pathlib import Path

from familybook.production.printer_marks import PrinterMarkObservation, PrinterMarksEvidence


def inspect_printer_marks(pdf_path: str | Path) -> PrinterMarksEvidence:
    import pikepdf

    path = Path(pdf_path)
    digest = sha256(path.read_bytes()).hexdigest()
    observations = []
    inspected = []
    unsupported = []
    try:
        with pikepdf.Pdf.open(path) as pdf:
            for number, page in enumerate(pdf.pages, 1):
                try:
                    ops = list(pikepdf.parse_content_stream(page))
                    operators = [str(item.operator) for item in ops]
                    # This probe-specific grammar has no forms, transforms,
                    # graphics-state stacks, clipping, or other stroked artwork.
                    allowed = {"BT", "ET", "Tf", "Td", "Tj", "TJ", "m", "l", "c", "S", "w"}
                    if set(operators) - allowed or operators.count("S") > 2:
                        raise ValueError("unsupported content stream operations")
                    strokes = []
                    current = []
                    for item in ops:
                        op = str(item.operator)
                        if op in {"m", "l", "c"}:
                            current.append((op, tuple(float(v) for v in item.operands)))
                        elif op == "S":
                            strokes.append(current)
                            current = []
                    if current:
                        raise ValueError("unfinished drawing path")
                    media = tuple(float(v) for v in page.mediabox)
                    cropbox = tuple(float(v) for v in page.cropbox)
                    trim = tuple(float(v) for v in page.obj.get("/TrimBox", cropbox))
                    bleed = tuple(float(v) for v in page.obj.get("/BleedBox", cropbox))
                    if not all(_valid_box(box) for box in (media, cropbox, trim, bleed)):
                        raise ValueError("invalid page boxes")
                    if not all(_contains(outer, inner) for outer, inner in
                               ((media, cropbox), (cropbox, bleed), (bleed, trim))):
                        raise ValueError("inconsistent page boxes")
                    crop = registration = False
                    for stroke in strokes:
                        if any(not all(isfinite(v) for v in coords) or
                               any(not (media[i % 2] <= v <= media[i % 2 + 2])
                                   for i, v in enumerate(coords)) for _, coords in stroke):
                            raise ValueError("mark geometry outside media box")
                        if not crop and _crop_geometry(stroke, trim, bleed):
                            crop = True
                        elif not registration and _registration_geometry(stroke, trim, media, bleed):
                            registration = True
                        else:
                            raise ValueError("unrecognized stroked geometry")
                    # A stroke width other than the controlled Prince probe's
                    # 0.1 pt is not recognized, even with matching coordinates.
                    widths = [tuple(float(v) for v in item.operands)
                              for item in ops if str(item.operator) == "w"]
                    if strokes and (len(widths) != 1 or len(widths[0]) != 1
                                    or not _near(widths[0][0], 0.1, 0.001)):
                        raise ValueError("unrecognized printer-mark stroke width")
                    # No strokes is recognized only for the bounded text-only
                    # probe grammar; never infer absence from unrelated art.
                    for kind, present in (("CROP", crop), ("REGISTRATION", registration)):
                        observations.append(PrinterMarkObservation(
                            page_number=number, kind=kind, present=present,
                            configuration_verified=True if present else None,
                            inspection_complete=True,
                            details="Prince 16.2 controlled vector-geometry probe",
                        ))
                    inspected.append(number)
                except (ValueError, KeyError, TypeError, AttributeError, pikepdf.PdfError) as exc:
                    unsupported.append(f"page {number}: {exc}")
    except (OSError, pikepdf.PdfError) as exc:
        unsupported.append(f"PDF cannot be inspected: {exc}")
    complete = not unsupported and bool(inspected)
    return PrinterMarksEvidence(
        artifact_sha256=digest,
        observations=tuple(observations),
        inspected_pages=tuple(inspected),
        artifact_coverage_complete=complete,
        inspection_supported=complete,
        unsupported_configurations=tuple(unsupported),
        inspector_name="Prince 16.2 controlled geometry probe",
    )


def _near(a, b, tolerance=0.06):
    return abs(a - b) <= tolerance


def _valid_box(box):
    return (len(box) == 4 and all(isfinite(v) for v in box)
            and box[0] < box[2] and box[1] < box[3])


def _contains(outer, inner):
    return all(outer[i] <= inner[i] for i in (0, 1)) and all(
        outer[i] >= inner[i] for i in (2, 3))


def _crop_geometry(path, trim, bleed):
    if len(path) != 16 or [op for op, _ in path] != ["m", "l"] * 8:
        return False
    if any(len(coords) != 2 for _, coords in path):
        return False
    x0, y0, x1, y1 = trim
    bx0, by0, bx1, by1 = bleed
    expected = [
        ((x0, by1 + 24), (x0, by1)),
        ((bx0 - 24, y1), (bx0, y1)),
        ((x1, by1 + 24), (x1, by1)),
        ((bx1 + 24, y1), (bx1, y1)),
        ((x0, by0), (x0, by0 - 24)),
        ((bx0 - 24, y0), (bx0, y0)),
        ((x1, by0), (x1, by0 - 24)),
        ((bx1 + 24, y0), (bx1, y0)),
    ]
    for i, (start, end) in enumerate(expected):
        if not all(_near(a,b) for a,b in zip(path[i*2][1],start)):
            return False
        if not all(_near(a,b) for a,b in zip(path[i*2+1][1],end)):
            return False
    return True


def _registration_geometry(path, trim, media, bleed=None):
    # Four crosshair/circle motifs, each two lines and four cubic arcs.
    if len(path) != 36:
        return False
    expected_ops = ["m", "l", "m", "l", "m", "c", "c", "c", "c"] * 4
    if [op for op,_ in path] != expected_ops:
        return False
    x0,y0,x1,y1 = trim
    # Legacy three-argument callers use the original 3 mm probe.
    bx0, by0, bx1, by1 = bleed if bleed is not None else (
        x0-8.504, y0-8.504, x1+8.504, y1+8.504)
    if any(len(coords) != (6 if op == "c" else 2) for op, coords in path):
        return False
    centers = [((bx0+bx1)/2, by1+12), ((bx0+bx1)/2,by0-12),
               (bx0-12,(by0+by1)/2), (bx1+12,(by0+by1)/2)]
    for i,(cx,cy) in enumerate(centers):
        motif=path[i*9:(i+1)*9]
        lines=[(motif[0][1],motif[1][1]),(motif[2][1],motif[3][1])]
        expected = [((cx-30,cy),(cx+30,cy)),((cx,cy+12),(cx,cy-12))] if i<2 else [((cx,cy+30),(cx,cy-30)),((cx-12,cy),(cx+12,cy))]
        if not all(all(_near(a,b) for a,b in zip(actual,desired)) for pair,expect in zip(lines,expected) for actual,desired in zip(pair,expect)):
            return False
        if not all(_near(a,b) for a,b in zip(motif[4][1],(cx+6,cy))):
            return False
        # Validate every control point and endpoint of the four cubic
        # segments, not merely the circle's starting point.
        k = 3.312
        arcs = [
            ((cx+6,cy+k),(cx+k,cy+6),(cx,cy+6)),
            ((cx-k,cy+6),(cx-6,cy+k),(cx-6,cy)),
            ((cx-6,cy-k),(cx-k,cy-6),(cx,cy-6)),
            ((cx+k,cy-6),(cx+6,cy-k),(cx+6,cy)),
        ]
        for instruction, arc in zip(motif[5:9], arcs):
            expected_values = tuple(value for point in arc for value in point)
            if len(instruction[1]) != 6 or not all(
                _near(actual, expected) for actual, expected
                in zip(instruction[1], expected_values)
            ):
                return False
    return True
