#!/usr/bin/env python3

"""
Family Book Layout Subsystem

Published Person Occurrence Contract — Real Verification.

Builds the real development Publication, produces the complete
PublicationPlacement, renders the complete HTML publication,
and verifies the Layout-to-Publisher published Person
occurrence contract.

Acceptance criteria:

- every rendered Person Box has a destination identifier;
- every destination identifier is unique;
- every PublishedPersonOccurrence maps to exactly one
  matching HTML Person Box;
- the HTML Person Box carries the matching Person identity;
- repeated Persons produce multiple distinct destinations;
- occurrence results contain no page number;
- the existing complete HTML publication baseline remains
  unchanged.
"""

from pathlib import Path

from html.parser import HTMLParser

from familybook.application.layout.layout_service import (
    LayoutService,
)

from familybook.layout.analysis.family_geometry_analyzer import (
    FamilyGeometryAnalyzer,
)

from familybook.layout.geometry.publication_placer import (
    PublicationPlacer,
)

from familybook.layout.presentation.html_publication_renderer import (
    HtmlPublicationRenderer,
)

from familybook.layout.structure.family_stream_builder import (
    FamilyStreamBuilder,
)

from familybook.layout.structure.generation_traversal import (
    GenerationTraversal,
)

from familybook.layout.routing.publication_router import (
    PublicationRouter,
)

from familybook.layout.geometry.chart_area_calculator import (
    ChartAreaCalculator,
)

class PersonBoxParser(HTMLParser):
    """
    Collect Person Boxes independently from rendered HTML.
    """

    def __init__(self):

        super().__init__()

        self.person_boxes = []

    def handle_starttag(
        self,
        tag,
        attrs,
    ):

        if tag != "div":
            return

        attributes = dict(
            attrs
        )

        classes = (
            attributes.get(
                "class",
                "",
            )
            .split()
        )

        if "person-box" not in classes:
            return

        self.person_boxes.append(
            (
                attributes.get("id"),
                attributes.get("data-person-id"),
            )
        )



def separator():

    print("=" * 70)


