"""Verify inline image traversal and effective resolution."""

import pikepdf

from familybook.production.pdf_content_traversal import traverse_page
from familybook.production.pdf_white_overprint_inspection import inspect_white_paint
from familybook.production.pdf_image_resolution import inspect_image_placements


INLINE_IMAGE = (
    b"BI\n"
    b"/W 2 /H 2 /BPC 8 /CS /G\n"
    b"ID\n"
    b"\x00\x40\x80\xff"
    b"\nEI\n"
)


def main():
    with pikepdf.Pdf.new() as pdf:
        page = pdf.add_blank_page(page_size=(300, 300))

        page.obj["/Contents"] = pdf.make_stream(
            b"q\n72 0 0 72 10 10 cm\n"
            + INLINE_IMAGE
            + b"Q\n"
            + b"q\n144 0 0 72 20 20 cm\n"
            + INLINE_IMAGE
            + b"Q\n"
        )

        traversal = traverse_page(page)

        assert not traversal.issues

        events = [
            event for event in traversal.events
            if event.kind == "inline_image"
        ]

        assert len(events) == 2
        print("[PASS] Both inline image events detected")

        result = inspect_image_placements(traversal, 1)

        assert len(result.placements) == 2
        first, second = result.placements

        assert first.path != second.path
        print("[PASS] Unique inline image placement paths")

        assert first.width_pixels == 2
        assert first.height_pixels == 2
        print("[PASS] Inline image pixel dimensions")

        assert first.dpi_x == 2.0
        assert first.dpi_y == 2.0
        print("[PASS] Effective inline image resolution")

        assert second.dpi_x == 1.0
        assert second.dpi_y == 2.0
        print("[PASS] Independent placement transformations")

        scaled = inspect_image_placements(
            traversal, 1, user_unit=2
        )

        assert scaled.placements[0].dpi_x == 1.0
        assert scaled.placements[0].dpi_y == 1.0
        print("[PASS] Inline image UserUnit scaling")

        assert any(
            "unsupported painting context INLINE IMAGE" in issue
            for issue in inspect_white_paint(traversal).issues
        )
        print("[PASS] Painting uncertainty preserved")

        assert not result.issues
        print("[PASS] Painting-only diagnostics excluded from resolution")

        assert not result.artifact_coverage_complete
        print("[PASS] No unsupported coverage claim")

    print("\nPD-06E2B inline image verification: PASS")


if __name__ == "__main__":
    main()
