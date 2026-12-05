"""
Family Book Web Application.

Tree Workspace Routes.
"""

from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    send_file,
)

from familybook.application.layout.layout_service import (
    LayoutService,
)

trees = Blueprint(
    "trees",
    __name__,
    url_prefix="/trees",
)


@trees.route("/")
def index():

    current_project = session.get(
        "current_project"
    )

    tree_analysis = session.get(
        "tree_analysis"
    )

    layout_analysis = session.get(
    "layout_analysis"
    )

    page_preview = None

    pdf_preview_available = False

    if current_project is not None:

        service = LayoutService()
        pdf_preview_available = (
            service.pdf_preview_exists()
        )
        #
        # Theme access already established through
        # LayoutService.
        #

        properties = (
            service.load_current_theme_properties(
                current_project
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

        orientation = values[
            "PAGE.ORIENTATION"
        ]

        page_width = values[
            "PAGE.WIDTH"
        ]

        page_height = values[
            "PAGE.HEIGHT"
        ]

        if orientation.upper() == "LANDSCAPE":

            effective_width = page_height
            effective_height = page_width

        else:

            effective_width = page_width
            effective_height = page_height

        #
        # V1 Arabic Family Book preview.
        # First preview uses a right-hand page.
        #

        page_side = "RIGHT"

        chart_area = (
            service.calculate_chart_area(
                current_project,
                page_side,
            )
        )
        
        margin_area = (
            service.calculate_margin_area(
                current_project,
                page_side,
            )
        )

        (
            header_area,
            footer_area,
        ) = (
            service.calculate_header_footer_areas(
                current_project,
                page_side,
            )
        )

        page_preview = {
            "orientation": orientation,
            "page_side": page_side,
            "width": effective_width,
            "height": effective_height,
            "chart_x": chart_area.x,
            "chart_y": chart_area.y,
            "chart_width": chart_area.width,
            "chart_height": chart_area.height,
            "chart_x_percent": (
                chart_area.x
                / effective_width
                * 100
            ),
            "chart_y_percent": (
                chart_area.y
                / effective_height
                * 100
            ),
            "chart_width_percent": (
                chart_area.width
                / effective_width
                * 100
            ),
            "chart_height_percent": (
                chart_area.height
                / effective_height
                * 100
            ),
                        "margin_x_percent": (
                margin_area.x
                / effective_width
                * 100
            ),

            "margin_y_percent": (
                margin_area.y
                / effective_height
                * 100
            ),

            "margin_width_percent": (
                margin_area.width
                / effective_width
                * 100
            ),

            "margin_height_percent": (
                margin_area.height
                / effective_height
                * 100
            ),
            
                        "header_x_percent": (
                header_area.x
                / effective_width
                * 100
            ),

            "header_y_percent": (
                header_area.y
                / effective_height
                * 100
            ),

            "header_width_percent": (
                header_area.width
                / effective_width
                * 100
            ),

            "header_height_percent": (
                header_area.height
                / effective_height
                * 100
            ),

            "footer_x_percent": (
                footer_area.x
                / effective_width
                * 100
            ),

            "footer_y_percent": (
                footer_area.y
                / effective_height
                * 100
            ),

            "footer_width_percent": (
                footer_area.width
                / effective_width
                * 100
            ),

            "footer_height_percent": (
                footer_area.height
                / effective_height
                * 100
            ),
        }

    return render_template(
        "trees/index.html",
        current_project=current_project,
        tree_analysis=tree_analysis,
        layout_analysis=layout_analysis,
        page_preview=page_preview,
        pdf_preview_available=pdf_preview_available,
    )

@trees.route("/pdf-preview")
def pdf_preview():

    current_project = session.get(
        "current_project"
    )

    if current_project is None:

        return redirect(
            "/trees/"
        )

    service = LayoutService()

    if not service.pdf_preview_exists():

        return redirect(
            "/trees/"
        )

    pdf_file = (
        service.get_pdf_preview_file()
    )

    return send_file(
        pdf_file,
        mimetype="application/pdf",
        as_attachment=False,
    )

@trees.post("/generate-pdf-preview")
def generate_pdf_preview():

    current_project = session.get(
        "current_project"
    )

    if current_project is None:

        return redirect(
            "/trees/"
        )

    LayoutService().generate_pdf_preview(
        current_project
    )

    return redirect(
        "/trees/?tab=pdf"
    )
    
@trees.post("/analyze")
def analyze():

    current_project = session.get(
        "current_project"
    )

    if current_project is None:

        return redirect(
            "/trees/"
        )

    service = LayoutService()

    publication = service.build_publication(
        current_project
    )

    branches = service.analyze_branches(
        publication
    )

    branch_summaries = []

    for number, branch in enumerate(
        branches,
        start=1,
    ):

        root_family = service.select_root_family(
            branch
        )
        index = service.traverse_generations(
            branch,
            root_family,
        )
        generations = [
            occurrence.generation
            for occurrence
            in index.person_occurrences
        ]
        branch_summaries.append(
            {
                "number": number,
                "person_count": len(
                    branch.persons
                ),
                "family_count": len(
                    branch.families
                ),
                "root_family_id": (
                    root_family.publication_id
                ),
                "root_father_name": (
                    root_family.father.display_name
                    if root_family.father is not None
                    else None
                ),
                "root_mother_name": (
                    root_family.mother.display_name
                    if root_family.mother is not None
                    else None
                ),
                "person_occurrence_count": len(
                    index.person_occurrences
                ),
                "family_occurrence_count": len(
                    index.family_occurrences
                ),
                "minimum_generation": min(
                    generations
                ),
                "maximum_generation": max(
                    generations
                ),
            }
        )
    session["tree_analysis"] = {
        "person_count": len(
            publication.persons
        ),
        "family_count": len(
            publication.families
        ),
        "branch_count": len(
            branches
        ),
        "branches": branch_summaries,
    }

    return redirect(
        "/trees/"
    )

@trees.post("/analyze-layout")
def analyze_layout():

    current_project = session.get(
        "current_project"
    )

    if current_project is None:

        return redirect(
            "/trees/"
        )

    service = LayoutService()

    report = service.analyze_layout(
        current_project,
        page_side="RIGHT",
    )

    family_statistics = (
        report.layout_profile
        .family_statistics
    )

    geometry_statistics = (
        report.layout_profile
        .family_geometry_statistics
    )

    packing = (
        report.current_packing
    )

    session["layout_analysis"] = {
        "geometry": {
            "chart_width": (
                report.current_geometry
                .chart_width
            ),
            "chart_height": (
                report.current_geometry
                .chart_height
            ),
            "box_width": (
                report.current_geometry
                .box_width
            ),
            "box_height": (
                report.current_geometry
                .box_height
            ),
            "family_gap": (
                report.current_geometry
                .family_gap
            ),
        },

        "family_structure": {
            "total_families": (
                family_statistics
                .total_families
            ),
            "families_without_children": (
                family_statistics
                .families_without_children
            ),
            "families_with_children": (
                family_statistics
                .families_with_children
            ),
            "mean_children": (
                family_statistics
                .mean_children
            ),
            "median_children": (
                family_statistics
                .median_children
            ),
            "maximum_children": (
                family_statistics
                .maximum_children
            ),
        },

        "family_geometry": {
            "child_row_capacity": (
                geometry_statistics
                .child_row_capacity
            ),
            "families_fitting": (
                geometry_statistics
                .families_fitting_single_chart_chunk
            ),
            "families_not_fitting": (
                geometry_statistics
                .families_not_fitting_single_chart_chunk
            ),
        },

        "packing": {
            "chart_chunks": (
                packing
                .total_chart_chunks
            ),
            "single_family_chunks": (
                packing
                .single_family_chunks
            ),
            "multi_family_chunks": (
                packing
                .multi_family_chunks
            ),
            "mean_families_per_chunk": (
                packing
                .mean_families_per_chunk
            ),
            "total_rows": (
                packing
                .total_rows
            ),
            "mean_remaining_width": (
                packing
                .mean_remaining_width
            ),
            "mean_remaining_height": (
                packing
                .mean_remaining_height
            ),
        },

        "oversized_families": [
            {
                "family_id": (
                    family.family_id
                ),
                "spouse_1_name": (
                    family.spouse_1_name
                ),
                "spouse_2_name": (
                    family.spouse_2_name
                ),
                "child_count": (
                    family.child_count
                ),
                "required_width": (
                    family.required_width
                ),
                "required_height": (
                    family.required_height
                ),
            }
            for family in (
                report.oversized_families
            )
        ],

        "scenario_results": [
            {
                "scenario_name": (
                    result.scenario_name
                ),
                "chart_chunks": (
                    result.total_chart_chunks
                ),
                "mean_families_per_chunk": (
                    result.mean_families_per_chunk
                ),
            }
            for result in (
                report.scenario_results
            )
        ],
    }

    return redirect(
        "/trees/"
    )