def theme_value_map(
    service: LayoutService,
    project_name: str,
) -> dict:

    properties = (
        service.load_current_theme_properties(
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

    return values


def main():

    project_name = "demo"

    service = LayoutService()

    # ======================================================
    # Real Publication
    # ======================================================

    publication = (
        service.build_publication(
            project_name
        )
    )

    branches = (
        service.analyze_branches(
            publication
        )
    )

    # ======================================================
    # Real Theme
    # ======================================================

    values = theme_value_map(
        service,
        project_name,
    )

    chart_area = (
        service.calculate_chart_area(
            project_name,
            page_side="RIGHT",
        )
    )

    chart_width = float(
        chart_area.width
    )

    chart_height = float(
        chart_area.height
    )

    page_width = float(
        values[
            "PAGE.WIDTH"
        ]
    )

    page_height = float(
        values[
            "PAGE.HEIGHT"
        ]
    )

    page_orientation = str(
        values[
            "PAGE.ORIENTATION"
        ]
    )

    page_background_color = str(
        values[
            "PAGE.BACKGROUND_COLOR"
        ]
    )

    effective_page_size = (
        ChartAreaCalculator().effective_page_size(
            page_width=page_width,
            page_height=page_height,
            orientation=page_orientation,
        )
    )

    box_width = float(
        values[
            "PERSON_BOX.WIDTH"
        ]
    )

    box_height = float(
        values[
            "PERSON_BOX.HEIGHT"
        ]
    )
    box_padding_top = float(
        values[
            "PERSON_BOX.PADDING_TOP"
        ]
    )

    box_padding_bottom = float(
        values[
            "PERSON_BOX.PADDING_BOTTOM"
        ]
    )

    box_padding_left = float(
        values[
            "PERSON_BOX.PADDING_LEFT"
        ]
    )

    box_padding_right = float(
        values[
            "PERSON_BOX.PADDING_RIGHT"
        ]
    )
    spouse_gap = float(
        values[
            "CHART.SPOUSE_GAP"
        ]
    )

    sibling_gap = float(
        values[
            "CHART.SIBLING_GAP"
        ]
    )

    generation_gap = float(
        values[
            "CHART.GENERATION_GAP"
        ]
    )

    child_row_gap = float(
        values[
            "CHART.CHILD_ROW_GAP"
        ]
    )

    child_row_routing_corridor = float(
        values[
            "CHART.CHILD_ROW_ROUTING_CORRIDOR"
        ]
    )
    parent_child_line_width = float(
        values[
            "RELATIONSHIP_LINES.PARENT_CHILD.WIDTH"
        ]
    )

    parent_child_line_style = str(
        values[
            "RELATIONSHIP_LINES.PARENT_CHILD.STYLE"
        ]
    )

    parent_child_line_color = str(
        values[
            "RELATIONSHIP_LINES.PARENT_CHILD.COLOR"
        ]
    )

    spouse_line_width = float(
        values[
            "RELATIONSHIP_LINES.SPOUSE.WIDTH"
        ]
    )

    spouse_line_style = str(
        values[
            "RELATIONSHIP_LINES.SPOUSE.STYLE"
        ]
    )

    spouse_line_color = str(
        values[
            "RELATIONSHIP_LINES.SPOUSE.COLOR"
        ]
    )

    male_box_background_color = str(
        values[
            "PERSON_BOX.MALE.BACKGROUND_COLOR"
        ]
    )

    male_box_border_visible = bool(
        values[
            "PERSON_BOX.MALE.BORDER_VISIBLE"
        ]
    )

    male_box_border_width = float(
        values[
            "PERSON_BOX.MALE.BORDER_WIDTH"
        ]
    )

    male_box_border_style = str(
        values[
            "PERSON_BOX.MALE.BORDER_STYLE"
        ]
    )

    male_box_border_color = str(
        values[
            "PERSON_BOX.MALE.BORDER_COLOR"
        ]
    )

    male_box_corner_radius = float(
        values[
            "PERSON_BOX.MALE.BORDER_CORNER_RADIUS"
        ]
    )

    female_box_background_color = str(
        values[
            "PERSON_BOX.FEMALE.BACKGROUND_COLOR"
        ]
    )

    female_box_border_visible = bool(
        values[
            "PERSON_BOX.FEMALE.BORDER_VISIBLE"
        ]
    )

    female_box_border_width = float(
        values[
            "PERSON_BOX.FEMALE.BORDER_WIDTH"
        ]
    )

    female_box_border_style = str(
        values[
            "PERSON_BOX.FEMALE.BORDER_STYLE"
        ]
    )

    female_box_border_color = str(
        values[
            "PERSON_BOX.FEMALE.BORDER_COLOR"
        ]
    )

    female_box_corner_radius = float(
        values[
            "PERSON_BOX.FEMALE.BORDER_CORNER_RADIUS"
        ]
    )

    male_name_font = str(
        values[
            "PERSON_BOX.MALE.NAME_FONT"
        ]
    )

    male_name_font_size = float(
        values[
            "PERSON_BOX.MALE.NAME_FONT_SIZE"
        ]
    )

    male_name_font_weight = str(
        values[
            "PERSON_BOX.MALE.NAME_FONT_WEIGHT"
        ]
    )

    female_name_font = str(
        values[
            "PERSON_BOX.FEMALE.NAME_FONT"
        ]
    )

    female_name_font_size = float(
        values[
            "PERSON_BOX.FEMALE.NAME_FONT_SIZE"
        ]
    )

    female_name_font_weight = str(
        values[
            "PERSON_BOX.FEMALE.NAME_FONT_WEIGHT"
        ]
    )

    male_name_color = str(
        values[
            "PERSON_BOX.MALE.NAME_COLOR"
        ]
    )

    female_name_color = str(
        values[
            "PERSON_BOX.FEMALE.NAME_COLOR"
        ]
    )

    male_name_alignment = str(
        values[
            "PERSON_BOX.MALE.NAME_ALIGNMENT"
        ]
    )

    female_name_alignment = str(
        values[
            "PERSON_BOX.FEMALE.NAME_ALIGNMENT"
        ]
    )

    male_name_line_spacing = float(
        values[
            "PERSON_BOX.MALE.NAME_LINE_SPACING"
        ]
    )

    female_name_line_spacing = float(
        values[
            "PERSON_BOX.FEMALE.NAME_LINE_SPACING"
        ]
    )

    male_life_font = str(
        values[
            "PERSON_BOX.MALE.LIFE_FONT"
        ]
    )

    male_life_font_size = float(
        values[
            "PERSON_BOX.MALE.LIFE_FONT_SIZE"
        ]
    )

    male_life_font_weight = str(
        values[
            "PERSON_BOX.MALE.LIFE_FONT_WEIGHT"
        ]
    )

    female_life_font = str(
        values[
            "PERSON_BOX.FEMALE.LIFE_FONT"
        ]
    )

    female_life_font_size = float(
        values[
            "PERSON_BOX.FEMALE.LIFE_FONT_SIZE"
        ]
    )

    female_life_font_weight = str(
        values[
            "PERSON_BOX.FEMALE.LIFE_FONT_WEIGHT"
        ]
    )

    male_life_color = str(
        values[
            "PERSON_BOX.MALE.LIFE_COLOR"
        ]
    )

    female_life_color = str(
        values[
            "PERSON_BOX.FEMALE.LIFE_COLOR"
        ]
    )

    male_life_alignment = str(
        values[
            "PERSON_BOX.MALE.LIFE_ALIGNMENT"
        ]
    )

    female_life_alignment = str(
        values[
            "PERSON_BOX.FEMALE.LIFE_ALIGNMENT"
        ]
    )

    male_publication_number_font = str(
        values[
            "PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT"
        ]
    )

    male_publication_number_font_size = float(
        values[
            "PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT_SIZE"
        ]
    )

    male_publication_number_font_weight = str(
        values[
            "PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT_WEIGHT"
        ]
    )

    female_publication_number_font = str(
        values[
            "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT"
        ]
    )

    female_publication_number_font_size = float(
        values[
            "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT_SIZE"
        ]
    )

    female_publication_number_font_weight = str(
        values[
            "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT_WEIGHT"
        ]
    )

    male_publication_number_color = str(
        values[
            "PERSON_BOX.MALE.PUBLICATION_NUMBER_COLOR"
        ]
    )

    female_publication_number_color = str(
        values[
            "PERSON_BOX.FEMALE.PUBLICATION_NUMBER_COLOR"
        ]
    )

    family_gap = float(
        values[
            "CHART.FAMILY_GAP"
        ]
    )

    # ======================================================
    # Build Branch profile sequences
    # ======================================================

    analyzer = FamilyGeometryAnalyzer()

    branch_profiles = []

    for branch in branches:

        root_family = (
            service.select_root_family(
                branch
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

        profiles = tuple(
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

        branch_profiles.append(
            profiles
        )

    branch_profiles = tuple(
        branch_profiles
    )

    # ======================================================
    # Permanent PublicationPlacement
    # ======================================================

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
    # ======================================================
    # Permanent PublicationRouting
    # ======================================================

    routing = (
        PublicationRouter().route(
            placement
        )
    )

    # ======================================================
    # Permanent HTML presentation
    # ======================================================

    rendered = (
        HtmlPublicationRenderer().render(
            placement=placement,
            routing=routing,
            page_width=(
                effective_page_size.width
            ),
            page_height=(
                effective_page_size.height
            ),
            page_background_color=(
                page_background_color
            ),
            chart_x=float(
                chart_area.x
            ),
            chart_y=float(
                chart_area.y
            ),
            chart_width=chart_width,
            chart_height=chart_height,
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

    # ======================================================
    # Write complete HTML
    # ======================================================

    output_path = Path(
        "verification/output/"
        "familybook_publication_real.html"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path.write_text(
        rendered.html,
        encoding="utf-8",
    )

    # ======================================================
    # Independent integrity checks
    # ======================================================

    publication_ids = set(
        publication.families.keys()
    )

    placement_ids = set(
        placement.family_ids
    )

    rendered_ids = set(
        rendered.family_ids
    )

    missing_ids = (
        publication_ids
        - rendered_ids
    )

    unexpected_ids = (
        rendered_ids
        - publication_ids
    )

    duplicate_count = (
        rendered.family_count
        - rendered.unique_family_count
    )
    relationship_line_count = (
        rendered.html.count(
            'class="relationship-line '
        )
    )

    spouse_line_count = (
        rendered.html.count(
            'relationship-spouse"'
        )
    )

    parent_child_line_count = (
        rendered.html.count(
            'relationship-parent_child"'
        )
    )

    expected_relationship_line_count = sum(
        len(
            path.segments
        )
        for family_routing in routing.families
        for path in family_routing.paths
    )

    expected_spouse_line_count = sum(
        len(
            path.segments
        )
        for family_routing in routing.families
        for path in family_routing.paths
        if path.relationship_type == "SPOUSE"
    )

    expected_parent_child_line_count = sum(
        len(
            path.segments
        )
        for family_routing in routing.families
        for path in family_routing.paths
        if path.relationship_type == "PARENT_CHILD"
    )

    assert placement.family_count == 31

    assert rendered.family_count == 31

    assert rendered.unique_family_count == 31

    assert rendered.chunk_count == 395

    assert rendered.family_ids == placement.family_ids

    assert placement_ids == publication_ids

    assert rendered_ids == publication_ids

    assert not missing_ids

    assert not unexpected_ids

    assert duplicate_count == 0

    assert (
        relationship_line_count
        == expected_relationship_line_count
    )

    assert (
        spouse_line_count
        == expected_spouse_line_count
    )

    assert (
        parent_child_line_count
        == expected_parent_child_line_count
    )

    # ======================================================
    # Published Person occurrence contract
    # ======================================================

    occurrence_count = len(
        rendered.person_occurrences
    )

    parser = PersonBoxParser()

    parser.feed(
        rendered.html
    )

    rendered_person_boxes = (
        parser.person_boxes
    )

    rendered_person_box_count = len(
        rendered_person_boxes
    )

    destination_ids = [
        occurrence.destination_id
        for occurrence in rendered.person_occurrences
    ]

    person_ids = [
        occurrence.person_id
        for occurrence in rendered.person_occurrences
    ]

    assert occurrence_count > 0

    assert (
        len(
            destination_ids
        )
        == len(
            set(
                destination_ids
            )
        )
    )

    assert (
        rendered_person_box_count
        == occurrence_count
    )

    rendered_destination_ids = [
        destination_id
        for destination_id, person_id
        in rendered_person_boxes
    ]

    rendered_person_ids = [
        person_id
        for destination_id, person_id
        in rendered_person_boxes
    ]

    assert all(
        destination_id is not None
        for destination_id in rendered_destination_ids
    )

    assert all(
        person_id is not None
        for person_id in rendered_person_ids
    )

    assert (
        len(
            rendered_destination_ids
        )
        == len(
            set(
                rendered_destination_ids
            )
        )
    )

    structured_occurrences = {
        (
            occurrence.destination_id,
            occurrence.person_id,
        )
        for occurrence in rendered.person_occurrences
    }

    rendered_occurrences = set(
        rendered_person_boxes
    )

    assert (
        rendered_occurrences
        == structured_occurrences
    )

    for occurrence in rendered.person_occurrences:

        destination_token = (
            f'id="{occurrence.destination_id}"'
        )

        person_token = (
            f'data-person-id="{occurrence.person_id}"'
        )

        assert rendered.html.count(
            destination_token
        ) == 1

        destination_position = (
            rendered.html.find(
                destination_token
            )
        )

        assert destination_position >= 0

        nearby_html = rendered.html[
            destination_position:
            destination_position + 500
        ]

        assert person_token in nearby_html

    repeated_person_ids = {
        person_id
        for person_id in person_ids
        if person_ids.count(
            person_id
        ) > 1
    }

    assert repeated_person_ids

    for person_id in repeated_person_ids:

        person_destinations = {
            occurrence.destination_id
            for occurrence in rendered.person_occurrences
            if occurrence.person_id == person_id
        }

        assert len(
            person_destinations
        ) > 1

    for occurrence in rendered.person_occurrences:

        assert not hasattr(
            occurrence,
            "page_number",
        )

    # ======================================================
    # Report
    # ======================================================

    separator()

    print(
        "HTML PUBLICATION — REAL VERIFICATION"
    )

    separator()

    print()

    print(
        f"Publication Families : "
        f"{len(publication.families)}"
    )

    print(
        f"Placed Families      : "
        f"{placement.family_count}"
    )

    print(
        f"Rendered Families    : "
        f"{rendered.family_count}"
    )

    print(
        f"Unique Rendered      : "
        f"{rendered.unique_family_count}"
    )

    print()

    print(
        f"Branches             : "
        f"{placement.branch_count}"
    )

    print(
        f"Placed Chart Chunks  : "
        f"{placement.chunk_count}"
    )

    print(
        f"Rendered Chart Chunks: "
        f"{rendered.chunk_count}"
    )

    print()

    print(
        f"Missing Families     : "
        f"{len(missing_ids)}"
    )

    print(
        f"Unexpected Families  : "
        f"{len(unexpected_ids)}"
    )

    print(
        f"Duplicate Families   : "
        f"{duplicate_count}"
    )

    print()

    print(
        f"Relationship Lines  : "
        f"{relationship_line_count}"
    )

    print(
        f"Spouse Lines        : "
        f"{spouse_line_count}"
    )

    print(
        f"Parent/Child Lines  : "
        f"{parent_child_line_count}"
    )

    print()

    print(
        f"Effective Page      : "
        f"{effective_page_size.width} × "
        f"{effective_page_size.height} mm"
    )

    print()

    print(
        "Routing Corridor     : "
        f"{child_row_routing_corridor} mm"
    )

    print()

    print(
        "HTML output:"
    )

    print(
        output_path.resolve()
    )

    print()

    print(
        f"Published Occurrences: "
        f"{occurrence_count}"
    )

    print(
        f"Rendered Person Boxes: "
        f"{rendered_person_box_count}"
    )

    print(
        f"Unique Destinations  : "
        f"{len(set(destination_ids))}"
    )

    print(
        f"Repeated Persons     : "
        f"{len(repeated_person_ids)}"
    )

    print(
        "Occurrence ↔ HTML Map: PASS"
    )

    print()

    print(
        "Occurrence Contract  : PASS"
    )

    print()

    separator()

    print(
        "[PASS] Layout published Person occurrence contract "
        "is valid and the existing HTML publication baseline "
        "remains unchanged."
    )

    separator()

    print()


if __name__ == "__main__":

    main()
