"""Measure individual image XObject placements; not a coverage proof."""
from dataclasses import dataclass
from math import hypot, isfinite

from .pdf_graphics_state import track_graphics_state
from .pdf_content_traversal import traverse_page
from .pdf_image_coverage import assess_image_contexts


@dataclass(frozen=True)
class ImagePlacement:
    page_number: int
    path: tuple
    width_pixels: int
    height_pixels: int
    width_inches: float
    height_inches: float
    dpi_x: float
    dpi_y: float


@dataclass(frozen=True)
class ImageResolutionResult:
    placements: tuple
    issues: tuple
    artifact_coverage_complete: bool = False


def measure_image(page_number, path, width, height, ctm, user_unit=1):
    """Measure the transformed image axes, not its bounding rectangle."""
    a, b, c, d, _, _ = ctm
    unit = float(user_unit)
    if not isfinite(unit) or unit <= 0:
        raise ValueError('Invalid UserUnit')
    if any(not isfinite(float(v)) or v <= 0 or int(v) != v
           for v in (width, height)):
        raise ValueError('Invalid image dimensions')
    if not isfinite(a*d-b*c) or a*d-b*c == 0:
        raise ValueError('Degenerate image transformation')
    x, y = hypot(a, b)*unit/72, hypot(c, d)*unit/72
    if not all(isfinite(v) and v > 0 for v in (x, y)):
        raise ValueError('Invalid physical image dimensions')
    dx, dy = width/x, height/y
    if not all(isfinite(v) and v > 0 for v in (dx, dy)):
        raise ValueError('Invalid effective resolution')
    return ImagePlacement(page_number, path, int(width), int(height), x, y, dx, dy)


def inspect_image_placements(traversal, page_number, user_unit=1):
    """Measure visited XObjects and inline images; retain issues and never assert full coverage."""
    tracked = track_graphics_state(traversal)
    placements = []
    issues = [issue for issue in tracked.issues
              if issue not in tracked.painting_only_issues]
    for item in tracked.events:
        event = item.event
        if event.kind not in ('image', 'inline_image'):
            continue
        try:
            obj = event.xobject

            if event.kind == 'inline_image':
                if obj.image_mask:
                    issues.append(
                        f'{event.path}: inline image mask context not inspected'
                    )

                placements.append(measure_image(
                    page_number, event.path,
                    obj.width, obj.height,
                    item.state.ctm, user_unit,
                ))
                continue

            if any(key in obj for key in ('/Mask', '/SMask', '/Alternates')) or obj.get('/ImageMask', False):
                issues.append(f'{event.path}: additional image context not inspected')
            placements.append(measure_image(page_number, event.path,
                obj['/Width'], obj['/Height'], item.state.ctm, user_unit))
        except (ValueError, TypeError, KeyError, OverflowError, ZeroDivisionError) as exc:
            issues.append(f'{event.path}: {exc}')
    return ImageResolutionResult(tuple(placements), tuple(issues))


@dataclass(frozen=True)
class PageImageResolutionResult:
    placements: tuple
    issues: tuple
    page_coverage_complete: bool


def inspect_page_images(page, page_number):
    """Assess supported page contexts without claiming artifact coverage."""
    traversal = traverse_page(page)
    result = inspect_image_placements(
        traversal, page_number, page.obj.get('/UserUnit', 1)
    )
    issues = list(result.issues)
    issues.extend(assess_image_contexts(page, traversal))
    try:
        unit = float(page.obj.get('/UserUnit', 1))
        if not isfinite(unit) or unit <= 0:
            raise ValueError('Invalid UserUnit')
    except (ValueError, TypeError, OverflowError) as exc:
        issues.append(str(exc))
    expected = sum(event.kind in ('image', 'inline_image')
                   for event in traversal.events)
    if len(result.placements) != expected:
        issues.append('Not all encountered image placements measured')
    return PageImageResolutionResult(
        result.placements, tuple(issues), not issues
    )
