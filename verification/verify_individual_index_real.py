#!/usr/bin/env python3

"""
Verify Individual Index generation using
the real demo Publication data.

Stage 7 real-data verification.
"""

from familybook.db.project import Project
from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.individual_index_builder import (
    IndividualIndexBuilder,
)
from familybook.publisher.publication_section import (
    PublicationSectionType,
)


PROJECT_NAME = "demo"

project = Project()

project.open_project(
    PROJECT_NAME
)

try:
    graph_data = (
        project.get_publication_graph_data()
    )

    persons = graph_data.persons

finally:
    project.close_project()


assert persons

print(
    f"Publication Persons: {len(persons)}"
)

project = Project()

project.open_project(
    PROJECT_NAME
)

try:
    service = PublisherService(
        project=project
    )

    assembly = (
        service.build_publication_assembly(
            project_name=PROJECT_NAME,
            publication_id=1,
        )
    )

finally:
    project.close_project()

family_tree_section = next(
    section
    for section in assembly.interior
    if section.section_type
    is PublicationSectionType.FAMILY_TREE
)

occurrences = (
    family_tree_section
    .content
    .person_occurrences
)

assert occurrences

print(
    f"Person Occurrences: {len(occurrences)}"
)

builder = IndividualIndexBuilder()

entries = builder.build(
    persons=persons,
    occurrences=occurrences,
)

assert entries

print(
    f"Index Entries: {len(entries)}"
)

entry_by_person = {
    entry.person_id: entry
    for entry in entries
}

for occurrence in occurrences:

    assert occurrence.person_id in entry_by_person

    assert (
        occurrence.destination_id
        in entry_by_person[
            occurrence.person_id
        ].destinations
    )