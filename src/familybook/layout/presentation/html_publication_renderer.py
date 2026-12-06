"""
Family Book Layout Subsystem

HTML Publication Renderer.

Converts one complete PublicationPlacement into an
auditable HTML publication.

The renderer:

- preserves Branch order;
- preserves Chart Chunk order within each Branch;
- preserves Family placement order within each Chunk;
- renders every Family Unit exactly once;
- embeds Family identifiers as data attributes so the
  generated HTML can be independently audited.

It performs no geometry analysis, allocation, placement
calculation, relationship routing, Theme loading,
file writing, or Prince execution.
"""

from html import escape

from familybook.layout.geometry.publication_placement import (
    PublicationPlacement,
)

from familybook.layout.presentation.html_publication import (
    HtmlPublication,
)

from familybook.layout.presentation.person_box_content_formatter import (
    PersonBoxContentFormatter,
)

from familybook.layout.routing.publication_routing import (
    PublicationRouting,
)

from familybook.layout.presentation.published_person_occurrence import (
    PublishedPersonOccurrence,
)

class HtmlPublicationRenderer:
    """
    Render a complete PublicationPlacement as HTML.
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
        placement: PublicationPlacement,
        routing: PublicationRouting,
        page_width: float,
        page_height: float,
        page_background_color: str,
        chart_x: float,
        chart_y: float,
        chart_width: float,
        chart_height: float,
        footer_area,
        parent_child_line_width: float,
        parent_child_line_style: str,
        parent_child_line_color: str,
        spouse_line_width: float,
        spouse_line_style: str,
        spouse_line_color: str,
        male_box_background_color: str,
        male_box_border_visible: bool,
        box_padding_top: float,
        box_padding_bottom: float,
        box_padding_left: float,
        box_padding_right: float,
        male_box_border_width: float,
        male_box_border_style: str,
        male_box_border_color: str,
        male_box_corner_radius: float,
        female_box_background_color: str,
        female_box_border_visible: bool,
        female_box_border_width: float,
        female_box_border_style: str,
        female_box_border_color: str,
        female_box_corner_radius: float,
        male_name_font: str,
        male_name_font_size: float,
        male_name_font_weight: str,
        male_name_color: str,
        male_name_alignment: str,
        male_name_line_spacing: float,
        female_name_font: str,
        female_name_font_size: float,
        female_name_font_weight: str,
        female_name_color: str,
        female_name_alignment: str,
        female_name_line_spacing: float,
        male_life_font: str,
        male_life_font_size: float,
        male_life_font_weight: str,
        male_life_color: str,
        male_life_alignment: str,
        female_life_font: str,
        female_life_font_size: float,
        female_life_font_weight: str,
        female_life_color: str,
        female_life_alignment: str,
        male_publication_number_font: str,
        male_publication_number_font_size: float,
        male_publication_number_font_weight: str,
        female_publication_number_font: str,
        female_publication_number_font_size: float,
        female_publication_number_font_weight: str,
        male_publication_number_color: str,
        female_publication_number_color: str,
        male_publication_number_visible: bool = True,
        female_publication_number_visible: bool = True,
    ) -> HtmlPublication:
        """
        Render the complete publication.

        All physical dimensions are expressed in
        millimetres.
        """

        if page_width <= 0:

            raise ValueError(
                "page_width must be greater than zero"
            )

        if page_height <= 0:

            raise ValueError(
                "page_height must be greater than zero"
            )

        if chart_width <= 0:

            raise ValueError(
                "chart_width must be greater than zero"
            )

        if chart_height <= 0:

            raise ValueError(
                "chart_height must be greater than zero"
            )

        if (
            routing.family_ids
            != placement.family_ids
        ):

            raise ValueError(
                "PublicationRouting does not match "
                "PublicationPlacement Family order"
            )

        html = []

        rendered_family_ids = []

        published_person_occurrences = []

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
            "<title>Family Book Layout</title>"
        )

        html.append(
            self._style(
                page_width=page_width,
                page_height=page_height,
                page_background_color=(
                    page_background_color
                ),
                parent_child_line_width=(
                    parent_child_line_width
                ),
                parent_child_line_style=(
                    parent_child_line_style
                ),
                parent_child_line_color=(
                    parent_child_line_color
                ),
                spouse_line_width=(
                    spouse_line_width
                ),
                spouse_line_style=(
                    spouse_line_style
                ),
                spouse_line_color=(
                    spouse_line_color
                ),
                box_padding_top=(
                    box_padding_top
                ),
                box_padding_bottom=(
                    box_padding_bottom
                ),
                box_padding_left=(
                    box_padding_left
                ),
                box_padding_right=(
                    box_padding_right
                ),
                female_box_background_color=(
                    female_box_background_color
                ),
                female_box_border_visible=(
                    female_box_border_visible
                ),
                female_box_border_width=(
                    female_box_border_width
                ),
                female_box_border_style=(
                    female_box_border_style
                ),
                female_box_border_color=(
                    female_box_border_color
                ),
                female_box_corner_radius=(
                    female_box_corner_radius
                ),
                male_box_background_color=(
                    male_box_background_color
                ),
                male_box_border_visible=(
                    male_box_border_visible
                ),
                male_box_border_width=(
                    male_box_border_width
                ),
                male_box_border_style=(
                    male_box_border_style
                ),
                male_box_border_color=(
                    male_box_border_color
                ),
                male_box_corner_radius=(
                    male_box_corner_radius
                ),
                male_name_font=(
                    male_name_font
                ),
                male_name_font_size=(
                    male_name_font_size
                ),
                male_name_font_weight=(
                    male_name_font_weight
                ),
                male_name_color=(
                    male_name_color
                ),
                male_name_alignment=(
                    male_name_alignment
                ),
                male_name_line_spacing=(
                    male_name_line_spacing
                ),
                female_name_font=(
                    female_name_font
                ),
                female_name_font_size=(
                    female_name_font_size
                ),
                female_name_font_weight=(
                    female_name_font_weight
                ),
                female_name_color=(
                    female_name_color
                ),
                female_name_alignment=(
                    female_name_alignment
                ),
                female_name_line_spacing=(
                    female_name_line_spacing
                ),
                male_life_font=(
                    male_life_font
                ),
                male_life_font_size=(
                    male_life_font_size
                ),
                male_life_font_weight=(
                    male_life_font_weight
                ),
                male_life_color=(
                    male_life_color
                ),
                male_life_alignment=(
                    male_life_alignment
                ),
                female_life_font=(
                    female_life_font
                ),
                female_life_font_size=(
                    female_life_font_size
                ),
                female_life_font_weight=(
                    female_life_font_weight
                ),
                female_life_color=(
                    female_life_color
                ),
                female_life_alignment=(
                    female_life_alignment
                ),
                male_publication_number_font=(
                    male_publication_number_font
                ),
                male_publication_number_font_size=(
                    male_publication_number_font_size
                ),
                male_publication_number_font_weight=(
                    male_publication_number_font_weight
                ),
                female_publication_number_font=(
                    female_publication_number_font
                ),
                female_publication_number_font_size=(
                    female_publication_number_font_size
                ),
                female_publication_number_font_weight=(
                    female_publication_number_font_weight
                ),
                male_publication_number_color=(
                    male_publication_number_color
                ),
                female_publication_number_color=(
                    female_publication_number_color
                ),
            )
        )

        stylesheet = html[-1]

        html.append(
            "</head>"
        )

        html.append(
            "<body>"
        )

        body_start = len(html)

        routing_by_family_id = {
            family_routing.family_id: family_routing
            for family_routing in routing.families
        }

        chunk_number = 0

        for branch_number, branch in enumerate(
            placement.branches,
            start=1,
        ):

            for chunk in branch.chunks:

                chunk_number += 1

                self._draw_chunk(
                    html=html,
                    chunk=chunk,
                    branch_number=branch_number,
                    chunk_number=chunk_number,
                    chart_x=chart_x,
                    chart_y=chart_y,
                    chart_width=chart_width,
                    chart_height=chart_height,
                    rendered_family_ids=rendered_family_ids,
                    published_person_occurrences=published_person_occurrences,
                    routing_by_family_id=routing_by_family_id,
                    number_visibility=(male_publication_number_visible, female_publication_number_visible),
                )
        body_html = "\n".join(
            html[
                body_start:
            ]
        )
        html.append(
            "</body>"
        )

        html.append(
            "</html>"
        )

        result = HtmlPublication(
            html="\n".join(
                html
            ),
            stylesheet=stylesheet,
            body_html=body_html,
            page_width=page_width,
            page_height=page_height,
            chart_x=chart_x,
            chart_y=chart_y,
            chart_width=chart_width,
            chart_height=chart_height,
            footer_x=footer_area.x,
            footer_y=footer_area.y,
            footer_width=footer_area.width,
            footer_height=footer_area.height,
            family_ids=tuple(
                rendered_family_ids
            ),
            chunk_count=chunk_number,
            person_occurrences=tuple(
                published_person_occurrences
            ),
        )

        #
        # Presentation must preserve the exact Family
        # sequence supplied by PublicationPlacement.
        #

        if result.family_ids != placement.family_ids:

            raise RuntimeError(
                "HTML presentation does not preserve "
                "PublicationPlacement Family order"
            )

        if result.family_count != placement.family_count:

            raise RuntimeError(
                "HTML presentation Family count does not "
                "match PublicationPlacement"
            )

        if (
            result.unique_family_count
            != result.family_count
        ):

            raise RuntimeError(
                "HTML presentation contains duplicate "
                "Family identifiers"
            )

        if result.chunk_count != placement.chunk_count:

            raise RuntimeError(
                "HTML presentation Chart Chunk count does "
                "not match PublicationPlacement"
            )

        return result

    def _style(
        self,
        page_width: float,
        page_height: float,
        page_background_color: str,
        parent_child_line_width: float,
        parent_child_line_style: str,
        parent_child_line_color: str,
        spouse_line_width: float,
        spouse_line_style: str,
        spouse_line_color: str,
        box_padding_top: float,
        box_padding_bottom: float,
        box_padding_left: float,
        box_padding_right: float,
        male_box_background_color: str,
        male_box_border_visible: bool,
        male_box_border_width: float,
        male_box_border_style: str,
        male_box_border_color: str,
        male_box_corner_radius: float,
        female_box_background_color: str,
        female_box_border_visible: bool,
        female_box_border_width: float,
        female_box_border_style: str,
        female_box_border_color: str,
        female_box_corner_radius: float,
        male_name_font: str,
        male_name_font_size: float,
        male_name_font_weight: str,
        male_name_color: str,
        male_name_alignment: str,
        male_name_line_spacing: float,
        female_name_font: str,
        female_name_font_size: float,
        female_name_font_weight: str,
        female_name_color: str,
        female_name_alignment: str,
        female_name_line_spacing: float,
        male_life_font: str,
        male_life_font_size: float,
        male_life_font_weight: str,
        male_life_color: str,
        male_life_alignment: str,
        female_life_font: str,
        female_life_font_size: float,
        female_life_font_weight: str,
        female_life_color: str,
        female_life_alignment: str,
        male_publication_number_font: str,
        male_publication_number_font_size: float,
        male_publication_number_font_weight: str,
        female_publication_number_font: str,
        female_publication_number_font_size: float,
        female_publication_number_font_weight: str,
        male_publication_number_color: str,
        female_publication_number_color: str,
    ) -> str:
        """
        Return the HTML/CSS used by the preview renderer.
        """

        return (
            """
