"""Bounded page/Form content traversal, not a painting-coverage proof."""
from dataclasses import dataclass

import pikepdf


@dataclass(frozen=True)
class ContentEvent:
    kind: str
    path: tuple[str, ...]
    resources: object
    instruction: object = None
    xobject: object = None


@dataclass(frozen=True)
class TraversalResult:
    events: tuple[ContentEvent, ...]
    issues: tuple[str, ...]

    @property
    def page_form_traversal_complete(self):
        return not self.issues


def traverse_page(page, *, max_depth=32, max_events=100000):
    """Visit each invocation, retaining resource scope and form boundaries.

    Completeness refers only to page/Form traversal, not all PDF painting
    contexts (patterns, glyphs, masks, annotations, etc.). Consumers must
    independently establish coverage of their relevant operations.
    """
    if max_depth < 0 or max_events < 1:
        raise ValueError("Invalid traversal limits")
    events = []
    issues = []

    def issue(path, message):
        issues.append(f"{'/'.join(path)}: {message}")

    def emit(event):
        if len(events) >= max_events:
            raise OverflowError("Content event limit exceeded")
        events.append(event)

    def walk(stream, resources, path, active):
        for instruction in pikepdf.parse_content_stream(stream):
            if isinstance(
                instruction, pikepdf.ContentStreamInlineImage
            ):
                child = path + (f"inline-image-{len(events) + 1}",)
                emit(ContentEvent(
                    "inline_image", child, resources,
                    instruction, instruction.iimage,
                ))
                continue

            operator = str(instruction.operator)
            if operator != "Do":
                emit(ContentEvent("instruction", path, resources, instruction))
                continue
            operands = instruction.operands
            if len(operands) != 1:
                issue(path, "Invalid Do operands")
                continue
            name = str(operands[0])
            objects = resources.get("/XObject", {}) if resources is not None else {}
            target = objects.get(name)
            child = path + (name,)
            if target is None:
                issue(child, "Unresolved XObject")
                continue
            subtype = str(target.get("/Subtype"))
            if subtype == "/Image":
                emit(ContentEvent("image", child, resources, instruction, target))
            elif subtype == "/Form":
                identity = target.objgen
                if identity == (0, 0) or identity in active:
                    issue(child, "Direct or circular Form reference")
                    continue
                if len(active) >= max_depth:
                    issue(child, "Form depth limit exceeded")
                    continue
                scope = target.get("/Resources", resources)
                emit(ContentEvent("enter_form", child, scope, instruction, target))
                walk(target, scope, child, active | {identity})
                emit(ContentEvent("leave_form", child, scope, xobject=target))
            else:
                issue(child, f"Unsupported XObject subtype {subtype}")

    try:
        current = page.obj
        seen = set()
        resources = None
        while current is not None:
            identity = current.objgen
            if identity in seen:
                raise ValueError("Circular page resource inheritance")
            seen.add(identity)
            resources = current.get("/Resources")
            if resources is not None:
                break
            current = current.get("/Parent")
        walk(page, resources, ("page",), set())
    except (pikepdf.PdfError, ValueError, TypeError, KeyError, AttributeError,
            OverflowError, RuntimeError) as exc:
        issue(("page",), f"Traversal interrupted: {exc}")
    return TraversalResult(tuple(events), tuple(issues))
