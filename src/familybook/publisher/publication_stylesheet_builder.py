class PublicationStylesheetBuilder:
    """
    Build Publisher-owned CSS from resolved
    Publication Theme properties.
    """

    def build(
        self,
        theme_properties,
        family_tree_content=None,
        cover_background_uri=None,
        back_cover_background_uri=None,
    ) -> str:

        properties_by_code = {
            property_value.code: property_value
            for property_value in theme_properties
        }

        heading_font = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.HEADING_FONT"
            )
        )

        heading_font_size = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.HEADING_FONT_SIZE"
            )
        )

        heading_font_weight = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.HEADING_FONT_WEIGHT"
            )
        )

        heading_color = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.HEADING_COLOR"
            )
        )

        heading_alignment = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.HEADING_ALIGNMENT"
            )
        )

        body_font = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_FONT"
            )
        )

        body_font_size = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_FONT_SIZE"
            )
        )
        body_font_weight = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_FONT_WEIGHT"
            )
        )
        body_color = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_COLOR"
            )
        )
        body_alignment = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_ALIGNMENT"
            )
        )
        body_line_spacing = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.BODY_LINE_SPACING"
            )
        )
        
        cover_background_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACKGROUND_COLOR"
        )
        
        cover_border_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BORDER_VISIBLE"
        )

        cover_border_width = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BORDER_WIDTH"
        )

        cover_border_style = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BORDER_STYLE"
        )

        cover_border_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BORDER_COLOR"
        )
        
        cover_title_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.TITLE_VISIBLE"
        )

        cover_subtitle_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.SUBTITLE_VISIBLE"
        )

        cover_title_font = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.TITLE_FONT"
        )
        cover_title_font_size = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.TITLE_FONT_SIZE"
        )
        cover_title_font_weight = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.TITLE_FONT_WEIGHT"
        )

        cover_title_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.TITLE_COLOR"
        )
        cover_title_alignment = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.TITLE_ALIGNMENT"
        )

        cover_subtitle_font = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.SUBTITLE_FONT"
        )
        cover_subtitle_font_size = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.SUBTITLE_FONT_SIZE"
        )
        cover_subtitle_font_weight = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.SUBTITLE_FONT_WEIGHT"
        )
        
        cover_subtitle_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.SUBTITLE_COLOR"
        )
        cover_subtitle_alignment = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.SUBTITLE_ALIGNMENT"
        )
        
        back_cover_background_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.BACKGROUND_COLOR"
        )

        back_cover_border_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_VISIBLE"
        )

        back_cover_border_width = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_WIDTH"
        )

        back_cover_border_style = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_STYLE"
        )

        back_cover_border_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.BORDER_COLOR"
        )

        back_cover_text_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_VISIBLE"
        )

        back_cover_text_font = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_FONT"
        )

        back_cover_text_font_size = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_FONT_SIZE"
        )

        back_cover_text_font_weight = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_FONT_WEIGHT"
        )

        back_cover_text_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_COLOR"
        )

        back_cover_text_alignment = properties_by_code.get(
            "PUBLICATION_ELEMENTS.COVER.BACK.TEXT_ALIGNMENT"
        )

        paragraph_spacing = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.PARAGRAPH_SPACING"
            )
        )
        section_top_margin = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.SECTION_TOP_MARGIN"
            )
        )
        section_bottom_margin = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "TEXT_SECTIONS.SECTION_BOTTOM_MARGIN"
            )
        )

        references_column_count = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "REFERENCES.COLUMN_COUNT"
            )
        )

        references_entry_spacing = properties_by_code.get(
            (
                "PUBLICATION_ELEMENTS."
                "REFERENCES.ENTRY_SPACING"
            )
        )

        page_margin_top = properties_by_code.get(
            "PAGE.MARGIN_TOP"
        )

        page_margin_bottom = properties_by_code.get(
            "PAGE.MARGIN_BOTTOM"
        )

        page_margin_inside = properties_by_code.get(
            "PAGE.MARGIN_INSIDE"
        )

        page_margin_outside = properties_by_code.get(
            "PAGE.MARGIN_OUTSIDE"
        )

        references_column_count_css = ""

        if references_column_count is not None:
            references_column_count_css = (
                f"column-count:{references_column_count.value};"
            )

        references_entry_spacing_css = ""

        if references_entry_spacing is not None:
            references_entry_spacing_css = (
                f"margin-bottom:{references_entry_spacing.value}"
                f"{references_entry_spacing.unit};"
            )

        if body_font is None:
            return ""

        declarations = [
            f"font-family:{body_font.value};",
        ]

        if body_font_size is not None:
            declarations.append(
                (
                    f"font-size:{body_font_size.value}"
                    f"{body_font_size.unit};"
                )
            )

        if body_font_weight is not None:
            declarations.append(
                f"font-weight:{body_font_weight.value};"
            )

        if body_color is not None:
            declarations.append(
                f"color:{body_color.value};"
            )

        if body_alignment is not None:
            declarations.append(
                f"text-align:{body_alignment.value};"
            )

        if body_line_spacing is not None:
            declarations.append(
                f"line-height:{body_line_spacing.value};"
            )

        if section_top_margin is not None:
            declarations.append(
                (
                    f"margin-top:{section_top_margin.value}"
                    f"{section_top_margin.unit};"
                )
            )

        if section_bottom_margin is not None:
            declarations.append(
                (
                    f"margin-bottom:{section_bottom_margin.value}"
                    f"{section_bottom_margin.unit};"
                )
            )

            cover_border_css = "border:none;"

            if cover_border_visible.value:
                cover_border_css = (
                    f"border:{cover_border_width.value}pt "
                    f"{cover_border_style.value} "
                    f"{cover_border_color.value};"
                )

            cover_page_background_css = ""

            if cover_background_uri is not None:
                cover_page_background_css = (
                    f"background-image:url({cover_background_uri});"
                    "background-size:cover;"
                    "background-position:center;"
                    "background-repeat:no-repeat;"
                    "background-attachment:fixed bleed;"
                )

            cover_title_visibility_css = ""

            if (
                cover_title_visible is not None
                and cover_title_visible.value is False
            ):
                cover_title_visibility_css = "display:none;"

            cover_subtitle_visibility_css = ""

            if (
                cover_subtitle_visible is not None
                and cover_subtitle_visible.value is False
            ):
                cover_subtitle_visibility_css = "display:none;"

            back_cover_border_css = "border:none;"

            if (
                back_cover_border_visible is not None
                and back_cover_border_visible.value
            ):
                back_cover_border_css = (
                    f"border:{back_cover_border_width.value}pt "
                    f"{back_cover_border_style.value} "
                    f"{back_cover_border_color.value};"
                )

            back_cover_page_background_css = ""

            if back_cover_background_uri is not None:
                back_cover_page_background_css = (
                    f"background-image:url({back_cover_background_uri});"
                    "background-size:cover;"
                    "background-position:center;"
                    "background-repeat:no-repeat;"
                    "background-attachment:fixed bleed;"
                )

            back_cover_text_visibility_css = ""

            if (
                back_cover_text_visible is not None
                and back_cover_text_visible.value is False
            ):
                back_cover_text_visibility_css = "display:none;"

            front_cover_stylesheet = (
                "body{background:transparent;}"
                ".publication-front-cover{"
                "page:publication-cover;"
                "break-after:page;"
                "width:100%;"
                "height:100vh;"
                "box-sizing:border-box;"
                f"{cover_border_css}"
                "display:flex;"
                "align-items:center;"
                "justify-content:center;"
                "background-size:cover;"
                "background-position:center;"
                "background-repeat:no-repeat;"
                "}"
                ".publication-front-cover-content{"
                "width:100%;"
                "text-align:center;"
                "}"
                ".publication-front-cover-content h1{"
                f"{cover_title_visibility_css}"
                f"font-family:{cover_title_font.value};"
                f"font-size:{cover_title_font_size.value}pt;"
                f"font-weight:{cover_title_font_weight.value};"
                f"color:{cover_title_color.value};"
                f"text-align:{cover_title_alignment.value};"
                "}"
                ".publication-front-cover-content p{"
                f"{cover_subtitle_visibility_css}"
                f"font-family:{cover_subtitle_font.value};"
                f"font-size:{cover_subtitle_font_size.value}pt;"
                f"font-weight:{cover_subtitle_font_weight.value};"
                f"color:{cover_subtitle_color.value};"
                f"text-align:{cover_subtitle_alignment.value};"
                "}"
                "@page publication-cover{"
                "margin:0;"
                f"background-color:{cover_background_color.value};"
                f"{cover_page_background_css}"
                "@prince-overlay{"
                "content:none;"
                "}"
                "}"
            )

            back_cover_stylesheet = (
                ".publication-back-cover{"
                "page:publication-back-cover;"
                "break-before:page;"
                "width:100%;"
                "height:100vh;"
                "box-sizing:border-box;"
                f"{back_cover_border_css}"
                "display:flex;"
                "align-items:center;"
                "justify-content:center;"
                "background-size:cover;"
                "background-position:center;"
                "background-repeat:no-repeat;"
                "}"
                ".publication-back-cover-content{"
                "width:100%;"
                "text-align:center;"
                "}"
                ".publication-back-cover-content p{"
                f"{back_cover_text_visibility_css}"
                f"font-family:{back_cover_text_font.value};"
                f"font-size:{back_cover_text_font_size.value}pt;"
                f"font-weight:{back_cover_text_font_weight.value};"
                f"color:{back_cover_text_color.value};"
                f"text-align:{back_cover_text_alignment.value};"
                "}"
                "@page publication-back-cover{"
                "margin:0;"
                f"background-color:{back_cover_background_color.value};"
                f"{back_cover_page_background_css}"
                "@prince-overlay{"
                "content:none;"
                "}"
                "}"
            )

        title_page_stylesheet_parts = []
        title_page_stylesheet_parts.append(
            ".title-page{"
            "break-before:page;"
            "break-after:page;"
            "height:100vh;"
            "display:flex;"
            "flex-direction:column;"
            "justify-content:center;"
            "align-items:center;"
            "text-align:center;"
            "box-sizing:border-box;"
            "}"
        )

        if cover_title_font is not None:
            title_page_stylesheet_parts.append(
                ".title-page h1{"
                f"font-family:{cover_title_font.value};"
            )

            if cover_title_font_size is not None:
                title_page_stylesheet_parts.append(
                    f"font-size:{cover_title_font_size.value}"
                    f"{cover_title_font_size.unit};"
                )

            if cover_title_font_weight is not None:
                title_page_stylesheet_parts.append(
                    f"font-weight:{cover_title_font_weight.value};"
                )

            title_page_stylesheet_parts.append(
                "}"
            )

        if cover_subtitle_font is not None:
            title_page_stylesheet_parts.append(
                ".title-page p{"
                f"font-family:{cover_subtitle_font.value};"
            )

            if cover_subtitle_font_size is not None:
                title_page_stylesheet_parts.append(
                    f"font-size:{cover_subtitle_font_size.value}"
                    f"{cover_subtitle_font_size.unit};"
                )

            if cover_subtitle_font_weight is not None:
                title_page_stylesheet_parts.append(
                    f"font-weight:{cover_subtitle_font_weight.value};"
                )

            title_page_stylesheet_parts.append(
                "}"
            )

        title_page_stylesheet = "".join(
            title_page_stylesheet_parts
        )

        heading_stylesheet = ""

        heading_declarations = []

        if heading_font is not None:
            heading_declarations.append(
                f"font-family:{heading_font.value};"
            )

        if heading_font_size is not None:
            heading_declarations.append(
                f"font-size:{heading_font_size.value}"
                f"{heading_font_size.unit};"
            )

        if heading_font_weight is not None:
            heading_declarations.append(
                f"font-weight:{heading_font_weight.value};"
            )

        if heading_color is not None:
            heading_declarations.append(
                f"color:{heading_color.value};"
            )

        if heading_alignment is not None:
            heading_declarations.append(
                f"text-align:{heading_alignment.value};"
            )

        heading_stylesheet = (
            ".dedication h2,"
            ".acknowledgements h2,"
            ".introduction h2,"
            ".explanatory-text h2,"
            ".references h2,"
            ".references-chart h2{"
            f"{''.join(heading_declarations)}"
            "}"
            ".references h2,"
            ".references-chart h2{"
            "margin:0;"
            "}"
        )

        section_stylesheet = (
            ".dedication,"
            ".acknowledgements,"
            ".introduction,"
            ".explanatory-text{"
            f"padding-top:{page_margin_top.value}"
            f"{page_margin_top.unit};"
            f"padding-bottom:{page_margin_bottom.value}"
            f"{page_margin_bottom.unit};"
            f"margin-inside:{page_margin_inside.value}"
            f"{page_margin_inside.unit};"
            f"margin-outside:{page_margin_outside.value}"
            f"{page_margin_outside.unit};"
            "break-before:page;"
            f"{''.join(declarations)}"
            "}"
        )

        references_stylesheet = ""
        references_typography_declarations = [
            declaration
            for declaration in declarations
            if not (
                declaration.startswith("margin-top:")
                or declaration.startswith("margin-bottom:")
            )
        ]

        if family_tree_content is not None:
            references_stylesheet = (
                ".references{"
                "direction:rtl;"
                f"{''.join(declarations)}"
                "}"
                ".references-content{"
                "direction:rtl;"
                "text-align:right;"
                "}"
                ".references-page{"
                "break-before:page;"
                "position:relative;"
                f"width:{family_tree_content.page_width}mm;"
                f"height:{family_tree_content.page_height}mm;"
                "}"
                ".references-chart{"
                "position:absolute;"
                "display:flex;"
                "flex-direction:column;"
                f"{''.join(references_typography_declarations)}"
                f"left:{family_tree_content.chart_x}mm;"
                f"top:{family_tree_content.chart_y}mm;"
                f"width:{family_tree_content.chart_width}mm;"
                f"height:{family_tree_content.chart_height}mm;"
                "direction:rtl;"
                "text-align:right;"
                "}"
                ".references-chart h2{"
                "flex:0 0 auto;"
                "}"
                ".references-columns{"
                "display:flex;"
                "flex-direction:row-reverse;"
                "flex:1 1 auto;"
                "min-height:0;"
                "width:100%;"
                "}"
                ".references-column{"
                "flex:1 1 0;"
                "min-width:0;"
                "}"
                ".reference-entry{"
                "margin-bottom:0;"
                "position:relative;"
                "padding-right:2.5mm;"
                "}"
                ".reference-entry::before{"
                "content:'\\2022';"
                "position:absolute;"
                "right:0;"
                "top:0;"
                "}"
                ".reference-entry:not(:last-child){"
                f"{references_entry_spacing_css}"
                "}"
                ".reference-entry p{"
                "margin:0;"
                "}"
            )

        paragraph_stylesheet = ""

        if paragraph_spacing is not None:
            paragraph_stylesheet = (
                ".dedication p,"
                ".acknowledgements p,"
                ".introduction p,"
                ".explanatory-text p{"
                f"margin-bottom:{paragraph_spacing.value}"
                f"{paragraph_spacing.unit};"
                "}"
            )

        index_entry_font = properties_by_code.get(
            "PUBLICATION_ELEMENTS.INDEX.ENTRY_FONT"
        )
        index_entry_font_size = properties_by_code.get(
            "PUBLICATION_ELEMENTS.INDEX.ENTRY_FONT_SIZE"
        )
        index_entry_font_weight = properties_by_code.get(
            "PUBLICATION_ELEMENTS.INDEX.ENTRY_FONT_WEIGHT"
        )
        index_entry_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.INDEX.ENTRY_COLOR"
        )
        index_columns = properties_by_code.get(
            "PUBLICATION_ELEMENTS.INDEX.COLUMNS"
        )
        index_entry_spacing = properties_by_code.get(
            "PUBLICATION_ELEMENTS.INDEX.ENTRY_SPACING"
        )

        footer_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.FOOTER.VISIBLE"
        )
        footer_background_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.FOOTER.BACKGROUND_COLOR"
        )
        footer_border_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.FOOTER.BORDER_VISIBLE"
        )
        footer_border_width = properties_by_code.get(
            "PUBLICATION_ELEMENTS.FOOTER.BORDER_WIDTH"
        )
        footer_border_style = properties_by_code.get(
            "PUBLICATION_ELEMENTS.FOOTER.BORDER_STYLE"
        )
        footer_border_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.FOOTER.BORDER_COLOR"
        )
        page_numbers_visible = properties_by_code.get(
            "PUBLICATION_ELEMENTS.PAGE_NUMBERS.VISIBLE"
        )
        page_numbers_position = properties_by_code.get(
            "PUBLICATION_ELEMENTS.PAGE_NUMBERS.POSITION"
        )
        page_numbers_alignment = properties_by_code.get(
            "PUBLICATION_ELEMENTS.PAGE_NUMBERS.ALIGNMENT"
        )
        page_numbers_font = properties_by_code.get(
            "PUBLICATION_ELEMENTS.PAGE_NUMBERS.FONT"
        )
        page_numbers_font_size = properties_by_code.get(
            "PUBLICATION_ELEMENTS.PAGE_NUMBERS.FONT_SIZE"
        )
        page_numbers_font_weight = properties_by_code.get(
            "PUBLICATION_ELEMENTS.PAGE_NUMBERS.FONT_WEIGHT"
        )
        page_numbers_color = properties_by_code.get(
            "PUBLICATION_ELEMENTS.PAGE_NUMBERS.COLOR"
        )
        index_declarations = [
            "direction:rtl;",
            "text-align:right;",
        ]

        if index_entry_font is not None:
            index_declarations.append(
                f"font-family:{index_entry_font.value};"
            )

        if index_entry_font_size is not None:
            index_declarations.append(
                (
                    f"font-size:{index_entry_font_size.value}"
                    f"{index_entry_font_size.unit};"
                )
            )

        if index_entry_font_weight is not None:
            index_declarations.append(
                f"font-weight:{index_entry_font_weight.value};"
            )

        if index_entry_color is not None:
            index_declarations.append(
                f"color:{index_entry_color.value};"
            )

        index_stylesheet = (
            ".individual-index{"
            "direction:rtl;"
            "text-align:right;"
            + (
                f"column-count:{index_columns.value};"
                if index_columns is not None
                else ""
            )
            + "}"
            ".index-entry{"
            "display:flex;"
            "align-items:baseline;"
            f"{''.join(index_declarations)}"
            + (
                (
                    f"margin-bottom:"
                    f"{index_entry_spacing.value}"
                    f"{index_entry_spacing.unit};"
                )
                if index_entry_spacing is not None
                else ""
            )
            + "}"
            ".index-name,"
            ".index-destinations,"
            ".index-destinations a{"
            "direction:rtl;"
            "unicode-bidi:embed;"
            "}"
            ".index-destinations a{"
            "text-decoration:none;"
            "}"
            ".index-destinations a:first-child::before{"
            "content:leader(dotted);"
            "}"
            ".index-destinations a::after{"
            "content:target-counter(attr(href), page);"
            "}"
            ".index-destinations a + a::before{"
            "content:\"، \";"
            "}"
            ".index-person-number{"
            "direction:ltr;"
            "unicode-bidi:isolate;"
            "margin-left:2mm;"
            "}"
            ".index-destinations{"
            "flex:1;"
            "}"
        )

        footer_stylesheet = ""

        if (
            footer_visible is not None
            and footer_visible.value
            and family_tree_content is not None
        ):
            footer_declarations = [
                "position:absolute;",
                (
                    f"top:"
                    f"{family_tree_content.footer_y}mm;"
                ),
                (
                    f"left:"
                    f"{family_tree_content.footer_x}mm;"
                ),
                (
                    f"width:"
                    f"{family_tree_content.footer_width}mm;"
                ),
                (
                    f"height:"
                    f"{family_tree_content.footer_height}mm;"
                ),
                "box-sizing:border-box;",
            ]
            if (
                page_numbers_font is not None
                and page_numbers_visible is not None
                and page_numbers_visible.value
            ):
                footer_declarations.append(
                    f"font-family:{page_numbers_font.value};"
                )

            if (
                page_numbers_font_size is not None
                and page_numbers_visible is not None
                and page_numbers_visible.value
            ):
                footer_declarations.append(
                    (
                        f"font-size:{page_numbers_font_size.value}"
                        f"{page_numbers_font_size.unit};"
                    )
                )

            if (
                page_numbers_font_weight is not None
                and page_numbers_visible is not None
                and page_numbers_visible.value
            ):
                footer_declarations.append(
                    f"font-weight:{page_numbers_font_weight.value};"
                )

            if (
                page_numbers_color is not None
                and page_numbers_visible is not None
                and page_numbers_visible.value
            ):
                footer_declarations.append(
                    f"color:{page_numbers_color.value};"
                )

            if (
                page_numbers_alignment is not None
                and page_numbers_visible is not None
                and page_numbers_visible.value
            ):
                footer_declarations.append(
                    f"text-align:{page_numbers_alignment.value};"
                )

            if (
                page_numbers_position is not None
                and page_numbers_position.value == "footer"
            ):
                footer_declarations.append(
                    "display:flex;"
                )
                footer_declarations.append(
                    "align-items:center;"
                )
                footer_declarations.append(
                    "justify-content:center;"
                )
            if footer_background_color is not None:
                footer_declarations.append(
                    (
                        "background-color:"
                        f"{footer_background_color.value};"
                    )
                )

            if (
                footer_border_visible is not None
                and footer_border_visible.value
                and footer_border_width is not None
                and footer_border_style is not None
                and footer_border_color is not None
            ):
                footer_declarations.append(
                    (
                        f"border:"
                        f"{footer_border_width.value}"
                        f"{footer_border_width.unit} "
                        f"{footer_border_style.value} "
                        f"{footer_border_color.value};"
                    )
                )
            overlay_stylesheet = (
                "@page{"
                "@prince-overlay{"
                "content:flow(publication-overlay);"
                "}"
                "}"
                ".publication-overlay{"
                "flow:static(publication-overlay,start);"
                "}"
            )
            diagnostic_regions_stylesheet = (
                ".publication-top-area{"
                "position:absolute;"
                "top:0;"
                "left:0;"
                f"width:{family_tree_content.page_width}mm;"
                f"height:{family_tree_content.chart_y}mm;"
#                "background-color:#FFF2CC;"
                "}"
                ".publication-left-area{"
                "position:absolute;"
                f"top:{family_tree_content.chart_y}mm;"
                "left:0;"
                f"width:{family_tree_content.chart_x}mm;"
                f"height:{family_tree_content.chart_height}mm;"
#                "background-color:#DDEBF7;"
                "}"
                ".publication-right-area{"
                "position:absolute;"
                f"top:{family_tree_content.chart_y}mm;"
                f"left:"
                f"{family_tree_content.chart_x + family_tree_content.chart_width}mm;"
                f"width:"
                f"{family_tree_content.page_width - family_tree_content.chart_x - family_tree_content.chart_width}mm;"
                f"height:{family_tree_content.chart_height}mm;"
#                "background-color:#E2F0D9;"
                "}"
            )
            footer_stylesheet = (
                overlay_stylesheet
                + diagnostic_regions_stylesheet
                + ".publication-footer{"
                f"{''.join(footer_declarations)}"
                "}"
                + ".publication-page-number::after{"
                "content:counter(page);"
                "}"
            )

        index_content_stylesheet = ""

        if family_tree_content is not None:
            index_content_stylesheet = (
                ".individual-index-page{"
                "break-before:page;"
                "position:relative;"
                f"width:{family_tree_content.page_width}mm;"
                f"height:{family_tree_content.page_height}mm;"
                "}"
                ".individual-index-chart{"
                "position:absolute;"
                f"left:{family_tree_content.chart_x}mm;"
                f"top:{family_tree_content.chart_y}mm;"
                f"width:{family_tree_content.chart_width}mm;"
                f"height:{family_tree_content.chart_height}mm;"
                "direction:rtl;"
                "text-align:right;"
                + (
                    f"column-count:{index_columns.value};"
                    if index_columns is not None
                    else ""
                )
                + "}"
                ".individual-index-column{"
                "break-after:column;"
                "}"
                ".individual-index-content{"
                f"margin-right:"
                f"{family_tree_content.page_width - family_tree_content.chart_x - family_tree_content.chart_width}mm;"
                f"margin-left:{family_tree_content.chart_x}mm;"
                "}"
            )

        family_tree_stylesheet = (
            ".family-tree-publication{"
            "break-before:page;"
            "}"
        )

        return (
            front_cover_stylesheet
            + title_page_stylesheet
            + heading_stylesheet
            + section_stylesheet
            + paragraph_stylesheet
            + index_stylesheet
            + index_content_stylesheet
            + family_tree_stylesheet
            + references_stylesheet
            + footer_stylesheet
            + back_cover_stylesheet
        )