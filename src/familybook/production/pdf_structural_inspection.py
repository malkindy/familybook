"""Conservative inventory of dictionaries reachable from the PDF catalog."""
from dataclasses import dataclass

import pikepdf


@dataclass(frozen=True)
class StructuralInventory:
    has_embedded_files: bool
    has_javascript: bool
    has_additional_actions: bool
    transfer_function_count: int
    alternate_image_count: int
    issues: tuple[str, ...]
    multimedia_object_count: int


def inspect_structural_objects(root) -> StructuralInventory:
    embedded = javascript = actions = False
    transfers = alternates = multimedia = 0
    issues = []
    visited = set()
    pending = [(root, 0)]
    while pending:
        obj, depth = pending.pop()
        if not isinstance(obj, (pikepdf.Dictionary, pikepdf.Stream, pikepdf.Array)):
            continue
        try:
            identity = tuple(obj.objgen)
            if identity != (0, 0):
                if identity in visited:
                    continue
                visited.add(identity)
            if depth > 256:
                issues.append('Structural object depth limit exceeded')
                continue
            if isinstance(obj, pikepdf.Array):
                pending.extend((child, depth + 1) for child in obj)
                continue
            keys = set(obj.keys())
            embedded |= bool(keys & {'/EmbeddedFiles', '/EF', '/AF'}) or str(obj.get('/Type')) == '/EmbeddedFile' or str(obj.get('/Subtype')) == '/FileAttachment'
            javascript |= '/JavaScript' in keys or str(obj.get('/S')) == '/JavaScript'
            actions |= '/AA' in keys
            transfers += int(bool(keys & {'/TR', '/TR2'}))
            alternates += int('/Alternates' in keys)
            multimedia += int(
                str(obj.get('/Subtype')) in {'/3D', '/Movie', '/Sound', '/Screen', '/RichMedia'}
                or str(obj.get('/S')) in {'/Movie', '/Sound', '/Rendition', '/RichMediaExecute', '/GoTo3DView'}
                or bool(keys & {'/RichMediaContent', '/RichMediaSettings', '/3DD', '/Movie', '/Sound'})
                or str(obj.get('/Type')) in {'/RichMediaContent', '/Rendition', '/MediaClip', '/3D'}
            )
            pending.extend((child, depth + 1) for _, child in obj.items())
        except (ValueError, TypeError, RuntimeError, pikepdf.PdfError) as exc:
            issues.append(f'Structural object inspection failed: {type(exc).__name__}')
    return StructuralInventory(embedded, javascript, actions, transfers, alternates, tuple(dict.fromkeys(issues)), multimedia)
