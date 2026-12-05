"""
Family Book Layout Verification

Chart Chunk HTML Preview.

Creates a simple HTML representation of an already
calculated ChartChunkPlacement.

This is a verification / inspection renderer only.

It draws:

- the page;
- the Chart Area boundary;
- Family Unit boundaries;
- Person boxes;
- Person publication identifiers;
- Person display names;
- Person life information.

It deliberately draws no relationship lines.

All physical geometry is expressed in millimetres so
the same HTML can later be inspected in a browser or
rendered through Prince.
"""

from html import escape
from pathlib import Path

from familybook.layout.geometry.chart_chunk_placement import (
    ChartChunkPlacement,
)

from familybook.layout.presentation.person_box_content_formatter import (
    PersonBoxContentFormatter,
)


class ChartChunkHtmlPreview:
    """
    Render one ChartChunkPlacement as HTML.
    """

    def __init__(
        self,
        content_formatter: PersonBoxContentFormatter | None = None,
    ) -> None:

        self._content_formatter = (
            content_formatter
            if content_formatter is not None
            else PersonBoxContentFormatter()
        )

    def render(
        self,
        placement: ChartChunkPlacement,
        chart_x: float,
        chart_y: float,
        chart_width: float,
        chart_height: float,
        output_path: Path,
        page_width: float = 297.0,
        page_height: float = 210.0,
    ) -> Path:
        """
        Render one placed Chart Chunk.

        All geometry values are expressed in millimetres.
        """

        if chart_width <= 0:

            raise ValueError(
                "chart_width must be greater than zero"
            )

        if chart_height <= 0:

            raise ValueError(
                "chart_height must be greater than zero"
            )

        html = []

        html.append(
            "<!DOCTYPE html>"
        )

        html.append(
            '<html lang="ar" dir="rtl">'
        )

        html.append(
            "<head>"
        )

        html.append(
            '<meta charset="utf-8">'
        )

        html.append(
            "<title>Family Book Layout Preview</title>"
        )

        html.append(
            """
<style>

@page {
    size: A4 landscape;
    margin: 0;
}

html,
body {
    margin: 0;
    padding: 0;
}

body {
    background: #d9d9d9;
    font-family:
        "Scheherazade New",
        "Noto Naskh Arabic",
        "Noto Sans Arabic",
        serif;
}

.page {
    position: relative;

    width: PAGE_WIDTHmm;
    height: PAGE_HEIGHTmm;

    margin: 10mm auto;

    background: white;

    overflow: hidden;
}

@media print {

    body {
        background: white;
    }

    .page {
        margin: 0;
    }
}

.chart-area {
    position: absolute;

    box-sizing: border-box;

    border: 0.4mm solid #444;
}

.chart-label {
    position: absolute;

    left: 0;
    top: -6mm;

    direction: ltr;

    font-family: sans-serif;
    font-size: 3mm;

    white-space: nowrap;
}

.family-unit {
    position: absolute;

    box-sizing: border-box;

    border: 0.25mm dashed #aaa;
}

.family-id {
    position: absolute;

    left: 1mm;
    top: 1mm;

    direction: ltr;

    font-family: sans-serif;
    font-size: 2.3mm;

    color: #777;

    z-index: 5;
}

.person-box {
    position: absolute;

    box-sizing: border-box;

    border: 0.35mm solid #222;
    border-radius: 1mm;

    background: white;

    overflow: hidden;
}

.person-id {
    position: absolute;

    top: 1mm;
    right: 1.5mm;

    direction: ltr;

    font-family: sans-serif;
    font-size: 7pt;
    line-height: 1;

    color: #777;

    white-space: nowrap;
}

.person-name {
    position: absolute;

    left: 2mm;
    right: 2mm;

    top: 5.5mm;
    bottom: 7mm;

    display: flex;

    align-items: center;
    justify-content: center;

    direction: rtl;

    text-align: center;

    font-size: 10pt;
    font-weight: 700;
    line-height: 1.15;

    overflow: hidden;
}

.person-life {
    position: absolute;

    left: 2mm;
    right: 2mm;
    bottom: 1.5mm;

    direction: rtl;

    text-align: center;

    font-size: 8pt;
    font-weight: 400;
    line-height: 1;

    white-space: nowrap;

    overflow: hidden;
}

</style>
"""
            .replace(
                "PAGE_WIDTH",
                str(page_width),
            )
            .replace(
                "PAGE_HEIGHT",
                str(page_height),
            )
        )

        html.append(
            "</head>"
        )

        html.append(
            "<body>"
        )

        html.append(
            '<div class="page">'
        )

        #
        # Chart Area.
        #

        html.append(
            (
                f'<div class="chart-area" '
                f'style="'
                f'left:{chart_x}mm;'
                f'top:{chart_y}mm;'
                f'width:{chart_width}mm;'
                f'height:{chart_height}mm;'
                f'">'
            )
        )

        html.append(
            (
                f'<div class="chart-label">'
                f'Chart Area '
                f'{chart_width:.1f} × '
                f'{chart_height:.1f} mm'
                f'</div>'
            )
        )

        html.append(
            "</div>"
        )

        #
        # Family Units.
        #

        for row in placement.rows:

            for family_placement in row.families:

                self._draw_family(
                    html=html,
                    placement=family_placement,
                )

        html.append(
            "</div>"
        )

        html.append(
            "</body>"
        )

        html.append(
            "</html>"
        )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_path.write_text(
            "\n".join(
                html
            ),
            encoding="utf-8",
        )

        return output_path

    def _draw_family(
        self,
        html: list[str],
        placement,
    ) -> None:
        """
        Draw one Family Unit.
        """

        html.append(
            (
                f'<div class="family-unit" '
                f'style="'
                f'left:{placement.x}mm;'
                f'top:{placement.y}mm;'
                f'width:{placement.width}mm;'
                f'height:{placement.height}mm;'
                f'">'
            )
        )

        html.append(
            (
                f'<div class="family-id">'
                f'{escape(placement.family.publication_id)}'
                f'</div>'
            )
        )

        html.append(
            "</div>"
        )

        self._draw_person(
            html=html,
            placement=placement.husband,
        )

        self._draw_person(
            html=html,
            placement=placement.wife,
        )

        for child in placement.children:

            self._draw_person(
                html=html,
                placement=child,
            )

    def _draw_person(
        self,
        html: list[str],
        placement,
    ) -> None:
        """
        Draw one Person box using prepared Person Box
        content and absolute physical coordinates.
        """

        content = (
            self._content_formatter.format(
                placement.person
            )
        )

        html.append(
            (
                f'<div class="person-box" '
                f'style="'
                f'left:{placement.x}mm;'
                f'top:{placement.y}mm;'
                f'width:{placement.width}mm;'
                f'height:{placement.height}mm;'
                f'">'
            )
        )

        html.append(
            (
                f'<div class="person-id">'
                f'{escape(content.publication_id)}'
                f'</div>'
            )
        )

        html.append(
            (
                f'<div class="person-name">'
                f'{escape(content.display_name)}'
                f'</div>'
            )
        )

        if content.life_text is not None:

            html.append(
                (
                    f'<div class="person-life">'
                    f'{escape(content.life_text)}'
                    f'</div>'
                )
            )

        html.append(
            "</div>"
        )