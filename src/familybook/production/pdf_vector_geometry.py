"""Bounded path geometry evidence, not proof of visible painting."""
from math import isfinite


class VectorPath:
    def __init__(self):
        self.parts = []
        self.uncertain = False
        self.clipping = False
        self.ctm = None

    def add(self, op, args, ctm):
        if op == 'h':
            self.uncertain = True
            return
        try:
            values = tuple(float(v) for v in args)
            if len(values) != {'m': 2, 'l': 2, 're': 4}[op]:
                raise ValueError('Invalid path operands')
            if not all(map(isfinite, values)):
                raise ValueError('Nonfinite path operands')
            a, b, c, d, _, _ = ctm
            det = a*d-b*c
            if not isfinite(det) or det == 0:
                raise ValueError('Unresolved path transformation')
            if self.ctm is not None and self.ctm != ctm:
                self.uncertain = True
            self.ctm = ctm
            self.parts.append((op, values))
        except (KeyError, ValueError, TypeError, OverflowError):
            self.uncertain = True

    def assess(self, channel):
        if self.uncertain or self.clipping:
            return None
        ops = [op for op, _ in self.parts]
        if not ops or ops == ['m']:
            return False
        if ops == ['re']:
            _, _, w, h = self.parts[0][1]
            if channel == 'fill':
                return w != 0 and h != 0
            return True if w != 0 and h != 0 else None
        if ops == ['m', 'l']:
            if channel == 'fill':
                return False
            return True if self.parts[0][1] != self.parts[1][1] else None
        return None
