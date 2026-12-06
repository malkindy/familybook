"""
Family Book Layout Subsystem

HTML Publication Presenter.

Adapts resolved Theme properties and approved Layout
geometry to the existing HtmlPublicationRenderer.

This component contains presentation adaptation only.
It performs no genealogy analysis, placement, routing,
persistence, web behaviour, or Prince execution.
"""
from familybook.layout.geometry.publication_placement import (
    PublicationPlacement,
)

from familybook.layout.geometry.chart_area import (
    ChartArea,
)

from familybook.layout.routing.publication_routing import (
    PublicationRouting,
)

from familybook.layout.presentation.html_publication import (
    HtmlPublication,
)

from familybook.layout.presentation.html_publication_renderer import (
    HtmlPublicationRenderer,
)

from familybook.production.render_stroke_capture import (
    render_with_stroke_capture,
)

class HtmlPublicationPresenter:
    """
    Present an approved Layout result as HTML.
    """

    def present(
        self,
        placement: PublicationPlacement,
        routing: PublicationRouting,
        page_width: float,
        page_height: float,
        chart_area: ChartArea,
        footer_area,
        theme_properties,
        capture_strokes: bool = False,
    ):
        """
        Present an approved Layout result as HTML using
        resolved Theme properties.
        """

        values = {}

        for property_value in theme_properties:

            if property_value.value_decimal is not None:
                value = property_value.value_decimal

            elif property_value.value_integer is not None:
                value = property_value.value_integer

            elif property_value.value_boolean is not None:
                value = property_value.value_boolean

            else:
                value = property_value.value_text

            values[
                property_value.code
            ] = value
            
        render_kwargs = dict(
            placement=placement,
            routing=routing,
            page_width=page_width,
            page_height=page_height,
            page_background_color=str(
                values[
                    "PAGE.BACKGROUND_COLOR"
                ]
            ),
            chart_x=float(
                chart_area.x
            ),
            chart_y=float(
                chart_area.y
            ),
            chart_width=float(
                chart_area.width
            ),
            chart_height=float(
                chart_area.height
            ),
            parent_child_line_width=float(
                values[
                    "RELATIONSHIP_LINES.PARENT_CHILD.WIDTH"
                ]
            ),
            parent_child_line_style=str(
                values[
                    "RELATIONSHIP_LINES.PARENT_CHILD.STYLE"
                ]
            ),
            parent_child_line_color=str(
                values[
                    "RELATIONSHIP_LINES.PARENT_CHILD.COLOR"
                ]
            ),
            spouse_line_width=float(
                values[
                    "RELATIONSHIP_LINES.SPOUSE.WIDTH"
                ]
            ),
            spouse_line_style=str(
                values[
                    "RELATIONSHIP_LINES.SPOUSE.STYLE"
                ]
            ),
            spouse_line_color=str(
                values[
                    "RELATIONSHIP_LINES.SPOUSE.COLOR"
                ]
            ),
                        box_padding_top=float(
                values["PERSON_BOX.PADDING_TOP"]
            ),
            box_padding_bottom=float(
                values["PERSON_BOX.PADDING_BOTTOM"]
            ),
            box_padding_left=float(
                values["PERSON_BOX.PADDING_LEFT"]
            ),
            box_padding_right=float(
                values["PERSON_BOX.PADDING_RIGHT"]
            ),

            male_box_background_color=str(
                values["PERSON_BOX.MALE.BACKGROUND_COLOR"]
            ),
            male_box_border_visible=bool(
                values["PERSON_BOX.MALE.BORDER_VISIBLE"]
            ),
            male_box_border_width=float(
                values["PERSON_BOX.MALE.BORDER_WIDTH"]
            ),
            male_box_border_style=str(
                values["PERSON_BOX.MALE.BORDER_STYLE"]
            ),
            male_box_border_color=str(
                values["PERSON_BOX.MALE.BORDER_COLOR"]
            ),
            male_box_corner_radius=float(
                values["PERSON_BOX.MALE.BORDER_CORNER_RADIUS"]
            ),

            female_box_background_color=str(
                values["PERSON_BOX.FEMALE.BACKGROUND_COLOR"]
            ),
            female_box_border_visible=bool(
                values["PERSON_BOX.FEMALE.BORDER_VISIBLE"]
            ),
            female_box_border_width=float(
                values["PERSON_BOX.FEMALE.BORDER_WIDTH"]
            ),
            female_box_border_style=str(
                values["PERSON_BOX.FEMALE.BORDER_STYLE"]
            ),
            female_box_border_color=str(
                values["PERSON_BOX.FEMALE.BORDER_COLOR"]
            ),
            female_box_corner_radius=float(
                values["PERSON_BOX.FEMALE.BORDER_CORNER_RADIUS"]
            ),
            male_name_font=str(
                values["PERSON_BOX.MALE.NAME_FONT"]
            ),
            male_name_font_size=float(
                values["PERSON_BOX.MALE.NAME_FONT_SIZE"]
            ),
            male_name_font_weight=str(
                values["PERSON_BOX.MALE.NAME_FONT_WEIGHT"]
            ),
            male_name_color=str(
                values["PERSON_BOX.MALE.NAME_COLOR"]
            ),
            male_name_alignment=str(
                values["PERSON_BOX.MALE.NAME_ALIGNMENT"]
            ),
            male_name_line_spacing=float(
                values["PERSON_BOX.MALE.NAME_LINE_SPACING"]
            ),

            female_name_font=str(
                values["PERSON_BOX.FEMALE.NAME_FONT"]
            ),
            female_name_font_size=float(
                values["PERSON_BOX.FEMALE.NAME_FONT_SIZE"]
            ),
            female_name_font_weight=str(
                values["PERSON_BOX.FEMALE.NAME_FONT_WEIGHT"]
            ),
            female_name_color=str(
                values["PERSON_BOX.FEMALE.NAME_COLOR"]
            ),
            female_name_alignment=str(
                values["PERSON_BOX.FEMALE.NAME_ALIGNMENT"]
            ),
            female_name_line_spacing=float(
                values["PERSON_BOX.FEMALE.NAME_LINE_SPACING"]
            ),
                        male_life_font=str(
                values["PERSON_BOX.MALE.LIFE_FONT"]
            ),
            male_life_font_size=float(
                values["PERSON_BOX.MALE.LIFE_FONT_SIZE"]
            ),
            male_life_font_weight=str(
                values["PERSON_BOX.MALE.LIFE_FONT_WEIGHT"]
            ),
            male_life_color=str(
                values["PERSON_BOX.MALE.LIFE_COLOR"]
            ),
            male_life_alignment=str(
                values["PERSON_BOX.MALE.LIFE_ALIGNMENT"]
            ),

            female_life_font=str(
                values["PERSON_BOX.FEMALE.LIFE_FONT"]
            ),
            female_life_font_size=float(
                values["PERSON_BOX.FEMALE.LIFE_FONT_SIZE"]
            ),
            female_life_font_weight=str(
                values["PERSON_BOX.FEMALE.LIFE_FONT_WEIGHT"]
            ),
            female_life_color=str(
                values["PERSON_BOX.FEMALE.LIFE_COLOR"]
            ),
            female_life_alignment=str(
                values["PERSON_BOX.FEMALE.LIFE_ALIGNMENT"]
            ),
            male_publication_number_visible=bool(
                values.get(
                    "PERSON_BOX.MALE.PUBLICATION_NUMBER_VISIBLE",
                    values.get("PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_VISIBLE", True),
                )
            ),
            female_publication_number_visible=bool(
                values.get(
                    "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_VISIBLE",
                    values.get("PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_VISIBLE", True),
                )
            ),
            male_publication_number_font=str(
                values[
                    "PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT"
                ]
            ),
            male_publication_number_font_size=float(
                values[
                    "PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT_SIZE"
                ]
            ),
            male_publication_number_font_weight=str(
                values[
                    "PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT_WEIGHT"
                ]
            ),
            male_publication_number_color=str(
                values[
                    "PERSON_BOX.MALE.PUBLICATION_NUMBER_COLOR"
                ]
            ),

            female_publication_number_font=str(
                values[
                    "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT"
                ]
            ),
            female_publication_number_font_size=float(
                values[
                    "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT_SIZE"
                ]
            ),
            female_publication_number_font_weight=str(
                values[
                    "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT_WEIGHT"
                ]
            ),
            female_publication_number_color=str(
                values[
                    "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_COLOR"
                ]
            ),
            footer_area=footer_area,
        )

        renderer = HtmlPublicationRenderer()
        if capture_strokes:
            return render_with_stroke_capture(renderer, **render_kwargs)
        return renderer.render(**render_kwargs)
