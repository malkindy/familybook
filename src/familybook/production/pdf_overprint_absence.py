"""Conservative inventory of explicit PDF overprint settings."""
from dataclasses import dataclass

import pikepdf


@dataclass(frozen=True)
class OverprintAbsenceResult:
    outcome: str
    issues: tuple[str, ...] = ()


def inspect_overprint_absence(pdf):
    """Inspect parsed objects, including unused resources; never infer painting."""
    seen = set()
    enabled = False
    issues = []
    try:
        pending = list(pdf.objects)
        pending.append(pdf.trailer)
        while pending:
            obj = pending.pop()
            if not isinstance(obj, (pikepdf.Dictionary, pikepdf.Stream,
                                    pikepdf.Array)):
                continue
            if obj.is_indirect:
                identity = obj.objgen
                if identity in seen:
                    continue
                seen.add(identity)
            if isinstance(obj, pikepdf.Array):
                pending.extend(obj)
                continue
            for key, value in obj.items():
                if key in ('/OP', '/op'):
                    if type(value) is not bool:
                        issues.append(f'Invalid overprint setting {key}')
                    elif value:
                        enabled = True
                pending.append(value)
        issues.extend(str(warning) for warning in pdf.get_warnings())
    except Exception as exc:
        issues.append(f'Overprint inventory incomplete: {exc}')
    return OverprintAbsenceResult(
        'PRESENT' if enabled else 'UNKNOWN' if issues else 'ABSENT',
        tuple(issues),
    )
