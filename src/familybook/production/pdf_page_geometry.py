from math import isfinite


def valid_box(box):
    try:
        return (len(box) == 4 and all(isfinite(v) for v in box)
                and box[0] < box[2] and box[1] < box[3])
    except (TypeError, ValueError, OverflowError):
        return False


def normalize_box(raw, unit, rotation):
    """Return physical points in displayed page orientation, or None."""
    try:
        if not isfinite(unit) or not 0 < unit <= 75000 or rotation % 90:
            return None
        box = tuple(float(v) * unit for v in raw)
        if not valid_box(box):
            return None
        x0, y0, x1, y1 = box
        return {0: box, 90: (y0, -x1, y1, -x0),
                180: (-x1, -y1, -x0, -y0),
                270: (-y1, x0, -y0, x1)}[rotation % 360]
    except (TypeError, ValueError, OverflowError, KeyError):
        return None