<style>

@font-face {
    font-family: "Scheherazade New";
    src: url("../../resources/fonts/scheherazade-new/ScheherazadeNew-Regular.ttf");
    font-weight: normal;
}

@font-face {
    font-family: "Scheherazade New";
    src: url("../../resources/fonts/scheherazade-new/ScheherazadeNew-Bold.ttf");
    font-weight: bold;
}

@page {
    size: PAGE_WIDTHmm PAGE_HEIGHTmm;
    margin: 0;
}

html,
body {
    margin: 0;
    padding: 0;
}

body {
    background: PAGE_BACKGROUND_COLOR;
}

.page {
    position: relative;

    width: PAGE_WIDTHmm;
    height: PAGE_HEIGHTmm;

    page-break-after: always;

    overflow: hidden;

    background: PAGE_BACKGROUND_COLOR;
}

.page:last-child {
    page-break-after: auto;
}

.chart-area {
    position: absolute;

    box-sizing: border-box;
}

.family-unit {
    position: absolute;

    box-sizing: border-box;
}

.person-box {
    position: absolute;

    box-sizing: border-box;

    display: flex;
    flex-direction: column;

    padding:
        {{BOX_PADDING_TOP}}mm
        {{BOX_PADDING_RIGHT}}mm
        {{BOX_PADDING_BOTTOM}}mm
        {{BOX_PADDING_LEFT}}mm;

    overflow: hidden;

    z-index: 2;
}

