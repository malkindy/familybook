#!/usr/bin/env python3

"""
FB-9100 Stage 9 real Publication Representation verification.

Builds the real demo Publication through PublisherService
and verifies the complete renderer-facing representation.
"""

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)
from familybook.publisher.publication_section import (
    PublicationSectionType,
)
from familybook.publisher.publication_stylesheet_builder import (
    PublicationStylesheetBuilder,
)


def main():

    service = PublisherService()

    service._project.open_project(
        "demo"
    )

    try:

        # --------------------------------------------------
        # Build the real logical Publication.
        # --------------------------------------------------

        assembly = (
            service.build_publication_assembly(
                project_name="demo",
                publication_id=1,
            )
        )

        assert assembly.publication_id == 1

        # --------------------------------------------------
        # Canonical Version 1 section order.
        # --------------------------------------------------

        section_types = tuple(
            section.section_type
            for section in assembly.interior
        )

        assert section_types == (
            PublicationSectionType.TITLE_PAGE,
            PublicationSectionType.FAMILY_TREE,
            PublicationSectionType.INDEX,
        )

        # --------------------------------------------------
        # Theme.
        # --------------------------------------------------

        assert len(
            assembly.theme_properties
        ) == 105

        # --------------------------------------------------
        # Production Profile.
        # --------------------------------------------------

        assert assembly.production_profile is not None

        assert (
            assembly.production_profile
            .production_profile_id
            == 1
        )

        # --------------------------------------------------
        # Family Tree / Layout presentation.
        # --------------------------------------------------

        family_tree_section = next(
            section
            for section in assembly.interior
            if section.section_type
            is PublicationSectionType.FAMILY_TREE
        )

        family_tree = family_tree_section.content

        publisher_stylesheet = (
            PublicationStylesheetBuilder()
            .build(
                assembly.theme_properties,
                family_tree_content=family_tree,
            )
        )

        assert publisher_stylesheet

        assert len(
            family_tree.family_ids
        ) == 31

        assert (
            family_tree.chunk_count
            == 395
        )

        assert len(
            family_tree.person_occurrences
        ) == 4250

        assert family_tree.body_html
        assert family_tree.stylesheet

        # --------------------------------------------------
        # Individual Index.
        # --------------------------------------------------

        index_section = next(
            section
            for section in assembly.interior
            if section.section_type
            is PublicationSectionType.INDEX
        )

        individual_index = index_section.content

        assert len(
            individual_index
        ) == 124

        # --------------------------------------------------
        # Build renderer-facing representation.
        # --------------------------------------------------

        representation = (
            PublicationRepresentationBuilder()
            .build(
                assembly
            )
        )

        assert (
            representation.publication_id
            == assembly.publication_id
        )

        assert (
            representation.production_profile
            is assembly.production_profile
        )

        html = representation.html

        assert html.startswith(
            "<!DOCTYPE html>"
        )

        # --------------------------------------------------
        # Publisher and Layout styling must both survive.
        # --------------------------------------------------

        assert publisher_stylesheet in html
        assert family_tree.stylesheet in html

        # --------------------------------------------------
        # Layout body must be incorporated without
        # reconstructing its geometry.
        # --------------------------------------------------

        assert family_tree.body_html in html

        # --------------------------------------------------
        # Verify a real Layout destination survives and the
        # Index contains a reference to that destination.
        # --------------------------------------------------

        occurrence = (
            family_tree.person_occurrences[0]
        )

        destination = occurrence.destination_id

        assert (
            f'id="{destination}"'
            in html
        )

        matching_index_entry = next(
            entry
            for entry in individual_index
            if (
                entry.person_id
                == occurrence.person_id
                and destination
                in entry.destinations
            )
        )

        assert matching_index_entry

        assert (
            f'href="#{destination}"'
            in html
        )

        # --------------------------------------------------
        # Renderer-facing structural sections.
        # --------------------------------------------------

        assert (
            '<section class="title-page">'
            in html
        )

        assert (
            '<section class="individual-index">'
            in html
        )

        # --------------------------------------------------
        # Result.
        # --------------------------------------------------

        print(
            "[PASS] FB-9100 Stage 9 real "
            "Publication Representation"
        )

        print(
            "Publication ID:",
            assembly.publication_id,
        )

        print(
            "Families:",
            len(
                family_tree.family_ids
            ),
        )

        print(
            "Chart Chunks:",
            family_tree.chunk_count,
        )

        print(
            "Person Occurrences:",
            len(
                family_tree.person_occurrences
            ),
        )

        print(
            "Index Entries:",
            len(
                individual_index
            ),
        )

        print(
            "Theme Properties:",
            len(
                assembly.theme_properties
            ),
        )

        print(
            "Production Profile:",
            (
                assembly.production_profile
                .production_profile_id
            ),
        )

        print(
            "Representation HTML:",
            len(html),
            "characters",
        )

    finally:

        service._project.close_project()


if __name__ == "__main__":

    main()