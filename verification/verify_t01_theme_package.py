#!/usr/bin/env python3

from familybook.theme.model import Theme


def main():
    theme = Theme()

    assert isinstance(theme.assets.fonts, dict)
    assert isinstance(theme.assets.symbols, dict)
    assert isinstance(theme.assets.images, dict)
    assert "primary" in theme.assets.fonts
    assert "secondary" in theme.assets.fonts
    assert "monospace" in theme.assets.fonts

    print("[PASS] Font Assets created")
    assert "birth" in theme.assets.symbols
    assert "death" in theme.assets.symbols

    print("[PASS] Symbol Assets created")
    assert "background" in theme.assets.images
    assert "watermark" in theme.assets.images
    assert "publisher_logo" in theme.assets.images
    assert "family_crest" in theme.assets.images

    print("[PASS] Image Assets created")
    print("[PASS] Assets created")

    assert isinstance(theme.page.physical_dimensions, dict)
    assert isinstance(theme.page.margins, dict)
    assert isinstance(theme.page.regions, dict)
    assert isinstance(theme.page.background, dict)
    assert isinstance(theme.page.border, dict)
    assert theme.page.physical_dimensions["width"] is None
    assert theme.page.physical_dimensions["height"] is None
    assert theme.page.physical_dimensions["orientation"] is None

    assert theme.page.margins["top"] is None
    assert theme.page.margins["bottom"] is None
    assert theme.page.margins["inside"] is None
    assert theme.page.margins["outside"] is None

    assert theme.page.regions["header"]["height"] is None
    assert theme.page.regions["header"]["padding"] is None
    assert theme.page.regions["content"]["padding"] is None
    assert theme.page.regions["footer"]["height"] is None
    assert theme.page.regions["footer"]["padding"] is None

    assert theme.page.background["background_color"] is None
    assert theme.page.background["background_image"] is None

    print("[PASS] Page created")
    assert theme.page.border["visible"] is None
    assert theme.page.border["width"] is None
    assert theme.page.border["style"] is None
    assert theme.page.border["color"] is None
    assert theme.page.border["corner_radius"] is None
    assert theme.chart.background["background_color"] is None
    assert theme.chart.background["background_image"] is None
    assert theme.chart.spacing["margin"]["top"] is None
    assert theme.chart.spacing["margin"]["bottom"] is None
    assert theme.chart.spacing["margin"]["left"] is None
    assert theme.chart.spacing["margin"]["right"] is None

    assert theme.chart.spacing["padding"]["top"] is None
    assert theme.chart.spacing["padding"]["bottom"] is None
    assert theme.chart.spacing["padding"]["left"] is None
    assert theme.chart.spacing["padding"]["right"] is None
    assert theme.chart.border["visible"] is None
    assert theme.chart.border["width"] is None
    assert theme.chart.border["style"] is None
    assert theme.chart.border["color"] is None
    assert theme.chart.border["corner_radius"] is None
    assert theme.chart.title["visible"] is None
    assert theme.chart.title["position"] is None

    assert theme.chart.title["typography"]["font"] is None
    assert theme.chart.title["typography"]["size"] is None
    assert theme.chart.title["typography"]["weight"] is None
    assert theme.chart.title["typography"]["color"] is None

    assert theme.chart.title["alignment"] is None

    assert theme.chart.title["spacing"]["top_margin"] is None
    assert theme.chart.title["spacing"]["bottom_margin"] is None
    assert isinstance(theme.chart.spacing, dict)
    assert isinstance(theme.chart.border, dict)
    assert isinstance(theme.chart.title, dict)

    print("[PASS] Chart created")

    assert isinstance(theme.person_box.presentation_variants, dict)
    assert isinstance(theme.person_box.geometry, dict)
    assert isinstance(theme.person_box.interior_layout, dict)

    assert "default" in theme.person_box.presentation_variants
    assert "male" in theme.person_box.presentation_variants
    assert "female" in theme.person_box.presentation_variants

    for variant_name in ("default", "male", "female"):
        variant = theme.person_box.presentation_variants[variant_name]

        assert isinstance(variant["fill"], dict)
        assert isinstance(variant["border"], dict)
        assert isinstance(variant["name"], dict)
        assert isinstance(variant["birth"], dict)
        assert isinstance(variant["death"], dict)
        assert isinstance(variant["publication_number"], dict)

    print("[PASS] PersonBox Presentation Variants created")

    assert theme.person_box.geometry["width"] is None
    assert theme.person_box.geometry["height"] is None

    assert theme.person_box.interior_layout["padding"]["top"] is None
    assert theme.person_box.interior_layout["padding"]["bottom"] is None
    assert theme.person_box.interior_layout["padding"]["left"] is None
    assert theme.person_box.interior_layout["padding"]["right"] is None

    print("[PASS] PersonBox created")

    assert isinstance(theme.relationship_lines.relationship_types, dict)
    assert isinstance(theme.relationship_lines.parent_child, dict)
    assert isinstance(theme.relationship_lines.spouse, dict)
    assert "parent_child" in theme.relationship_lines.relationship_types
    assert "spouse" in theme.relationship_lines.relationship_types

    assert theme.relationship_lines.parent_child["width"] is None
    assert theme.relationship_lines.parent_child["style"] is None
    assert theme.relationship_lines.parent_child["color"] is None

    assert theme.relationship_lines.spouse["width"] is None
    assert theme.relationship_lines.spouse["style"] is None
    assert theme.relationship_lines.spouse["color"] is None

    print("[PASS] RelationshipLines created")

    assert isinstance(theme.publication.cover, dict)
    assert isinstance(theme.publication.text_sections, dict)
    assert isinstance(theme.publication.footer, dict)
    assert isinstance(theme.publication.page_numbers, dict)
    assert isinstance(theme.publication.table_of_contents, dict)
    assert theme.publication.cover["background"]["background_color"] is None
    assert theme.publication.cover["background"]["background_image"] is None

    assert theme.publication.cover["border"]["visible"] is None
    assert theme.publication.cover["border"]["width"] is None
    assert theme.publication.cover["border"]["style"] is None
    assert theme.publication.cover["border"]["color"] is None

    assert theme.publication.cover["title"]["visible"] is None
    assert theme.publication.cover["title"]["font"] is None
    assert theme.publication.cover["title"]["size"] is None
    assert theme.publication.cover["title"]["weight"] is None
    assert theme.publication.cover["title"]["color"] is None
    assert theme.publication.cover["title"]["alignment"] is None
    assert theme.publication.text_sections["heading"]["font"] is None
    assert theme.publication.text_sections["heading"]["size"] is None
    assert theme.publication.text_sections["heading"]["weight"] is None
    assert theme.publication.text_sections["heading"]["color"] is None
    assert theme.publication.text_sections["heading"]["alignment"] is None

    assert theme.publication.text_sections["body"]["font"] is None
    assert theme.publication.text_sections["body"]["size"] is None
    assert theme.publication.text_sections["body"]["weight"] is None
    assert theme.publication.text_sections["body"]["color"] is None
    assert theme.publication.text_sections["body"]["alignment"] is None
    assert theme.publication.text_sections["body"]["line_spacing"] is None
    assert theme.publication.footer["visible"] is None

    assert theme.publication.footer["border"]["visible"] is None
    assert theme.publication.footer["border"]["width"] is None
    assert theme.publication.footer["border"]["style"] is None
    assert theme.publication.footer["border"]["color"] is None

    assert theme.publication.footer["background"]["background_color"] is None

    assert theme.publication.footer["typography"]["font"] is None
    assert theme.publication.footer["typography"]["size"] is None
    assert theme.publication.footer["typography"]["weight"] is None
    assert theme.publication.footer["typography"]["color"] is None

    assert theme.publication.footer["alignment"] is None
    assert theme.publication.text_sections["spacing"]["paragraph_spacing"] is None
    assert theme.publication.text_sections["spacing"]["section_top_margin"] is None
    assert theme.publication.text_sections["spacing"]["section_bottom_margin"] is None
    assert theme.publication.cover["subtitle"]["visible"] is None
    assert theme.publication.cover["subtitle"]["font"] is None
    assert theme.publication.cover["subtitle"]["size"] is None
    assert theme.publication.cover["subtitle"]["weight"] is None
    assert theme.publication.cover["subtitle"]["color"] is None
    assert theme.publication.cover["subtitle"]["alignment"] is None
    print("[PASS] Publication created")
    assert theme.publication.page_numbers["visible"] is None
    assert theme.publication.page_numbers["position"] is None
    assert theme.publication.page_numbers["alignment"] is None

    assert theme.publication.page_numbers["typography"]["font"] is None
    assert theme.publication.page_numbers["typography"]["size"] is None
    assert theme.publication.page_numbers["typography"]["weight"] is None
    assert theme.publication.page_numbers["typography"]["color"] is None
    assert isinstance(theme.index.presentation, dict)
    assert theme.publication.table_of_contents["visible"] is None

    assert theme.publication.table_of_contents["heading"]["font"] is None
    assert theme.publication.table_of_contents["heading"]["size"] is None
    assert theme.publication.table_of_contents["heading"]["weight"] is None
    assert theme.publication.table_of_contents["heading"]["color"] is None
    assert theme.publication.table_of_contents["heading"]["alignment"] is None

    assert theme.publication.table_of_contents["entry"]["font"] is None
    assert theme.publication.table_of_contents["entry"]["size"] is None
    assert theme.publication.table_of_contents["entry"]["weight"] is None
    assert theme.publication.table_of_contents["entry"]["color"] is None

    assert theme.publication.table_of_contents["page_number"]["font"] is None
    assert theme.publication.table_of_contents["page_number"]["size"] is None
    assert theme.publication.table_of_contents["page_number"]["weight"] is None
    assert theme.publication.table_of_contents["page_number"]["color"] is None
    assert theme.index.presentation["visible"] is None

    assert theme.index.presentation["heading"]["font"] is None
    assert theme.index.presentation["heading"]["size"] is None
    assert theme.index.presentation["heading"]["weight"] is None
    assert theme.index.presentation["heading"]["color"] is None
    assert theme.index.presentation["heading"]["alignment"] is None

    assert theme.index.presentation["entry"]["font"] is None
    assert theme.index.presentation["entry"]["size"] is None
    assert theme.index.presentation["entry"]["weight"] is None
    assert theme.index.presentation["entry"]["color"] is None

    assert theme.index.presentation["publication_number"]["visible"] is None
    assert theme.index.presentation["publication_number"]["font"] is None
    assert theme.index.presentation["publication_number"]["size"] is None
    assert theme.index.presentation["publication_number"]["weight"] is None
    assert theme.index.presentation["publication_number"]["color"] is None

    assert theme.index.presentation["page_number"]["font"] is None
    assert theme.index.presentation["page_number"]["size"] is None
    assert theme.index.presentation["page_number"]["weight"] is None
    assert theme.index.presentation["page_number"]["color"] is None

    assert theme.index.presentation["leader_dots"]["visible"] is None

    assert theme.index.presentation["layout"]["columns"] is None
    assert theme.index.presentation["layout"]["entry_spacing"] is None
    assert theme.publication.table_of_contents["leader_dots"]["visible"] is None
    assert theme.publication.table_of_contents["spacing"]["entry_spacing"] is None
    print("[PASS] Index created")
    print("[PASS] Theme object created")
    print(theme)


if __name__ == "__main__":
    main()