.person-box-male {
    background:
        MALE_BOX_BACKGROUND_COLOR;

    border:
        MALE_BOX_BORDER_WIDTHpt
        MALE_BOX_BORDER_STYLE
        MALE_BOX_BORDER_COLOR;

    border-radius:
        {{MALE_BOX_CORNER_RADIUS}}mm;
}

.person-box-female {
    background:
        FEMALE_BOX_BACKGROUND_COLOR;

    border:
        FEMALE_BOX_BORDER_WIDTHpt
        FEMALE_BOX_BORDER_STYLE
        FEMALE_BOX_BORDER_COLOR;

    border-radius:
        {{FEMALE_BOX_CORNER_RADIUS}}mm;
}

.person-id {
    position: absolute;

    top: {{BOX_PADDING_TOP}}mm;
    right: {{BOX_PADDING_RIGHT}}mm;

    direction: ltr;

    line-height: 1;

    white-space: nowrap;
}

.person-box-male .person-id {
    font-family:
        "{{MALE_PUBLICATION_NUMBER_FONT}}";

    font-size:
        {{MALE_PUBLICATION_NUMBER_FONT_SIZE}}pt;

    font-weight:
        {{MALE_PUBLICATION_NUMBER_FONT_WEIGHT}};

    color:
        {{MALE_PUBLICATION_NUMBER_COLOR}};
}

