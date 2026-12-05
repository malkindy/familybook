from dataclasses import dataclass, field


@dataclass
class Assets:
    fonts: dict = field(
        default_factory=lambda: {
            "primary": None,
            "secondary": None,
            "monospace": None,
        }
    )
    symbols: dict = field(
        default_factory=lambda: {
            "birth": None,
            "death": None,
        }
    )
    images: dict = field(
        default_factory=lambda: {
            "background": None,
            "back_background": None,
            "watermark": None,
            "publisher_logo": None,
            "family_crest": None,
        }
    )


@dataclass
class Page:
    physical_dimensions: dict = field(
        default_factory=lambda: {
            "width": None,
            "height": None,
            "orientation": None,
        }
    )
    margins: dict = field(
        default_factory=lambda: {
            "top": None,
            "bottom": None,
            "inside": None,
            "outside": None,
        }
    )
    regions: dict = field(
        default_factory=lambda: {
            "header": {
                "height": None,
                "padding": None,
            },
            "content": {
                "padding": None,
            },
            "footer": {
                "height": None,
                "padding": None,
            },
        }
    )
    background: dict = field(
        default_factory=lambda: {
            "background_color": None,
            "background_image": None,
        }
    )
    border: dict = field(
        default_factory=lambda: {
            "visible": None,
            "width": None,
            "style": None,
            "color": None,
            "corner_radius": None,
        }
    )


@dataclass
class Chart:
    background: dict = field(
        default_factory=lambda: {
            "background_color": None,
            "background_image": None,
        }
    )
    spacing: dict = field(
        default_factory=lambda: {
            "margin": {
                "top": None,
                "bottom": None,
                "left": None,
                "right": None,
            },
            "padding": {
                "top": None,
                "bottom": None,
                "left": None,
                "right": None,
            },
            "layout": {
                "sibling_gap": None,
                "generation_gap": None,
                "spouse_gap": None,
                "child_row_gap": None,
                "child_row_routing_corridor": None,
                "family_gap": None,
            },
        }
    )
    border: dict = field(
        default_factory=lambda: {
            "visible": None,
            "width": None,
            "style": None,
            "color": None,
            "corner_radius": None,
        }
    )
    title: dict = field(
        default_factory=lambda: {
            "visible": None,
            "position": None,
            "typography": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
            "alignment": None,
            "spacing": {
                "top_margin": None,
                "bottom_margin": None,
            },
        }
    )


@dataclass
class PersonBox:
    presentation_variants: dict = field(
        default_factory=lambda: {
            "default": {
                "fill": {
                    "background_color": None,
                },
                "border": {
                    "visible": None,
                    "width": None,
                    "style": None,
                    "color": None,
                    "corner_radius": None,
                },
                "name": {
                    "visible": None,
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                    "alignment": None,
                    "layout": {
                        "line_spacing": None,
                    },
                },
                "birth": {
                    "visible": None,
                },
                "death": {
                    "visible": None,
                },
                "life": {
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                    "alignment": None,
                    "position": None,
                },
                "publication_number": {
                    "visible": None,
                    "position": None,
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                },
            },
            "male": {
                "fill": {
                    "background_color": None,
                },
                "border": {
                    "visible": None,
                    "width": None,
                    "style": None,
                    "color": None,
                    "corner_radius": None,
                },
                "name": {
                    "visible": None,
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                    "alignment": None,
                    "layout": {
                        "line_spacing": None,
                    },
                },
                "birth": {
                    "visible": None,
                },
                "death": {
                    "visible": None,
                },
                "life": {
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                    "alignment": None,
                    "position": None,
                },
                "publication_number": {
                    "visible": None,
                    "position": None,
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                },
            },
            "female": {
                "fill": {
                    "background_color": None,
                },
                "border": {
                    "visible": None,
                    "width": None,
                    "style": None,
                    "color": None,
                    "corner_radius": None,
                },
                "name": {
                    "visible": None,
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                    "alignment": None,
                    "layout": {
                        "line_spacing": None,
                    },
                },
                "birth": {
                    "visible": None,
                },
                "death": {
                    "visible": None,
                },
                "life": {
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                    "alignment": None,
                    "position": None,
                },
                "publication_number": {
                    "visible": None,
                    "position": None,
                    "typography": {
                        "font": None,
                        "size": None,
                        "weight": None,
                        "color": None,
                    },
                },
            },
        }
    )

    geometry: dict = field(
        default_factory=lambda: {
            "width": None,
            "height": None,
        }
    )

    interior_layout: dict = field(
        default_factory=lambda: {
            "padding": {
                "top": None,
                "bottom": None,
                "left": None,
                "right": None,
            }
        }
    )

