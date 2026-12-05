"""
Family Book Layout Subsystem

Layout Publication Generator.

Coordinates the complete existing Layout pipeline and
returns the finished HTML Layout presentation.

This component performs orchestration only.
It does not own persistence, web behaviour, publication
assembly, or Prince rendering.
"""
from familybook.db.contracts import (
    PublicationGraphDataResult,
)

from familybook.layout.presentation.html_publication import (
    HtmlPublication,
)

from familybook.layout.publication.builder import (
    PublicationBuilder,
)

from familybook.layout.structure.branch_analyzer import (
    BranchAnalyzer,
)

from familybook.layout.structure.generation_depth_analyzer import (
    GenerationDepthAnalyzer,
)

from familybook.layout.structure.root_family_selector import (
    RootFamilySelector,
)

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
)

from familybook.layout.structure.family_stream_builder import (
    FamilyStreamBuilder,
)

from familybook.layout.geometry.chart_area_calculator import (
    ChartAreaCalculator,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.publication_placer import (
    PublicationPlacer,
)

from familybook.layout.routing.publication_router import (
    PublicationRouter,
)

from familybook.layout.presentation.html_publication_presenter import (
    HtmlPublicationPresenter,
)

class LayoutPublicationGenerator:
    """
    Generate the complete HTML Layout publication.
    """

    def generate(
        self,
        data: PublicationGraphDataResult,
        theme_properties,
        page_side: str = "RIGHT",
        capture_strokes: bool = False,
    ):
        """
        Generate the complete HTML Layout publication
        from normalized publication data and resolved
        Theme properties.
        """

        publication = (
            PublicationBuilder().build_from_data(
                data
            )
        )
        
        branches = (
            BranchAnalyzer().analyze(
                publication
            )
        )
        
        streams = []

        for branch in branches:

            depths = (
                GenerationDepthAnalyzer().analyze(
                    branch
                )
            )

            root_family = (
                RootFamilySelector().select(
                    branch,
                    depths,
                )
            )

            generation_index = (
                GenerationTraversal().traverse(
                    branch,
                    root_family,
                )
            )

            stream = (
                FamilyStreamBuilder().build(
                    root_family=root_family,
                    generation_index=generation_index,
                    families=publication.families,
                )
            )

            streams.append(
                stream
            )
            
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
            
        calculator = ChartAreaCalculator()

        effective_page_size = (
            calculator.effective_page_size(
                page_width=float(
                    values["PAGE.WIDTH"]
                ),
                page_height=float(
                    values["PAGE.HEIGHT"]
                ),
                orientation=str(
                    values["PAGE.ORIENTATION"]
                ),
            )
        )

        margin_area = calculator.calculate_margin_area(
            page_width=float(
                values["PAGE.WIDTH"]
            ),
            page_height=float(
                values["PAGE.HEIGHT"]
            ),
            orientation=str(
                values["PAGE.ORIENTATION"]
            ),
            page_side=page_side,
            margin_top=float(
                values["PAGE.MARGIN_TOP"]
            ),
            margin_bottom=float(
                values["PAGE.MARGIN_BOTTOM"]
            ),
            margin_inside=float(
                values["PAGE.MARGIN_INSIDE"]
            ),
            margin_outside=float(
                values["PAGE.MARGIN_OUTSIDE"]
            ),
        )

        footer_area = calculator.calculate_footer_area(
            margin_area=margin_area,
            footer_height=float(
                values["PAGE.FOOTER_HEIGHT"]
            ),
        )

        chart_area = calculator.calculate(
            page_width=float(
                values["PAGE.WIDTH"]
            ),
            page_height=float(
                values["PAGE.HEIGHT"]
            ),
            orientation=str(
                values["PAGE.ORIENTATION"]
            ),
            page_side=page_side,
            margin_top=float(
                values["PAGE.MARGIN_TOP"]
            ),
            margin_bottom=float(
                values["PAGE.MARGIN_BOTTOM"]
            ),
            margin_inside=float(
                values["PAGE.MARGIN_INSIDE"]
            ),
            margin_outside=float(
                values["PAGE.MARGIN_OUTSIDE"]
            ),
            header_height=float(
                values["PAGE.HEADER_HEIGHT"]
            ),
            footer_height=float(
                values["PAGE.FOOTER_HEIGHT"]
            ),
            content_padding=float(
                values["PAGE.CONTENT_PADDING"]
            ),
            chart_margin_top=float(
                values["CHART.MARGIN_TOP"]
            ),
            chart_margin_bottom=float(
                values["CHART.MARGIN_BOTTOM"]
            ),
            chart_margin_left=float(
                values["CHART.MARGIN_LEFT"]
            ),
            chart_margin_right=float(
                values["CHART.MARGIN_RIGHT"]
            ),
            chart_padding_top=float(
                values["CHART.PADDING_TOP"]
            ),
            chart_padding_bottom=float(
                values["CHART.PADDING_BOTTOM"]
            ),
            chart_padding_left=float(
                values["CHART.PADDING_LEFT"]
            ),
            chart_padding_right=float(
                values["CHART.PADDING_RIGHT"]
            ),
        )
        
        chart_width = float(
            chart_area.width
        )

        chart_height = float(
            chart_area.height
        )

        box_width = float(
            values["PERSON_BOX.WIDTH"]
        )

        box_height = float(
            values["PERSON_BOX.HEIGHT"]
        )

        spouse_gap = float(
            values["CHART.SPOUSE_GAP"]
        )

        sibling_gap = float(
            values["CHART.SIBLING_GAP"]
        )

        generation_gap = float(
            values["CHART.GENERATION_GAP"]
        )

        child_row_gap = float(
            values["CHART.CHILD_ROW_GAP"]
        )

        child_row_routing_corridor = float(
            values[
                "CHART.CHILD_ROW_ROUTING_CORRIDOR"
            ]
        )

        family_gap = float(
            values["CHART.FAMILY_GAP"]
        )

        analyzer = FamilyGeometryAnalyzer()

        branch_profiles = tuple(
            tuple(
                analyzer.analyze(
                    family=family,
                    chart_width=chart_width,
                    chart_height=chart_height,
                    box_width=box_width,
                    box_height=box_height,
                    spouse_gap=spouse_gap,
                    sibling_gap=sibling_gap,
                    generation_gap=generation_gap,
                    child_row_gap=child_row_gap,
                    child_row_routing_corridor=(
                        child_row_routing_corridor
                    ),
                )
                for family in stream.families
            )
            for stream in streams
        )
        
        placement = (
            PublicationPlacer().place(
                branch_profiles=branch_profiles,
                families=publication.families,
                chart_x=float(
                    chart_area.x
                ),
                chart_y=float(
                    chart_area.y
                ),
                chart_width=chart_width,
                chart_height=chart_height,
                box_width=box_width,
                box_height=box_height,
                spouse_gap=spouse_gap,
                sibling_gap=sibling_gap,
                generation_gap=generation_gap,
                child_row_gap=child_row_gap,
                child_row_routing_corridor=(
                    child_row_routing_corridor
                ),
                family_gap=family_gap,
            )
        )

        routing = (
            PublicationRouter().route(
                placement
            )
        )
        
        return HtmlPublicationPresenter().present(
            placement=placement,
            routing=routing,
            page_width=float(
                effective_page_size.width
            ),
            page_height=float(
                effective_page_size.height
            ),
            chart_area=chart_area,
            footer_area=footer_area,
            theme_properties=theme_properties,
            capture_strokes=capture_strokes,
        )        