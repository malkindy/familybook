"""Verify nested inline image placements and image masks."""

import pikepdf

from familybook.production.pdf_content_traversal import traverse_page
from familybook.production.pdf_image_resolution import inspect_image_placements


def verify_nested_forms():
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page(page_size=(300, 300))

        inner = pdf.make_stream(
            b"q\n72 0 0 72 0 0 cm\n"
            b"BI\n/W 2 /H 2 /BPC 8 /CS /G\n"
            b"ID\n\x00\x40\x80\xff\nEI\nQ\n"
        )

        inner["/Type"] = pikepdf.Name("/XObject")
        inner["/Subtype"] = pikepdf.Name("/Form")
        inner["/BBox"] = pikepdf.Array([0, 0, 72, 72])
        inner["/Resources"] = pikepdf.Dictionary()

        outer = pdf.make_stream(b"/Inner Do\n")
        outer["/Type"] = pikepdf.Name("/XObject")
        outer["/Subtype"] = pikepdf.Name("/Form")
        outer["/BBox"] = pikepdf.Array([0, 0, 72, 72])
        outer["/Resources"] = pikepdf.Dictionary({
            "/XObject": pikepdf.Dictionary({
                "/Inner": inner
            })
        })

        page.obj["/Resources"] = pikepdf.Dictionary({
            "/XObject": pikepdf.Dictionary({
                "/Outer": outer
            })
        })

        page.obj["/Contents"] = pdf.make_stream(
            b"q\n/Outer Do\nQ\n"
            b"q\n2 0 0 2 100 100 cm\n/Outer Do\nQ\n"
        )

        traversal = traverse_page(page)
        result = inspect_image_placements(traversal, 1)

        assert not traversal.issues
        assert len(result.placements) == 2
        print("[PASS] Nested Form inline images detected")

        first, second = result.placements

        assert first.dpi_x == first.dpi_y == 2.0
        assert second.dpi_x == second.dpi_y == 1.0
        print("[PASS] Repeated Form transformations")

        assert first.path != second.path
        print("[PASS] Unique placement paths")

        assert not result.artifact_coverage_complete
        print("[PASS] Nested Form coverage remains conservative")


def verify_inline_mask():
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page(page_size=(300, 300))

        page.obj["/Contents"] = pdf.make_stream(
            b"q\n72 0 0 72 0 0 cm\n"
            b"BI\n/W 8 /H 1 /BPC 1 /IM true\n"
            b"ID\n\xaa\nEI\nQ\n"
        )

        traversal = traverse_page(page)

        assert not traversal.issues

        events = [
            event for event in traversal.events
            if event.kind == "inline_image"
        ]

        assert len(events) == 1
        assert events[0].xobject.image_mask
        print("[PASS] Inline image mask detected")

        result = inspect_image_placements(traversal, 1)

        assert len(result.placements) == 1

        image = result.placements[0]

        assert image.dpi_x == 8.0
        assert image.dpi_y == 1.0
        print("[PASS] Inline mask resolution measured")

        assert any(
            "inline image mask context not inspected" in issue
            for issue in result.issues
        )
        print("[PASS] Mask context uncertainty retained")

        assert not result.artifact_coverage_complete
        print("[PASS] Mask coverage remains conservative")


def main():
    verify_nested_forms()
    verify_inline_mask()

    print("\nPD-06E2C inline image contexts verification: PASS")


if __name__ == "__main__":
    main()
