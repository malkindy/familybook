"""Bounded text-show operand assessment, not glyph or visibility proof."""
from decimal import Decimal
from math import isfinite


def _string_length(value):
    if isinstance(value, (str, bytes)):
        return len(value)
    try:
        import pikepdf
    except ImportError:
        return None
    if isinstance(value, pikepdf.String):
        return len(bytes(value))
    return None


def text_has_codes(op, args):
    """False for valid empty shows, True for codes, None for unresolved input."""
    try:
        if op == 'TJ':
            if len(args) != 1:
                return None
            array = args[0]
            if not isinstance(array, (list, tuple)):
                import pikepdf
                if not isinstance(array, pikepdf.Array):
                    return None
            values = array
        elif op in ('Tj', "'", '"'):
            if len(args) != (3 if op == '"' else 1):
                return None
            if op == '"' and not all(_number(v) for v in args[:2]):
                return None
            length = _string_length(args[-1])
            return None if length is None else length > 0
        else:
            return None
        found = False
        for value in values:
            length = _string_length(value)
            if length is not None:
                found |= length > 0
            elif not _number(value):
                return None
        return found
    except (ImportError, TypeError, ValueError, OverflowError, RuntimeError):
        return None


def _number(value):
    return (not isinstance(value, bool)
            and isinstance(value, (int, float, Decimal))
            and isfinite(float(value)))