@dataclass
class RelationshipLines:
    relationship_types: dict = field(
        default_factory=lambda: {
            "parent_child": {},
            "spouse": {},
        }
    )
    parent_child: dict = field(
        default_factory=lambda: {
            "width": None,
            "style": None,
            "color": None,
        }
    )
    spouse: dict = field(
        default_factory=lambda: {
            "width": None,
            "style": None,
            "color": None,
        }
    )


@dataclass
class Publication:
    cover: dict = field(
        default_factory=lambda: {
            "background": {
                "background_color": None,
                "background_image": None,
            },
            "border": {
                "visible": None,
                "width": None,
                "style": None,
                "color": None,
            },
            "title": {
                "visible": None,
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
                "alignment": None,
            },
            "subtitle": {
                "visible": None,
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
                "alignment": None,
            },
            "back": {
                "background": {
                    "background_color": None,
                    "background_image": None,
                },
                "border": {
                    "visible": None,
                    "width": None,
                    "style": None,
                    "color": None,
                },
                "text": {
                    "visible": None,
                    "font": None,
                    "size": None,
                    "weight": None,
                    "color": None,
                    "alignment": None,
                },
            },
        }
    )
    text_sections: dict = field(
        default_factory=lambda: {
            "heading": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
                "alignment": None,
            },
            "body": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
                "alignment": None,
                "line_spacing": None,
            },
            "spacing": {
                "paragraph_spacing": None,
                "section_top_margin": None,
                "section_bottom_margin": None,
            },
        }
    )
    
    references: dict = field(
        default_factory=lambda: {
            "column_count": None,
            "entry_spacing": None,
        }
    )
    
    footer: dict = field(
        default_factory=lambda: {
            "visible": None,
            "border": {
                "visible": None,
                "width": None,
                "style": None,
                "color": None,
            },
            "background": {
                "background_color": None,
            },
            "typography": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
            "alignment": None,
        }
    )
    page_numbers: dict = field(
        default_factory=lambda: {
            "visible": None,
            "position": None,
            "alignment": None,
            "typography": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
        }
    )
    table_of_contents: dict = field(
        default_factory=lambda: {
            "visible": None,
            "heading": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
                "alignment": None,
            },
            "entry": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
            "page_number": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
            "leader_dots": {
                "visible": None,
            },
            "spacing": {
                "entry_spacing": None,
            },
        }
    )


@dataclass
class Index:
    presentation: dict = field(
        default_factory=lambda: {
            "visible": None,
            "heading": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
                "alignment": None,
            },
            "entry": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
            "publication_number": {
                "visible": None,
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
            "page_number": {
                "font": None,
                "size": None,
                "weight": None,
                "color": None,
            },
            "leader_dots": {
                "visible": None,
            },
            "layout": {
                "columns": None,
                "entry_spacing": None,
            },
        }
    )


@dataclass
class Theme:
    assets: Assets = field(default_factory=Assets)
    page: Page = field(default_factory=Page)
    chart: Chart = field(default_factory=Chart)
    person_box: PersonBox = field(default_factory=PersonBox)
    relationship_lines: RelationshipLines = field(
        default_factory=RelationshipLines
    )
    publication: Publication = field(default_factory=Publication)
    index: Index = field(default_factory=Index)