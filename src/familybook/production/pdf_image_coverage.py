"""Conservative detection of image contexts outside page/Form measurement."""
import pikepdf


def assess_image_contexts(page, traversal):
    """Report unsupported contexts; absence of issues is not a coverage proof."""
    issues = []
    seen = set()

    def inspect_resources(resources, path):
        if resources is None:
            return
        identity = resources.objgen
        if identity != (0, 0):
            if identity in seen:
                return
            seen.add(identity)
        if resources.get('/Pattern'):
            issues.append(f'{path}: pattern resources not inspected')
        for name, font in resources.get('/Font', {}).items():
            if str(font.get('/Subtype')) == '/Type3':
                issues.append(f'{path}/{name}: Type 3 glyphs not inspected')
        for name, state in resources.get('/ExtGState', {}).items():
            mask = state.get('/SMask')
            if mask is not None and str(mask) != '/None':
                issues.append(f'{path}/{name}: soft mask group not inspected')

    try:
        if page.obj.get('/Annots'):
            issues.append('page: annotation contexts not inspected')
        current = page.obj
        parents = set()
        while current is not None:
            identity = current.objgen
            if identity in parents:
                raise ValueError('Circular page resource inheritance')
            parents.add(identity)
            resources = current.get('/Resources')
            if resources is not None:
                inspect_resources(resources, 'page')
                break
            current = current.get('/Parent')
        for event in traversal.events:
            if event.kind == 'enter_form':
                inspect_resources(event.resources, '/'.join(event.path))
    except (pikepdf.PdfError, ValueError, TypeError, KeyError, AttributeError,
            RuntimeError, OverflowError) as exc:
        issues.append(f'Image context assessment interrupted: {exc}')
    return tuple(issues)
