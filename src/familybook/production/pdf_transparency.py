"""Conservative resource-level transparency inventory (not usage analysis)."""
import math
import pikepdf


def inspect_transparency(page, resources):
    count = 0
    issues = []
    active = set()

    def group(obj):
        nonlocal count
        value = obj.get("/Group")
        if value is not None:
            if str(value.get("/S")) == "/Transparency":
                count += 1
            else:
                issues.append("Unsupported group")

    def state(obj):
        nonlocal count
        for key in ("/ca", "/CA"):
            value = obj.get(key)
            if value is not None:
                alpha = float(value)
                if not math.isfinite(alpha) or not 0 <= alpha <= 1:
                    issues.append("Invalid opacity")
                elif alpha < 1:
                    count += 1
        mask = obj.get("/SMask")
        if mask is not None and str(mask) != "/None":
            count += 1
        mode = obj.get("/BM")
        if mode is not None:
            modes = list(mode) if isinstance(mode, pikepdf.Array) else [mode]
            if not modes:
                issues.append("Empty blend mode")
            elif any(str(m) not in ("/Normal", "/Compatible") for m in modes):
                count += 1

    def walk(res, depth=0):
        nonlocal count
        if res is None:
            return
        if depth >= 128:
            issues.append("Resource depth exceeded")
            return
        identity = res.objgen
        if identity != (0, 0) and identity in active:
            issues.append("Cyclic transparency resources")
            return
        active.add(identity) if identity != (0, 0) else None
        try:
            for obj in res.get("/ExtGState", {}).values():
                state(obj)
            for obj in res.get("/XObject", {}).values():
                group(obj)
                subtype = str(obj.get("/Subtype"))
                if subtype == "/Form":
                    walk(obj.get("/Resources"), depth + 1)
                elif subtype == "/Image":
                    if obj.get("/SMask") is not None or int(obj.get("/SMaskInData", 0)) > 0:
                        count += 1
                else:
                    issues.append("Unsupported XObject subtype")
            if res.get("/Pattern"):
                issues.append("Pattern transparency not inspected")
            for font in res.get("/Font", {}).values():
                if str(font.get("/Subtype")) == "/Type3":
                    issues.append("Type3 transparency not inspected")
        except (TypeError, ValueError, AttributeError, OverflowError, RuntimeError, pikepdf.PdfError) as exc:
            issues.append(f"Malformed transparency resources: {exc}")
        finally:
            active.discard(identity)

    try:
        group(page)
        if page.get("/Annots"):
            issues.append("Annotation appearance transparency not inspected")
        walk(resources)
    except (TypeError, ValueError, AttributeError, OverflowError, RuntimeError, pikepdf.PdfError) as exc:
        issues.append(f"Malformed transparency evidence: {exc}")
    return count, tuple(dict.fromkeys(issues))
