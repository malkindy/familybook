"""Conservative page/Form white-paint candidates; not artifact-wide proof."""
from dataclasses import dataclass

from .pdf_graphics_state import track_graphics_state
from .pdf_vector_geometry import VectorPath
from .pdf_text_geometry import text_has_codes


@dataclass(frozen=True)
class PaintCandidate:
    path: tuple
    operator: str
    channel: str
    color: tuple | None
    overprint: bool
    overprint_mode: int
    paintable_geometry: bool | None = None

    @property
    def white_ink(self):
        if self.color is None:
            return None
        return self.color in (('DeviceGray', 1), ('DeviceRGB', 1, 1, 1),
                              ('DeviceCMYK', 0, 0, 0, 0))


@dataclass(frozen=True)
class PaintInspection:
    candidates: tuple
    issues: tuple
    # Clipping, glyph geometry, masks and other contexts are not proven.
    artifact_coverage_complete: bool = False


def inspect_white_paint(traversal):
    """Identify paint instructions, not proven visible ink or evaluator findings."""
    tracked = track_graphics_state(traversal)
    issues = list(tracked.issues)
    candidates = []
    mode = 0
    stack = []
    forms = []
    path_present = False
    geometry = VectorPath()
    clipping = False
    pending_clip = False
    text_clip = False
    fill_ops = {'f', 'F', 'f*', 'B', 'B*', 'b', 'b*'}
    stroke_ops = {'S', 's', 'B', 'B*', 'b', 'b*'}
    for item in tracked.events:
        event, state = item.event, item.state
        if event.kind == 'enter_form':
            forms.append((mode, stack, path_present, geometry, clipping, pending_clip, text_clip))
            geometry = VectorPath()
            clipping = True  # Form bounding-box clipping is unresolved.
            pending_clip, text_clip = False, False
            stack, path_present = [], False
            continue
        if event.kind == 'leave_form':
            mode, stack, path_present, geometry, clipping, pending_clip, text_clip = forms.pop()
            continue
        if event.kind in ('image', 'inline_image'):
            issues.append(f'{event.path}: image painting not assessed')
            continue
        op = str(event.instruction.operator)
        args = event.instruction.operands
        channels = []
        path_evidence = None
        if op == 'q':
            stack.append((mode, clipping))
        elif op == 'Q':
            if not stack:
                issues.append('Text state stack underflow')
                break
            mode, clipping = stack.pop()
        elif op == 'BT':
            if text_clip:
                clipping = True
                issues.append('Unterminated text clipping context')
            text_clip = False
        elif op == 'ET':
            clipping = clipping or text_clip
            text_clip = False
        elif op == 'Tr':
            if len(args) != 1 or args[0] not in range(8):
                issues.append('Invalid text rendering mode')
                break
            mode = int(args[0])
        elif op in ('m', 'l', 'c', 'v', 'y', 're', 'h'):
            geometry.add(op, args, state.ctm)
            if op != 'm':
                path_present = True
        elif op in ('W', 'W*'):
            pending_clip = True
        elif op in fill_ops | stroke_ops | {'n'}:
            if path_present:
                if op in fill_ops:
                    channels.append('fill')
                if op in stroke_ops:
                    channels.append('stroke')
            geometry.clipping = clipping
            path_evidence = geometry
            geometry = VectorPath()
            path_present = False
            clipping = clipping or pending_clip
            pending_clip = False
        elif op in ('Tj', 'TJ', "'", '"'):
            has_codes = text_has_codes(op, args)
            if has_codes is False:
                continue
            if has_codes is None:
                issues.append(f'{event.path}: unresolved text-show operands')
            if mode in (4, 5, 6, 7):
                text_clip = True
            if mode in (0, 2, 4, 6):
                channels.append('fill')
            if mode in (1, 2, 5, 6):
                channels.append('stroke')
            issues.append(f'{event.path}: glyph painting not proven')
        for channel in channels:
            candidates.append(PaintCandidate(event.path, op, channel,
                getattr(state, channel), getattr(state, channel + '_overprint'),
                state.overprint_mode,
                path_evidence.assess(channel) if path_evidence is not None else None))
    if pending_clip or text_clip:
        issues.append('Unterminated clipping context')
    return PaintInspection(tuple(candidates), tuple(issues))
