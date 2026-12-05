"""Inspect PDF/X output intent evidence without asserting ICC validity."""
from dataclasses import dataclass
import hashlib
import pikepdf
from familybook.production.pdf_icc_profile import validate_icc_profile


@dataclass(frozen=True)
class OutputIntentInspection:
    count: int = 0
    pdfx_count: int = 0
    identifier: str | None = None
    info: str | None = None
    embedded_icc: bool = False
    size: int | None = None
    sha256: str | None = None
    issues: tuple[str, ...] = ()
    icc_validation_issues: tuple[str, ...] | None = None


def inspect_output_intents(root):
    issues = []
    count = 0
    candidates = []
    values = {}
    try:
        intents = root.get('/OutputIntents')
        if intents is None:
            if '/OutputIntents' in root:
                issues.append('Null OutputIntents')
        elif not isinstance(intents, pikepdf.Array):
            issues.append('OutputIntents is not an array')
        else:
            count = len(intents)
            for index, intent in enumerate(intents):
                if not isinstance(intent, pikepdf.Dictionary):
                    issues.append(f'Output intent {index + 1} is not a dictionary')
                    continue
                subtype = intent.get('/S')
                if not isinstance(subtype, pikepdf.Name):
                    issues.append(f'Output intent {index + 1} has invalid subtype')
                elif str(subtype) == '/GTS_PDFX':
                    candidates.append(intent)
        if len(candidates) > 1:
            issues.append('Multiple PDF/X output intents')
        elif len(candidates) == 1:
            intent = candidates[0]
            for key, field in (('/OutputConditionIdentifier', 'identifier'), ('/Info', 'info')):
                value = intent.get(key)
                if isinstance(value, pikepdf.String) and str(value).strip():
                    values[field] = str(value)
                elif key in intent or field == 'identifier':
                    issues.append(f'Missing or invalid {key}')
            profile = intent.get('/DestOutputProfile')
            if isinstance(profile, pikepdf.Stream):
                values['embedded_icc'] = True
                data = profile.read_bytes()
                values['size'] = len(data)
                values['sha256'] = hashlib.sha256(data).hexdigest()
                values['icc_validation_issues'] = validate_icc_profile(data, profile.get('/N'))
            elif '/DestOutputProfile' in intent:
                issues.append('Invalid DestOutputProfile stream')
    except Exception as exc:
        issues.append(f'Output intent inspection failed: {type(exc).__name__}')
    return OutputIntentInspection(count=count, pdfx_count=len(candidates), issues=tuple(issues), **values)
