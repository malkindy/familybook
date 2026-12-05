"""Conservative inventory of page and nested form font resources."""
from familybook.production.artifact_inspection import FontInspection


def inspect_font_resources(resources):
    fonts = []
    issues = []
    active = set()

    def visit(resources, depth=0):
        if resources is None:
            return
        if depth > 64:
            issues.append('Font resource nesting limit exceeded')
            return
        try:
            for font in resources.get('/Font', {}).values():
                subtype = str(font.get('/Subtype', ''))
                base = font.get('/BaseFont')
                targets = [font]
                if subtype == '/Type0':
                    targets = list(font.get('/DescendantFonts', []))
                    if len(targets) != 1:
                        issues.append('Invalid composite font descendants')
                        continue
                if subtype == '/Type3':
                    issues.append('Type3 font glyph coverage not established')
                    continue
                for target in targets:
                    descriptor = target.get('/FontDescriptor', {})
                    kind = next((key for key in ('FontFile', 'FontFile2', 'FontFile3')
                                 if descriptor.get('/' + key) is not None), None)
                    if kind is not None:
                        stream = descriptor.get('/' + kind)
                        if not callable(getattr(stream, 'read_raw_bytes', None)):
                            issues.append('Invalid font program stream')
                            kind = None
                    fonts.append(FontInspection(str(base) if base is not None else None,
                                                subtype or None, kind is not None, kind))
            for key in ('/Pattern', '/ExtGState'):
                if resources.get(key):
                    issues.append('Additional font resource contexts require review: ' + key)
            for form in resources.get('/XObject', {}).values():
                if str(form.get('/Subtype')) != '/Form':
                    continue
                identity = tuple(form.objgen)
                if identity != (0, 0) and identity in active:
                    issues.append('Cyclic form resources')
                    continue
                active.add(identity)
                try:
                    visit(form.get('/Resources', resources), depth + 1)
                finally:
                    active.discard(identity)
        except (AttributeError, TypeError, ValueError, RuntimeError) as exc:
            issues.append('Unreadable font resources: ' + str(exc))

    visit(resources)
    return tuple(dict.fromkeys(fonts)), tuple(dict.fromkeys(issues))
