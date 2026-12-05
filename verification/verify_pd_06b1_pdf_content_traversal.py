#!/usr/bin/env python3
"""Synthetic page/Form traversal verification."""
from pathlib import Path
import sys

import pikepdf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from familybook.production.pdf_content_traversal import traverse_page


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    print(f"[PASS] {label}")


with pikepdf.Pdf.new() as pdf:
    page = pdf.add_blank_page()
    inner = pdf.make_stream(b"q Q")
    inner.Subtype = pikepdf.Name.Form
    outer = pdf.make_stream(b"/Inner Do")
    outer.Subtype = pikepdf.Name.Form
    outer.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Inner=inner))
    page.obj.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Outer=outer))
    page.obj.Contents = pdf.make_stream(b"/Outer Do /Outer Do")
    result = traverse_page(page)
    check("Nested forms and repeated invocations", result.page_form_traversal_complete
          and sum(e.kind == "enter_form" for e in result.events) == 4
          and sum(e.kind == "leave_form" for e in result.events) == 4)
    check("Form resource scope", any(e.path == ("page", "/Outer", "/Inner")
          and e.kind == "instruction" and "/Inner" in e.resources.XObject
          for e in result.events))
    check("Depth bound", not traverse_page(page, max_depth=1).page_form_traversal_complete)
    check("Event bound", not traverse_page(page, max_events=2).page_form_traversal_complete)
    page.obj.Contents = pdf.make_stream(b"/Missing Do")
    check("Missing resource", not traverse_page(page).page_form_traversal_complete)
    outer.Resources.XObject["/Self"] = outer
    outer.write(b"/Self Do")
    page.obj.Contents = pdf.make_stream(b"/Outer Do")
    check("Circular form", not traverse_page(page).page_form_traversal_complete)
    page.obj.Contents = pdf.make_stream(b"q Q")
    check("Page instructions", len(traverse_page(page).events) == 2)

print("PD-06B1 traversal verification: PASS")
