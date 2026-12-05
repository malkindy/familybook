#!/usr/bin/env python3

"""
Verify Production stylesheet generation.
"""

from types import SimpleNamespace

from familybook.publisher.production_stylesheet_builder import (
    ProductionStylesheetBuilder,
)


def main():

    profile = SimpleNamespace(
        values=(
            SimpleNamespace(
                code="BLEED_TOP",
                value_decimal=3.0,
            ),
            SimpleNamespace(
                code="BLEED_RIGHT",
                value_decimal=4.0,
            ),
            SimpleNamespace(
                code="BLEED_BOTTOM",
                value_decimal=5.0,
            ),
            SimpleNamespace(
                code="BLEED_LEFT",
                value_decimal=6.0,
            ),
        ),
    )

    stylesheet = (
        ProductionStylesheetBuilder()
        .build(profile)
    )

    assert stylesheet == (
        "@page{"
        "bleed:3.0mm 4.0mm 5.0mm 6.0mm;"
        "}"
    )

    assert (
        ProductionStylesheetBuilder()
        .build(None)
        == ""
    )

    for value, css in (
        ("NONE", "none"),
        ("CROP_MARKS", "crop"),
        ("REGISTRATION_MARKS", "cross"),
        ("CROP_AND_REGISTRATION_MARKS", "crop cross"),
    ):
        marks = SimpleNamespace(code="PRINTER_MARKS", value_text=value)
        builder = ProductionStylesheetBuilder()
        assert builder.build(SimpleNamespace(values=(marks,))) == (
            f"@page{{marks:{css};}}"
        )
        assert builder.build(SimpleNamespace(values=profile.values + (marks,))) == (
            f"@page{{bleed:3.0mm 4.0mm 5.0mm 6.0mm;marks:{css};}}"
        )
        print(f"[PASS] {value}: marks with and without bleed")

    assert builder.build(SimpleNamespace(values=())) == ""
    assert builder.build(SimpleNamespace(values=profile.values[:1])) == ""
    try:
        builder.build(SimpleNamespace(values=(
            SimpleNamespace(code="PRINTER_MARKS", value_text="INVALID"),
        )))
    except ValueError:
        print("[PASS] Invalid printer marks configuration rejected")
    else:
        raise AssertionError("Invalid printer marks configuration accepted")

    print(
        "[PASS] Production Stylesheet Builder"
    )


if __name__ == "__main__":

    main()