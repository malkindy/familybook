#!/usr/bin/env python3

"""
Verify PublisherService builds a real PublicationAssembly.
"""

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.publication_section import (
    PublicationSectionType,
)


def main():

    service = PublisherService()

    service._project.open_project(
        "demo"
    )

    try:
        assembly = service.build_publication_assembly(
            project_name="demo",
            publication_id=1,
        )

        assert assembly.publication_id == 1
        
        assert assembly.production_profile is not None

        assert (
            assembly.production_profile.production_profile_id
            == 1
        )

        assert (
            assembly.interior[0].section_type
            == PublicationSectionType.TITLE_PAGE
        )

        assert (
            assembly.interior[-2].section_type
            == PublicationSectionType.FAMILY_TREE
        )

        family_tree = assembly.interior[-2].content
        occurrences = family_tree.person_occurrences
        assert all(
            occurrence.destination_id
            for occurrence in occurrences
        )
        person_destinations = {}

        for occurrence in occurrences:
            person_destinations.setdefault(
            occurrence.person_id,
                set(),
            ).add(
                occurrence.destination_id
                )
        assert any(
            len(destinations) > 1
            for destinations
            in person_destinations.values()
        )
        assert family_tree is not None
        assert len(family_tree.html) > 0
        assert len(family_tree.family_ids) > 0
        assert family_tree.chunk_count > 0
        assert len(family_tree.person_occurrences) > 0

        assert (
            assembly.interior[-1].section_type
            == PublicationSectionType.INDEX
        )

        individual_index = assembly.interior[-1].content

        assert individual_index is not None
        assert len(individual_index) == 124

        assert assembly.theme_properties

        assert len(
            assembly.theme_properties
        ) == 105

        print(
            "[PASS] PublisherService Publication assembly"
        )

        print(
            "Publication ID:",
            assembly.publication_id,
        )

        print(
            "Sections:",
            [
                section.section_type.value
                for section in assembly.interior
            ],
        )
        
        print(
            "Theme properties:",
            len(
                assembly.theme_properties
            ),
        )

    finally:
        service._project.close_project()


if __name__ == "__main__":
    main()