"""
Layout Application Services.

This module provides application-level services for the
Family Book Layout subsystem.

Application services expose layout capabilities to external
clients, such as the web application, while preserving the
boundaries of the underlying Project and Layout components.
"""

from familybook.db.project import (
    Project,
)

from familybook.layout.engine import (
    LayoutEngine,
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

from familybook.layout.geometry.chart_area_calculator import (
    ChartAreaCalculator,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.analysis.geometry_configuration import (
    GeometryConfiguration,
)

from familybook.layout.analysis.geometry_scenario import (
    GeometryScenario,
)

from familybook.layout.analysis.geometry_scenario_analyzer import (
    GeometryScenarioAnalyzer,
)

from familybook.layout.analysis.layout_analysis_report import (
    LayoutAnalysisReport,
    OversizedFamily,
)

from familybook.layout.analysis.layout_analyzer import (
    LayoutAnalyzer,
)

from familybook.layout.presentation.layout_publication_generator import (
    LayoutPublicationGenerator,
)

from familybook.layout.presentation.layout_pdf_preview import (
    LayoutPdfPreview,
)

class LayoutService:
    """
    Application services for Family Book layout.
    """

    def __init__(
    self,
    project: Project | None = None,
) -> None:
        """
        Initialize the Layout service.
        """

        self._project = project or Project()

    def build_publication(
        self,
        project_name: str,
    ):
        """
        Build the Publication Graph for the
        specified Family Book project.
        """

        self._project.open_project(
            project_name
        )

        try:

            data = (
                self._project
                .get_publication_graph_data()
            )

            return LayoutEngine().build(
                data
            )

        finally:

            self._project.close_project()

    def generate_publication(
        self,
        project_name: str,
        page_side: str = "RIGHT",
        capture_strokes: bool = False,
    ):
        """
        Generate the complete Layout publication result for
        the specified Family Book project.
        """

        self._project.open_project(
            project_name
        )

        try:

            data = (
                self._project
                .get_publication_graph_data()
            )

            theme_properties = (
                self._project
                .load_current_theme_properties()
            )

            return (
                LayoutPublicationGenerator().generate(
                    data=data,
                    theme_properties=theme_properties,
                    page_side=page_side,
                    capture_strokes=capture_strokes,
                )
            )

        finally:

            self._project.close_project()
            
    def generate_html_preview(
        self,
        project_name: str,
        page_side: str = "RIGHT",
    ):
        """
        Generate the complete HTML Layout preview for
        the specified Family Book project.
        """

        self._project.open_project(
            project_name
        )

        try:

            data = (
                self._project
                .get_publication_graph_data()
            )

            theme_properties = (
                self._project
                .load_current_theme_properties()
            )

            return (
                LayoutPublicationGenerator().generate(
                    data=data,
                    theme_properties=theme_properties,
                    page_side=page_side,
                )
            )

        finally:

            self._project.close_project()

    def generate_pdf_preview(
        self,
        project_name: str,
        page_side: str = "RIGHT",
    ):
        """
        Generate the current Layout preview as PDF.
        """

        rendered = self.generate_html_preview(
            project_name,
            page_side,
        )

        return LayoutPdfPreview().generate(
            rendered
        )

    def pdf_preview_exists(
        self,
    ) -> bool:
        """
        Return whether a current Layout PDF preview
        is available.
        """

        return LayoutPdfPreview().exists()

    def get_pdf_preview_file(
        self,
    ):
        """
        Return the current Layout PDF preview file.
        """

        return LayoutPdfPreview().file()

    def load_current_theme_properties(
        self,
        project_name: str,
    ):
        """
        Load the current Theme properties for the
        specified Family Book project.
        """

        self._project.open_project(
            project_name
        )

        try:

            return (
                self._project
                .load_current_theme_properties()
            )

        finally:

            self._project.close_project()
            
    def calculate_chart_area(
        self,
        project_name: str,
        page_side: str,
    ):
        """
        Calculate the drawable Chart Area for the
        specified Family Book project using its
        current Theme parameters.
        """

        properties = (
            self.load_current_theme_properties(
                project_name
            )
        )

        values = {}

        for property_value in properties:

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

        return calculator.calculate(
            page_width=values[
                "PAGE.WIDTH"
            ],
            page_height=values[
                "PAGE.HEIGHT"
            ],
            orientation=values[
                "PAGE.ORIENTATION"
            ],
            page_side=page_side,
            margin_top=values[
                "PAGE.MARGIN_TOP"
            ],
            margin_bottom=values[
                "PAGE.MARGIN_BOTTOM"
            ],
            margin_inside=values[
                "PAGE.MARGIN_INSIDE"
            ],
            margin_outside=values[
                "PAGE.MARGIN_OUTSIDE"
            ],
            header_height=values[
                "PAGE.HEADER_HEIGHT"
            ],
            footer_height=values[
                "PAGE.FOOTER_HEIGHT"
            ],
            content_padding=values[
                "PAGE.CONTENT_PADDING"
            ],
            chart_margin_top=values[
                "CHART.MARGIN_TOP"
            ],
            chart_margin_bottom=values[
                "CHART.MARGIN_BOTTOM"
            ],
            chart_margin_left=values[
                "CHART.MARGIN_LEFT"
            ],
            chart_margin_right=values[
                "CHART.MARGIN_RIGHT"
            ],
            chart_padding_top=values[
                "CHART.PADDING_TOP"
            ],
            chart_padding_bottom=values[
                "CHART.PADDING_BOTTOM"
            ],
            chart_padding_left=values[
                "CHART.PADDING_LEFT"
            ],
            chart_padding_right=values[
                "CHART.PADDING_RIGHT"
            ],
        )

    def calculate_margin_area(
        self,
        project_name: str,
        page_side: str,
    ):
        """
        Calculate the page Margin Area for the
        specified Family Book project using its
        current Theme parameters.
        """

        properties = (
            self.load_current_theme_properties(
                project_name
            )
        )

        values = {}

        for property_value in properties:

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

        return calculator.calculate_margin_area(
            page_width=values[
                "PAGE.WIDTH"
            ],
            page_height=values[
                "PAGE.HEIGHT"
            ],
            orientation=values[
                "PAGE.ORIENTATION"
            ],
            page_side=page_side,
            margin_top=values[
                "PAGE.MARGIN_TOP"
            ],
            margin_bottom=values[
                "PAGE.MARGIN_BOTTOM"
            ],
            margin_inside=values[
                "PAGE.MARGIN_INSIDE"
            ],
            margin_outside=values[
                "PAGE.MARGIN_OUTSIDE"
            ],
        )

    def calculate_header_footer_areas(
        self,
        project_name: str,
        page_side: str,
    ):
        """
        Calculate the Header and Footer areas for
        the specified Family Book project.
        """

        properties = (
            self.load_current_theme_properties(
                project_name
            )
        )

        values = {}

        for property_value in properties:

            if property_value.value_decimal is not None:
                value = property_value.value_decimal

            elif property_value.value_integer is not None:
                value = property_value.value_integer

            elif property_value.value_boolean is not None:
                value = property_value.value_boolean

            else:
                value = property_value.value_text

            values[property_value.code] = value

        calculator = ChartAreaCalculator()

        margin_area = calculator.calculate_margin_area(
            page_width=values["PAGE.WIDTH"],
            page_height=values["PAGE.HEIGHT"],
            orientation=values["PAGE.ORIENTATION"],
            page_side=page_side,
            margin_top=values["PAGE.MARGIN_TOP"],
            margin_bottom=values["PAGE.MARGIN_BOTTOM"],
            margin_inside=values["PAGE.MARGIN_INSIDE"],
            margin_outside=values["PAGE.MARGIN_OUTSIDE"],
        )

        header_area = calculator.calculate_header_area(
            margin_area=margin_area,
            header_height=values[
                "PAGE.HEADER_HEIGHT"
            ],
        )

        footer_area = calculator.calculate_footer_area(
            margin_area=margin_area,
            footer_height=values[
                "PAGE.FOOTER_HEIGHT"
            ],
        )

        return header_area, footer_area

    def analyze_branches(
        self,
        publication,
    ):
        """
        Analyze the Publication Graph into
        connected genealogical Branches.
        """

        return BranchAnalyzer().analyze(
            publication
        )

    def select_root_family(
        self,
        branch,
    ):
        """
        Select the structural Root Family for
        the specified Branch.
        """

        depths = GenerationDepthAnalyzer().analyze(
            branch
        )

        return RootFamilySelector().select(
            branch,
            depths,
        )

    def traverse_generations(
        self,
        branch,
        root_family,
    ):
        """
        Traverse the Branch using the
        occurrence-based generation model.
        """

        return GenerationTraversal().traverse(
            branch,
            root_family,
        )

    def analyze_layout(
        self,
        project_name: str,
        page_side: str = "RIGHT",
        scenarios: tuple[
            GeometryScenario,
            ...,
        ] = (),
    ) -> LayoutAnalysisReport:
        """
        Produce one consolidated Layout Analysis Report.

        The report contains:

        - the current Theme geometry;
        - factual Publication statistics;
        - Family geometry statistics;
        - current Chart Chunk packing statistics;
        - oversized Family Units; and
        - optional alternative geometry scenario results.

        Alternative scenarios are diagnostic only and
        never modify the current Theme.
        """

        publication = self.build_publication(
            project_name
        )

        branches = self.analyze_branches(
            publication
        )

        theme_values = self._theme_value_map(
            project_name
        )

        chart_area = self.calculate_chart_area(
            project_name,
            page_side,
        )

        current_geometry = GeometryScenario(
            name="Current Geometry",

            chart_width=float(
                chart_area.width
            ),

            chart_height=float(
                chart_area.height
            ),

            box_width=float(
                theme_values[
                    "PERSON_BOX.WIDTH"
                ]
            ),

            box_height=float(
                theme_values[
                    "PERSON_BOX.HEIGHT"
                ]
            ),

            spouse_gap=float(
                theme_values[
                    "CHART.SPOUSE_GAP"
                ]
            ),

            sibling_gap=float(
                theme_values[
                    "CHART.SIBLING_GAP"
                ]
            ),

            generation_gap=float(
                theme_values[
                    "CHART.GENERATION_GAP"
                ]
            ),

            child_row_gap=float(
                theme_values[
                    "CHART.CHILD_ROW_GAP"
                ]
            ),
            child_row_routing_corridor=float(
                theme_values[
                    "CHART.CHILD_ROW_ROUTING_CORRIDOR"
                ]
            ),
            family_gap=float(
                theme_values[
                    "CHART.FAMILY_GAP"
                ]
            ),
        )

        geometry_configuration = GeometryConfiguration(
            chart_width=(
                current_geometry.chart_width
            ),
            chart_height=(
                current_geometry.chart_height
            ),
            box_width=(
                current_geometry.box_width
            ),
            box_height=(
                current_geometry.box_height
            ),
            spouse_gap=(
                current_geometry.spouse_gap
            ),
            sibling_gap=(
                current_geometry.sibling_gap
            ),
            generation_gap=(
                current_geometry.generation_gap
            ),
            child_row_gap=(
                current_geometry.child_row_gap
            ),
            child_row_routing_corridor=(
                current_geometry.child_row_routing_corridor
            ),
        )

        layout_profile = LayoutAnalyzer().analyze(
            publication=publication,
            geometry_configuration=(
                geometry_configuration
            ),
        )

        scenario_analyzer = (
            GeometryScenarioAnalyzer()
        )

        current_packing = (
            scenario_analyzer.analyze(
                publication=publication,
                branches=branches,
                root_selector=(
                    self.select_root_family
                ),
                scenario=current_geometry,
            )
        )

        oversized_families = (
            self._find_oversized_families(
                publication=publication,
                geometry=current_geometry,
            )
        )

        scenario_results = tuple(
            scenario_analyzer.analyze(
                publication=publication,
                branches=branches,
                root_selector=(
                    self.select_root_family
                ),
                scenario=scenario,
            )
            for scenario in scenarios
        )

        return LayoutAnalysisReport(
            current_geometry=current_geometry,
            layout_profile=layout_profile,
            current_packing=current_packing,
            oversized_families=(
                oversized_families
            ),
            scenario_results=(
                scenario_results
            ),
        )

    def _theme_value_map(
        self,
        project_name: str,
    ) -> dict[
        str,
        object,
    ]:
        """
        Convert the current Theme property records into
        a property-code/value mapping.
        """

        properties = (
            self.load_current_theme_properties(
                project_name
            )
        )

        values = {}

        for property_value in properties:

            if (
                property_value.value_decimal
                is not None
            ):

                value = (
                    property_value.value_decimal
                )

            elif (
                property_value.value_integer
                is not None
            ):

                value = (
                    property_value.value_integer
                )

            elif (
                property_value.value_boolean
                is not None
            ):

                value = (
                    property_value.value_boolean
                )

            else:

                value = (
                    property_value.value_text
                )

            values[
                property_value.code
            ] = value

        return values

    def _find_oversized_families(
        self,
        publication,
        geometry: GeometryScenario,
    ) -> tuple[
        OversizedFamily,
        ...,
    ]:
        """
        Identify Family Units that cannot fit within one
        Chart Chunk under the supplied geometry.
        """

        analyzer = FamilyGeometryAnalyzer()

        oversized = []

        for family in (
            publication.families.values()
        ):

            profile = analyzer.analyze(
                family=family,
                chart_width=(
                    geometry.chart_width
                ),
                chart_height=(
                    geometry.chart_height
                ),
                box_width=(
                    geometry.box_width
                ),
                box_height=(
                    geometry.box_height
                ),
                spouse_gap=(
                    geometry.spouse_gap
                ),
                sibling_gap=(
                    geometry.sibling_gap
                ),
                generation_gap=(
                    geometry.generation_gap
                ),
                child_row_gap=(
                    geometry.child_row_gap
                ),
                child_row_routing_corridor=(
                    geometry.child_row_routing_corridor
                ),
            )

            if (
                profile.fits_single_chart_chunk
            ):

                continue

            oversized.append(
                OversizedFamily(
                    family_id=(
                        family.publication_id
                    ),

                    spouse_1_name=(
                        family.father.display_name
                        if family.father
                        is not None
                        else None
                    ),

                    spouse_2_name=(
                        family.mother.display_name
                        if family.mother
                        is not None
                        else None
                    ),

                    child_count=(
                        len(family.children)
                    ),

                    required_width=(
                        profile.required_width
                    ),

                    required_height=(
                        profile.required_height
                    ),

                    available_width=(
                        geometry.chart_width
                    ),

                    available_height=(
                        geometry.chart_height
                    ),
                )
            )

        return tuple(
            oversized
        )