"""
Family Book Layout Verification

Chart Chunk SVG Preview.

Creates a simple SVG representation of an already
calculated ChartChunkPlacement.

This is a verification / inspection renderer only.

It draws:

- the Chart Area boundary;
- Family Unit boundaries;
- Person boxes;
- Person publication identifiers;
- Person display names;
- Family publication identifiers.

It deliberately draws no relationship lines.

The purpose is to inspect the physical layout geometry
before relationship routing is implemented.
"""

from html import escape
from pathlib import Path

from familybook.layout.geometry.chart_chunk_placement import (
    ChartChunkPlacement,
)


class ChartChunkSvgPreview:
    """
    Render one ChartChunkPlacement as a simple SVG.
    """

    def render(
        self,
        placement: ChartChunkPlacement,
        chart_x: float,
        chart_y: float,
        chart_width: float,
        chart_height: float,
        output_path: Path,
        page_width: float | None = None,
        page_height: float | None = None,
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

        if page_width is None:

            page_width = (
                chart_x
                + chart_width
                + 20.0
            )

        if page_height is None:

            page_height = (
                chart_y
                + chart_height
                + 20.0
            )

        svg = []

        self._clip_counter = 0

        svg.append(
            '<?xml version="1.0" encoding="UTF-8"?>'
        )

        svg.append(
            (
                f'<svg '
                f'xmlns="http://www.w3.org/2000/svg" '
                f'width="{page_width}mm" '
                f'height="{page_height}mm" '
                f'viewBox="0 0 {page_width} {page_height}">'
            )
        )

        #
        # White page background.
        #

        svg.append(
            (
                f'<rect '
                f'x="0" '
                f'y="0" '
                f'width="{page_width}" '
                f'height="{page_height}" '
                f'fill="white" />'
            )
        )

        #
        # Chart Area.
        #

        svg.append(
            (
                f'<rect '
                f'x="{chart_x}" '
                f'y="{chart_y}" '
                f'width="{chart_width}" '
                f'height="{chart_height}" '
                f'fill="none" '
                f'stroke="black" '
                f'stroke-width="0.5" />'
            )
        )

        svg.append(
            (
                f'<text '
                f'x="{chart_x}" '
                f'y="{chart_y - 3}" '
                f'font-family="sans-serif" '
                f'font-size="3.5">'
                f'Chart Area '
                f'{chart_width:.1f} × '
                f'{chart_height:.1f} mm'
                f'</text>'
            )
        )

        #
        # Family Units.
        #

        for row in placement.rows:

            for family_placement in row.families:

                self._draw_family(
                    svg=svg,
                    placement=family_placement,
                )

        svg.append(
            "</svg>"
        )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_path.write_text(
            "\n".join(
                svg
            ),
            encoding="utf-8",
        )

        return output_path

    def _draw_family(
        self,
        svg: list[str],
        placement,
    ) -> None:
        """
        Draw one Family Unit and all its Person boxes.
        """

        #
        # Family Unit boundary.
        #

        svg.append(
            (
                f'<rect '
                f'x="{placement.x}" '
                f'y="{placement.y}" '
                f'width="{placement.width}" '
                f'height="{placement.height}" '
                f'fill="none" '
                f'stroke="#999999" '
                f'stroke-width="0.3" '
                f'stroke-dasharray="2,1" />'
            )
        )

        #
        # Family identifier.
        #

        svg.append(
            (
                f'<text '
                f'x="{placement.x + 1}" '
                f'y="{placement.y + 4}" '
                f'font-family="sans-serif" '
                f'font-size="3" '
                f'fill="#555555">'
                f'{escape(placement.family.publication_id)}'
                f'</text>'
            )
        )

        #
        # Spouses.
        #

        self._draw_person(
            svg=svg,
            placement=placement.husband,
        )

        self._draw_person(
            svg=svg,
            placement=placement.wife,
        )

        #
        # Children.
        #

        for child in placement.children:

            self._draw_person(
                svg=svg,
                placement=child,
            )

    def _draw_person(
        self,
        svg: list[str],
        placement,
    ) -> None:
        """
        Draw one Person box.

        Person text is clipped to the physical Person Box
        so that preview text cannot visually escape into
        neighbouring geometry.
        """

        person = placement.person

        publication_id = (
            person.publication_id
            or ""
        )

        display_name = (
            person.display_name
            or ""
        )

        #
        # Person box.
        #

        svg.append(
            (
                f'<rect '
                f'x="{placement.x}" '
                f'y="{placement.y}" '
                f'width="{placement.width}" '
                f'height="{placement.height}" '
                f'rx="1" '
                f'ry="1" '
                f'fill="white" '
                f'stroke="black" '
                f'stroke-width="0.4" />'
            )
        )

        #
        # Clip region for this Person box.
        #

        self._clip_counter += 1

        clip_id = (
            f"person-clip-{self._clip_counter}"
        )

        svg.append(
            (
                f'<clipPath id="{clip_id}">'
                f'<rect '
                f'x="{placement.x + 1}" '
                f'y="{placement.y + 1}" '
                f'width="{placement.width - 2}" '
                f'height="{placement.height - 2}" />'
                f'</clipPath>'
            )
        )

        #
        # Publication ID.
        #

        svg.append(
            (
                f'<text '
                f'x="{placement.x + 2}" '
                f'y="{placement.y + 5}" '
                f'font-family="sans-serif" '
                f'font-size="3" '
                f'fill="#666666" '
                f'clip-path="url(#{clip_id})">'
                f'{escape(publication_id)}'
                f'</text>'
            )
        )

        #
        # Display name.
        #
        # Centre the text geometrically inside the box.
        # RTL controls character order; text-anchor no
        # longer determines the physical box alignment.
        #

        name_x = (
            placement.x
            + placement.width / 2
        )

        name_y = (
            placement.y
            + 14.0
        )

        svg.append(
            (
                f'<text '
                f'x="{name_x}" '
                f'y="{name_y}" '
                f'font-family="sans-serif" '
                f'font-size="3.4" '
                f'text-anchor="middle" '
                f'direction="rtl" '
                f'unicode-bidi="plaintext" '
                f'clip-path="url(#{clip_id})">'
                f'{escape(display_name)}'
                f'</text>'
            )
        )