.person-box-female .person-id {
    font-family:
        "{{FEMALE_PUBLICATION_NUMBER_FONT}}";

    font-size:
        {{FEMALE_PUBLICATION_NUMBER_FONT_SIZE}}pt;

    font-weight:
        {{FEMALE_PUBLICATION_NUMBER_FONT_WEIGHT}};
}

.person-name {
    flex: 1;

    min-height: 0;

    display: flex;

    align-items: center;
    justify-content: center;

    direction: rtl;

    overflow: hidden;
}

.person-box-male .person-name {
    font-family:
        "{{MALE_NAME_FONT}}";

    font-size:
        {{MALE_NAME_FONT_SIZE}}pt;

    font-weight:
        {{MALE_NAME_FONT_WEIGHT}};

    color:
        {{MALE_NAME_COLOR}};

    text-align:
        {{MALE_NAME_ALIGNMENT}};

    line-height:
        {{MALE_NAME_LINE_SPACING}};
}

.person-box-female .person-name {
    font-family:
        "{{FEMALE_NAME_FONT}}";

    font-size:
        {{FEMALE_NAME_FONT_SIZE}}pt;

    font-weight:
        {{FEMALE_NAME_FONT_WEIGHT}};

    color:
        {{FEMALE_NAME_COLOR}};

    text-align:
        {{FEMALE_NAME_ALIGNMENT}};

    line-height:
        {{FEMALE_NAME_LINE_SPACING}};
}

.person-life {
    flex: 0 0 auto;

    direction: rtl;

    line-height: 1;

    white-space: nowrap;

    overflow: hidden;
}

.person-box-male .person-life {
    text-align:
        {{MALE_LIFE_ALIGNMENT}};
}

.person-box-female .person-life {
    text-align:
        {{FEMALE_LIFE_ALIGNMENT}};
}

.person-box-male .person-life {
    font-family:
        "{{MALE_LIFE_FONT}}";

    font-size:
        {{MALE_LIFE_FONT_SIZE}}pt;

    font-weight:
        {{MALE_LIFE_FONT_WEIGHT}};

    color:
        {{MALE_LIFE_COLOR}};
}

.person-box-female .person-life {
    font-family:
        "{{FEMALE_LIFE_FONT}}";

    font-size:
        {{FEMALE_LIFE_FONT_SIZE}}pt;

    font-weight:
        {{FEMALE_LIFE_FONT_WEIGHT}};

    color:
        {{FEMALE_LIFE_COLOR}};
}

