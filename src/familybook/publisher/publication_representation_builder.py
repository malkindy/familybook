from html import escape
from familybook.publisher.html_publication_representation import (
    HtmlPublicationRepresentation,
)
from familybook.publisher.publication_assembly import (
    PublicationAssembly,
)

from familybook.publisher.family_tree_content import (
    FamilyTreeContent,
)

from familybook.publisher.publication_section import (
    PublicationSectionType,
)

from familybook.publisher.publication_stylesheet_builder import (
    PublicationStylesheetBuilder,
)

from familybook.publisher.index_pagination import (
    IndexPagination,
)

from familybook.publisher.references_pagination import (
    ReferencesPagination,
)

from familybook.publisher.production_stylesheet_builder import (
    ProductionStylesheetBuilder,
)

from familybook.publisher.references_builder import (
    ReferencesBuilder,
)

class PublicationRepresentationBuilder:
    """
    Build the complete renderer-facing HTML
    representation of a PublicationAssembly.
    """

    def build(
        self,
        assembly: PublicationAssembly,
        index_pagination: IndexPagination | None = None,
        references_pagination: ReferencesPagination | None = None,
    ) -> HtmlPublicationRepresentation:

        cover_html = []
        interior_html = []
        back_cover_html = []
        family_tree_stylesheet = ""
        family_tree_content = None
        publication_title = None
        
        front_cover = assembly.cover.front_cover

        cover_background_uri = None

        if front_cover.background_image is not None:
            cover_background_uri = (
                front_cover.background_image.as_uri()
            )

        back_cover = assembly.cover.back_cover

        back_cover_background_uri = None

        if back_cover.background_image is not None:
            back_cover_background_uri = (
                back_cover.background_image.as_uri()
            )

        front_cover_content = (
            front_cover.content or {}
        )

        front_cover_title = (
            front_cover_content.get("title") or ""
        )

        front_cover_subtitle = (
            front_cover_content.get("subtitle") or ""
        )

        cover_html.append(
            (
                '<section class="publication-front-cover">'
                '<div class="publication-front-cover-content">'
                f'<h1>{front_cover_title}</h1>'
                f'<p>{front_cover_subtitle}</p>'
                '</div>'
                '</section>'
            )
        )

        for section in assembly.interior:

            if (
                section.section_type
                is PublicationSectionType.TITLE_PAGE
            ):
                publication_title = str(
                    section.content["title"]
                )
                interior_html.append(
                    (
                        "<section class=\"title-page\">"
                        f"<h1>{section.content['title']}</h1>"
                        f"<p>{section.content['subtitle']}</p>"
                        "</section>"
                    )
                )
            elif (
                section.section_type
                is PublicationSectionType.DEDICATION
            ):
                interior_html.append(
                    (
                        "<section class=\"dedication\">"
                        "<h2>الإهداء</h2>"
                        f"<p>{section.content}</p>"
                        "</section>"
                    )
                )
            elif (
                section.section_type
                is PublicationSectionType.ACKNOWLEDGEMENTS
            ):
                interior_html.append(
                    (
                        "<section class=\"acknowledgements\">"
                        "<h2>الشكر والتقدير</h2>"
                        f"<p>{section.content}</p>"
                        "</section>"
                    )
                )
            elif (
                section.section_type
                is PublicationSectionType.INTRODUCTION
            ):
                interior_html.append(
                    (
                        "<section class=\"introduction\">"
                        "<h2>المقدمة</h2>"
                        f"<p>{section.content}</p>"
                        "</section>"
                    )
                )
            elif (
                section.section_type
                is PublicationSectionType.EXPLANATORY_TEXT
            ):
                interior_html.append(
                    (
                        "<section class=\"explanatory-text\">"
                        "<h2>النص التوضيحي</h2>"
                        f"<p>{section.content}</p>"
                        "</section>"
                    )
                )
            elif (
                section.section_type
                is PublicationSectionType.FAMILY_TREE
            ):
                assert isinstance(
                    section.content,
                    FamilyTreeContent,
                )
                family_tree_content = section.content
                interior_html.append(
                    (
                        "<div class=\"family-tree-publication\">"
                        f"{section.content.body_html}"
                        "</div>"
                    )
                )
                family_tree_stylesheet = (
                    section.content.stylesheet
                )
            elif (
                section.section_type
                is PublicationSectionType.INDEX
            ):
                if index_pagination is None:
                    index_entries_html = []

                    for entry_number, entry in enumerate(
                        section.content,
                        start=1,
                    ):
                        destinations_html = "".join(
                            (
                                f"<a href=\"#{destination}\"></a>"
                            )
                            for destination
                            in entry.destinations
                        )

                        index_entries_html.append(
                            (
                                f"<div class=\"index-entry\" "
                                f"id=\"index-entry-{entry_number:04d}\">"
                                "<span class=\"index-person-number\">"
                                f"{entry.person_number}"
                                "</span>"
                                "<span class=\"index-name\">"
                                f"{entry.display_name}"
                                "</span>"
                                "<span class=\"index-destinations\">"
                                f"{destinations_html}"
                                "</span>"
                                "</div>"
                            )
                        )

                    interior_html.append(
                        (
                            "<section class=\"individual-index\">"
                            "<div class=\"individual-index-content\">"
                            f"{''.join(index_entries_html)}"
                            "</div>"
                            "</section>"
                        )
                    )
                else:
                    index_pages_html = []
                    entry_number = 1

                    for page in index_pagination.pages:
                        columns_html = []

                        for column in page.columns:
                            entries_html = []

                            for entry in column.entries:
                                destinations_html = "".join(
                                    (
                                        f"<a href=\"#{destination}\"></a>"
                                    )
                                    for destination
                                    in entry.destinations
                                )

                                entries_html.append(
                                    (
                                        f"<div class=\"index-entry\" "
                                        f"id=\"index-entry-{entry_number:04d}\">"
                                        "<span class=\"index-person-number\">"
                                        f"{entry.person_number}"
                                        "</span>"
                                        "<span class=\"index-name\">"
                                        f"{entry.display_name}"
                                        "</span>"
                                        "<span class=\"index-destinations\">"
                                        f"{destinations_html}"
                                        "</span>"
                                        "</div>"
                                    )
                                )

                                entry_number += 1

                            columns_html.append(
                                (
                                    "<div class=\"individual-index-column\">"
                                    f"{''.join(entries_html)}"
                                    "</div>"
                                )
                            )

                        index_pages_html.append(
                            (
                                "<section class=\"individual-index-page\">"
                                "<div class=\"individual-index-chart\">"
                                f"{''.join(columns_html)}"
                                "</div>"
                                "</section>"
                            )
                        )

                    interior_html.append(
                        "".join(index_pages_html)
                    )

            elif (
                section.section_type
                is PublicationSectionType.REFERENCES
            ):
                reference_entries = (
                    ReferencesBuilder().build(
                        section.content
                    )
                )

                if references_pagination is None:
                    entries_html = []

                    for entry_number, entry in enumerate(
                        reference_entries,
                        start=1,
                    ):
                        entries_html.append(
                            (
                                '<div class="reference-entry" '
                                f'id="reference-entry-{entry_number:04d}">'
                                f'<p>{escape(entry.text)}</p>'
                                '</div>'
                            )
                        )

                    interior_html.append(
                        (
                            '<section class="references">'
                            '<h2 id="references-heading">المراجع</h2>'
                            '<div class="references-content">'
                            f'{"".join(entries_html)}'
                            '</div>'
                            '</section>'
                        )
                    )

                else:
                    reference_pages_html = []

                    for page in references_pagination.pages:
                        columns_html = []

                        for column in page.columns:
                            entries_html = []

                            for entry in column.entries:
                                entries_html.append(
                                    (
                                        '<div class="reference-entry">'
                                        f'<p>{escape(entry.text)}</p>'
                                        '</div>'
                                    )
                                )

                            columns_html.append(
                                (
                                    '<div class="references-column">'
                                    f'{"".join(entries_html)}'
                                    '</div>'
                                )
                            )

                        reference_pages_html.append(
                            (
                                '<section class="references-page">'
                                '<div class="references-chart">'
                                '<h2>المراجع</h2>'
                                '<div class="references-columns">'
                                f'{"".join(columns_html)}'
                                '</div>'
                                '</div>'
                                '</section>'
                            )
                        )

                    interior_html.append(
                        "".join(reference_pages_html)
                    )

        back_cover_content = (
            back_cover.content or {}
        )

        back_cover_text = (
            back_cover_content.get("text") or ""
        )

        back_cover_html.append(
            (
                '<section class="publication-back-cover">'
                '<div class="publication-back-cover-content">'
                f'<p>{back_cover_text}</p>'
                '</div>'
                '</section>'
            )
        )

        publisher_stylesheet = (
            PublicationStylesheetBuilder()
            .build(
                assembly.theme_properties,
                family_tree_content=(
                    family_tree_content
                ),
                cover_background_uri=(
                    cover_background_uri
                ),
                back_cover_background_uri=(
                    back_cover_background_uri
                ),
            )
        )

        production_stylesheet = (
            ProductionStylesheetBuilder()
            .build(
                assembly.production_profile
            )
        )

        html = (
            "<!DOCTYPE html>"
            "<html>"
            "<head>"
            f"<title>{escape(publication_title or '')}</title>"
            f"{family_tree_stylesheet}"
            f"<style>{publisher_stylesheet}</style>"
            f"<style>{production_stylesheet}</style>"
            "</head>"
            "<body>"
            "<div class=\"publication-overlay\">"
            "<div class=\"publication-top-area\"></div>"
            "<div class=\"publication-left-area\"></div>"
            "<div class=\"publication-right-area\"></div>"
            "<div class=\"publication-footer\">"
            "<span class=\"publication-page-number\"></span>"
            "</div>"
            "</div>"
            f"{''.join(cover_html)}"
            f"{''.join(interior_html)}"
            f"{''.join(back_cover_html)}"
            "</body>"
            "</html>"
        )

        return HtmlPublicationRepresentation(
            publication_id=assembly.publication_id,
            html=html,
            production_profile=assembly.production_profile,
        )

    def build_index_measurement(
        self,
        assembly: PublicationAssembly,
    ) -> HtmlPublicationRepresentation:

            representation = self.build(
                assembly
            )

            family_tree_content = next(
                (
                    section.content
                    for section in assembly.interior
                    if (
                        section.section_type
                        == PublicationSectionType.FAMILY_TREE
                    )
                ),
                None,
            )

            if family_tree_content is None:
                return representation

            measurement_stylesheet = (
                "<style>"
                ".individual-index{"
                f"width:{family_tree_content.chart_width}mm;"
                "margin-left:"
                f"{family_tree_content.chart_x}mm;"
                "margin-right:0;"
                "}"
                ".individual-index-content{"
                "margin-left:0;"
                "margin-right:0;"
                "}"
                "</style>"
            )

            html = representation.html.replace(
                "</head>",
                measurement_stylesheet
                + "</head>",
                1,
            )

            return HtmlPublicationRepresentation(
                publication_id=assembly.publication_id,
                html=html,
                production_profile=assembly.production_profile,
            )

    def build_references_measurement(
        self,
        assembly: PublicationAssembly,
        column_count: int,
    ) -> HtmlPublicationRepresentation:

        representation = self.build(
            assembly
        )

        family_tree_content = next(
            (
                section.content
                for section in assembly.interior
                if (
                    section.section_type
                    == PublicationSectionType.FAMILY_TREE
                )
            ),
            None,
        )

        if family_tree_content is None:
            return representation

        if column_count < 1:
            raise ValueError(
                "References column count must be at least one."
            )

        column_width = (
            family_tree_content.chart_width
            / column_count
        )

        measurement_stylesheet = (
            "<style>"
            ".references{"
            f"width:{family_tree_content.chart_width}mm;"
            f"margin-left:{family_tree_content.chart_x}mm;"
            "margin-right:0;"
            "}"
            ".references-content{"
            f"width:{column_width}mm;"
            "margin-left:0;"
            "margin-right:0;"
            "column-count:1;"
            "}"
            "</style>"
        )

        html = representation.html.replace(
            "</head>",
            measurement_stylesheet
            + "</head>",
            1,
        )

        return HtmlPublicationRepresentation(
            publication_id=assembly.publication_id,
            html=html,
            production_profile=assembly.production_profile,
        )