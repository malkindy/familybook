"""Track a limited graphics-state subset over page/Form traversal events.

This is not a proof of painting coverage or PDF/X compliance.
"""
from dataclasses import dataclass, replace
from math import isfinite

IDENTITY = (1., 0., 0., 1., 0., 0.)


def matrix(values):
    result = tuple(float(v) for v in values)
    if len(result) != 6 or not all(map(isfinite, result)):
        raise ValueError("Invalid transformation matrix")
    return result


def compose(left, right):
    a,b,c,d,e,f = left
    g,h,i,j,k,l = right
    return matrix((a*g+c*h, b*g+d*h, a*i+c*j, b*i+d*j,
                   a*k+c*l+e, b*k+d*l+f))


@dataclass(frozen=True)
class GraphicsState:
    ctm: tuple = IDENTITY
    fill: tuple | None = ('DeviceGray', 0.)
    stroke: tuple | None = ('DeviceGray', 0.)
    fill_overprint: bool = False
    stroke_overprint: bool = False
    overprint_mode: int = 0


@dataclass(frozen=True)
class StateEvent:
    event: object
    state: GraphicsState


@dataclass(frozen=True)
class StateResult:
    events: tuple
    issues: tuple
    painting_only_issues: tuple = ()


def track_graphics_state(traversal):
    """Return state before each instruction/image; issues invalidate coverage.

    CTM is in page user units, not physical points (/UserUnit is separate).
    Unknown colour spaces and unsupported painting contexts remain unresolved.
    """
    state = GraphicsState()
    stack = []
    forms = []
    output = []
    issues = list(traversal.issues)
    painting_only_issues = []
    colours = {'g': ('fill', 'DeviceGray', 1), 'G': ('stroke', 'DeviceGray', 1),
               'rg': ('fill', 'DeviceRGB', 3), 'RG': ('stroke', 'DeviceRGB', 3),
               'k': ('fill', 'DeviceCMYK', 4), 'K': ('stroke', 'DeviceCMYK', 4)}
    for event in traversal.events:
        try:
            if event.kind == 'enter_form':
                output.append(StateEvent(event, state))
                forms.append((state, stack))
                stack = []
                state = replace(state, ctm=compose(state.ctm, matrix(event.xobject.get('/Matrix', IDENTITY))))
                continue
            if event.kind == 'leave_form':
                if stack:
                    raise ValueError('Unbalanced Form graphics stack')
                state, stack = forms.pop()
                output.append(StateEvent(event, state))
                continue
            output.append(StateEvent(event, state))
            if event.kind == 'inline_image':
                diagnostic = f'{event.path}: unsupported painting context INLINE IMAGE'
                issues.append(diagnostic)
                painting_only_issues.append(diagnostic)
                continue

            if event.kind == 'image':
                continue
            op = str(event.instruction.operator)
            args = event.instruction.operands
            if op == 'q':
                stack.append(state)
            elif op == 'Q':
                state = stack.pop()
            elif op == 'cm':
                state = replace(state, ctm=compose(state.ctm, matrix(args)))
            elif op in colours:
                field, space, count = colours[op]
                values = tuple(float(v) for v in args)
                if len(values) != count or not all(isfinite(v) and 0 <= v <= 1 for v in values):
                    raise ValueError('Invalid device colour')
                state = replace(state, **{field: (space, *values)})
            elif op in ('cs', 'sc', 'scn', 'CS', 'SC', 'SCN'):
                state = replace(state, **{'stroke' if op.isupper() else 'fill': None})
                issues.append(f'{event.path}: unresolved colour operator {op}')
            elif op == 'gs':
                if len(args) != 1:
                    raise ValueError('Invalid gs operands')
                resource = event.resources.get('/ExtGState', {}).get(str(args[0]))
                if resource is None:
                    raise ValueError('Unresolved ExtGState')
                updates = {}
                for key, field in (('/OP', 'stroke_overprint'), ('/op', 'fill_overprint')):
                    if key in resource:
                        value = resource[key]
                        if not isinstance(value, bool):
                            raise ValueError('Invalid overprint flag')
                        updates[field] = value
                if '/OP' in resource and '/op' not in resource:
                    updates['fill_overprint'] = updates['stroke_overprint']
                if '/OPM' in resource:
                    value = resource['/OPM']
                    if value not in (0, 1):
                        raise ValueError('Invalid overprint mode')
                    updates['overprint_mode'] = int(value)
                state = replace(state, **updates)
            elif op in ('sh', 'INLINE IMAGE', 'BI', 'ID', 'EI'):
                issues.append(f'{event.path}: unsupported painting context {op}')
        except (ValueError, TypeError, AttributeError, IndexError, KeyError, RuntimeError, OverflowError) as exc:
            issues.append(f'{event.path}: state tracking interrupted: {exc}')
            break
    if stack or forms:
        issues.append('Unbalanced graphics or Form stack')
    return StateResult(tuple(output), tuple(issues), tuple(painting_only_issues))