.relationship-line {
    position: absolute;

    z-index: 1;

    box-sizing: border-box;
}

.relationship-line-horizontal {
    height: 0;
}

.relationship-line-vertical {
    width: 0;
}

.relationship-line-horizontal.relationship-parent_child {
    border-top:
        PARENT_CHILD_LINE_WIDTHpt
        PARENT_CHILD_LINE_STYLE
        PARENT_CHILD_LINE_COLOR;
}

.relationship-line-vertical.relationship-parent_child {
    border-left:
        PARENT_CHILD_LINE_WIDTHpt
        PARENT_CHILD_LINE_STYLE
        PARENT_CHILD_LINE_COLOR;
}

.relationship-line-horizontal.relationship-spouse {
    border-top:
        SPOUSE_LINE_WIDTHpt
        SPOUSE_LINE_STYLE
        SPOUSE_LINE_COLOR;
}

.relationship-line-vertical.relationship-spouse {
    border-left:
        SPOUSE_LINE_WIDTHpt
        SPOUSE_LINE_STYLE
        SPOUSE_LINE_COLOR;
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
            .replace(
                "PAGE_BACKGROUND_COLOR",
                page_background_color,
            )
            .replace(
                "PARENT_CHILD_LINE_WIDTH",
                str(parent_child_line_width),
            )
            .replace(
                "PARENT_CHILD_LINE_STYLE",
                parent_child_line_style,
            )
            .replace(
                "PARENT_CHILD_LINE_COLOR",
                parent_child_line_color,
            )
            .replace(
                "SPOUSE_LINE_WIDTH",
                str(spouse_line_width),
            )
            .replace(
                "SPOUSE_LINE_STYLE",
                spouse_line_style,
            )
            .replace(
                "SPOUSE_LINE_COLOR",
                spouse_line_color,
            )
            .replace(
                "{{BOX_PADDING_LEFT}}",
                str(box_padding_left),
            )
            .replace(
                "{{BOX_PADDING_RIGHT}}",
                str(box_padding_right),
            )
            .replace(
                "{{BOX_PADDING_TOP}}",
                str(box_padding_top),
            )
            .replace(
                "{{BOX_PADDING_BOTTOM}}",
                str(box_padding_bottom),
            )
            #
            # IMPORTANT:
            #
            # FEMALE placeholders must be replaced before
            # MALE placeholders because the string
            # "FEMALE" contains "MALE".
            #

            .replace(
                "FEMALE_BOX_BACKGROUND_COLOR",
                female_box_background_color,
            )
            .replace(
                "FEMALE_BOX_BORDER_WIDTH",
                str(
                    female_box_border_width
                    if female_box_border_visible
                    else 0
                ),
            )
            .replace(
                "FEMALE_BOX_BORDER_STYLE",
                female_box_border_style,
            )
            .replace(
                "FEMALE_BOX_BORDER_COLOR",
                female_box_border_color,
            )
            .replace(
                "{{FEMALE_BOX_CORNER_RADIUS}}",
                str(female_box_corner_radius),
            )
            .replace(
                "MALE_BOX_BACKGROUND_COLOR",
                male_box_background_color,
            )
            .replace(
                "MALE_BOX_BORDER_WIDTH",
                str(
                    male_box_border_width
                    if male_box_border_visible
                    else 0
                ),
            )

            .replace(
                "MALE_BOX_BORDER_STYLE",
                male_box_border_style,
            )
            .replace(
                "MALE_BOX_BORDER_COLOR",
                male_box_border_color,
            )
            .replace(
                "{{MALE_BOX_CORNER_RADIUS}}",
                str(male_box_corner_radius),
            )
            .replace(
                "{{MALE_NAME_FONT}}",
                male_name_font,
            )
            .replace(
                "{{MALE_NAME_FONT_SIZE}}",
                str(male_name_font_size),
            )
            .replace(
                "{{MALE_NAME_FONT_WEIGHT}}",
                male_name_font_weight,
            )
            .replace(
                "{{MALE_NAME_COLOR}}",
                male_name_color,
            )
            .replace(
                "{{MALE_NAME_ALIGNMENT}}",
                male_name_alignment,
            )
            .replace(
                "{{MALE_NAME_LINE_SPACING}}",
                str(male_name_line_spacing),
            )
            .replace(
                "{{FEMALE_NAME_FONT}}",
                female_name_font,
            )
            .replace(
                "{{FEMALE_NAME_FONT_SIZE}}",
                str(female_name_font_size),
            )
            .replace(
                "{{FEMALE_NAME_FONT_WEIGHT}}",
                female_name_font_weight,
            )
            .replace(
                "{{FEMALE_NAME_COLOR}}",
                female_name_color,
            )
            .replace(
                "{{FEMALE_NAME_ALIGNMENT}}",
                female_name_alignment,
            )
            .replace(
                "{{FEMALE_NAME_LINE_SPACING}}",
                str(female_name_line_spacing),
            )
            .replace(
                "{{MALE_LIFE_FONT}}",
                male_life_font,
            )
            .replace(
                "{{MALE_LIFE_FONT_SIZE}}",
                str(male_life_font_size),
            )
            .replace(
                "{{MALE_LIFE_FONT_WEIGHT}}",
                male_life_font_weight,
            )
            .replace(
                "{{MALE_LIFE_COLOR}}",
                male_life_color,
            )
            .replace(
                "{{MALE_LIFE_ALIGNMENT}}",
                male_life_alignment,
            )
            .replace(
                "{{FEMALE_LIFE_FONT}}",
                female_life_font,
            )
            .replace(
                "{{FEMALE_LIFE_FONT_SIZE}}",
                str(female_life_font_size),
            )
            .replace(
                "{{FEMALE_LIFE_FONT_WEIGHT}}",
                female_life_font_weight,
            )
            .replace(
                "{{FEMALE_LIFE_COLOR}}",
                female_life_color,
            )
            .replace(
                "{{FEMALE_LIFE_ALIGNMENT}}",
                female_life_alignment,
            )
            .replace(
                "{{MALE_PUBLICATION_NUMBER_FONT}}",
                male_publication_number_font,
            )
            .replace(
                "{{MALE_PUBLICATION_NUMBER_FONT_SIZE}}",
                str(male_publication_number_font_size),
            )
            .replace(
                "{{MALE_PUBLICATION_NUMBER_FONT_WEIGHT}}",
                male_publication_number_font_weight,
            )
            .replace(
                "{{FEMALE_PUBLICATION_NUMBER_FONT}}",
                female_publication_number_font,
            )
            .replace(
                "{{FEMALE_PUBLICATION_NUMBER_FONT_SIZE}}",
                str(female_publication_number_font_size),
            )
            .replace(
                "{{FEMALE_PUBLICATION_NUMBER_FONT_WEIGHT}}",
                female_publication_number_font_weight,
            )
            .replace(
                "{{MALE_PUBLICATION_NUMBER_COLOR}}",
                male_publication_number_color,
            )
            .replace(
                "{{FEMALE_PUBLICATION_NUMBER_COLOR}}",
                female_publication_number_color,
            )
        )

    def _draw_chunk(
        self,
        html: list[str],
        chunk,
        branch_number: int,
        chunk_number: int,
        chart_x: float,
        chart_y: float,
        chart_width: float,
        chart_height: float,
        rendered_family_ids: list[str],
        published_person_occurrences: list[
            PublishedPersonOccurrence
        ],
        routing_by_family_id: dict,
        number_visibility: tuple[bool, bool],
    ) -> None:
        """
        Render one Chart Chunk as one physical page.
        """

        html.append(
            (
                f'<section class="page" '
                f'data-branch-number="{branch_number}" '
                f'data-chunk-number="{chunk_number}">'
            )
        )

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
            "</div>"
        )

        for row in chunk.rows:

            for family in row.families:

                self._draw_family(
                    html=html,
                    placement=family,
                    routing=(
                        routing_by_family_id[
                            family.family.publication_id
                        ]
                    ),
                    rendered_family_ids=rendered_family_ids,
                    published_person_occurrences=published_person_occurrences,
                    number_visibility=number_visibility,
                )

        html.append(
            "</section>"
        )

    def _draw_family(
        self,
        html: list[str],
        placement,
        routing,
        rendered_family_ids: list[str],
        published_person_occurrences: list[
            PublishedPersonOccurrence
        ],
        number_visibility: tuple[bool, bool],
    ) -> None:
        """
        Render one Family Unit.
        """

        family_id = (
            placement.family.publication_id
        )

        if routing.family_id != family_id:

            raise ValueError(
                "FamilyRouting does not match "
                "FamilyUnitPlacement"
            )

        rendered_family_ids.append(
            family_id
        )

        html.append(
            (
                f'<div '
                f'class="family-unit" '
                f'data-family-id="{escape(family_id)}" '
                f'style="'
                f'left:{placement.x}mm;'
                f'top:{placement.y}mm;'
                f'width:{placement.width}mm;'
                f'height:{placement.height}mm;'
                f'">'
            )
        )

        html.append(
            "</div>"
        )

        self._draw_routing(
            html=html,
            routing=routing,
        )

        self._draw_person(
            html=html,
            placement=placement.husband,
            number_visibility=number_visibility,
            published_person_occurrences=(
                published_person_occurrences
            ),
        )

        self._draw_person(
            html=html,
            placement=placement.wife,
            number_visibility=number_visibility,
            published_person_occurrences=(
                published_person_occurrences
            ),
        )

        for child in placement.children:

            self._draw_person(
                html=html,
                placement=child,
                number_visibility=number_visibility,
                published_person_occurrences=(
                    published_person_occurrences
                ),
            )

    def _draw_routing(
        self,
        html: list[str],
        routing,
    ) -> None:
        """
        Render already-calculated orthogonal
        relationship-routing segments.
        """

        for path in routing.paths:

            for segment in path.segments:

                start = segment.start
                end = segment.end

                if start.y == end.y:

                    left = min(
                        start.x,
                        end.x,
                    )

                    width = abs(
                        end.x
                        - start.x
                    )

                    html.append(
                        (
                            f'<div '
                            f'class="relationship-line '
                            f'relationship-line-horizontal '
                            f'relationship-{path.relationship_type.lower()}" '
                            f'style="'
                            f'left:{left}mm;'
                            f'top:{start.y}mm;'
                            f'width:{width}mm;'
                            f'">'
                            f'</div>'
                        )
                    )

                elif start.x == end.x:

                    top = min(
                        start.y,
                        end.y,
                    )

                    height = abs(
                        end.y
                        - start.y
                    )

                    html.append(
                        (
                            f'<div '
                            f'class="relationship-line '
                            f'relationship-line-vertical '
                            f'relationship-{path.relationship_type.lower()}" '
                            f'style="'
                            f'left:{start.x}mm;'
                            f'top:{top}mm;'
                            f'height:{height}mm;'
                            f'">'
                            f'</div>'
                        )
                    )

                else:

                    raise ValueError(
                        "Relationship routing segment "
                        "is not orthogonal"
                    )

    def _draw_person(
        self,
        html: list[str],
        placement,
        published_person_occurrences: list[
            PublishedPersonOccurrence
        ],
        number_visibility: tuple[bool, bool],
    ) -> None:
        """
        Render one Person Box.
        """

        published_person_occurrences.append(
            PublishedPersonOccurrence(
                person_id=placement.person.publication_id,
                destination_id=placement.destination_id,
            )
        )

        content = (
            self._content_formatter.format(
                placement.person
            )
        )

        if placement.person.sex == "M":

            variant_class = (
                "person-box-male"
            )

        elif placement.person.sex == "F":

            variant_class = (
                "person-box-female"
            )

        else:

            raise ValueError(
                "Unsupported Person sex for "
                "Person Box presentation"
            )

        html.append(
            (
                f'<div '
                f'id="{escape(placement.destination_id)}" '
                f'class="person-box {variant_class}" '
                f'data-person-id="'
                f'{escape(content.publication_id)}" '
                f'style="'
                f'left:{placement.x}mm;'
                f'top:{placement.y}mm;'
                f'width:{placement.width}mm;'
                f'height:{placement.height}mm;'
                f'">'
            )
        )

        if number_visibility[0 if placement.person.sex == "M" else 1]:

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
