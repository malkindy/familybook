from familybook.publisher.cover_assembly import (
    CoverAssembly,
    CoverComponent,
)
from familybook.publisher.publication_assembly import (
    PublicationAssembly,
)
from familybook.publisher.publication_section import (
    PUBLICATION_SECTION_RULES,
    PublicationSection,
    PublicationSectionType,
)


class PublicationAssemblyBuilder:
    """
    Build the logical runtime Publication Assembly.
    """

    def build(
        self,
        publication_id: int,
        contents,
        family_tree_content=None,
        individual_index=None,
        theme_properties=(),
        production_profile=None,
        cover_background_image=None,
        back_cover_background_image=None,
    ) -> PublicationAssembly:

            content_by_type = {
                item.content_type: item.content_text
                for item in contents
            }

            cover = CoverAssembly(
                front_cover=CoverComponent(
                    content={
                        "title": content_by_type.get(
                            "TITLE"
                        ),
                        "subtitle": content_by_type.get(
                            "SUBTITLE"
                        ),
                    },
                    background_image=cover_background_image,
                ),
                back_cover=CoverComponent(
                    content={
                        "text": content_by_type.get(
                            "BACK_COVER_TEXT"
                        ),
                    },
                    background_image=(
                        back_cover_background_image
                    ),
                ),
            )

            interior = []

            interior.append(
                PublicationSection(
                    section_type=(
                        PublicationSectionType.TITLE_PAGE
                    ),
                    content={
                        "title": content_by_type.get(
                            "TITLE"
                        ),
                        "subtitle": content_by_type.get(
                            "SUBTITLE"
                        ),
                    },
                    identity="title-page",
                )
            )

            for rule in PUBLICATION_SECTION_RULES:

                content = None

                if (
                    rule.section_type
                    == PublicationSectionType.FAMILY_TREE
                ):
                    content = family_tree_content

                if (
                    rule.section_type
                    == PublicationSectionType.INDEX
                ):
                    content = individual_index

                if rule.content_type is not None:

                    content = content_by_type.get(
                        rule.content_type
                    )

                    if not content and not rule.required:
                        continue

                interior.append(
                    PublicationSection(
                        section_type=rule.section_type,
                        content=content,
                        identity=rule.identity,
                    )
                )

            return PublicationAssembly(
                publication_id=publication_id,
                cover=cover,
                interior=tuple(interior),
                theme_properties=tuple(
                    theme_properties
                ),
                production_profile=production_profile,
            )