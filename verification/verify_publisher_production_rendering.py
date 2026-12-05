#!/usr/bin/env python3

"""
Verify Publisher Production rendering handoff.

This verification proves that Publisher resolves the
Production Profile ICC resource before final rendering and
passes the verified Output Intent path to the renderer.
"""

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.publisher.publication_section import (
    PublicationSection,
    PublicationSectionType,
)
from familybook.renderer.measurement_result import (
    MeasurementResult,
)
from familybook.renderer.rendering_result import (
    RenderingResult,
)


class FakeIccResourceResolver:

    def __init__(self):

        self.calls = []

    def resolve(
        self,
        reference: str,
        expected_checksum: str,
    ) -> Path:

        self.calls.append(
            (
                reference,
                expected_checksum,
            )
        )

        return Path(
            "/controlled/PSOcoated_v3.icc"
        )


class FakeRenderer:

    def __init__(self):

        self.rendering_request = None

    def measure(
        self,
        request,
    ):

        return MeasurementResult(
            success=True,
            boxes=(),
            exit_code=0,
            stdout="",
            stderr="",
        )

    def render(
        self,
        request,
    ):

        self.rendering_request = request

        return RenderingResult(
            success=True,
            output_path=request.output_path,
            exit_code=0,
            stdout="",
            stderr="",
        )


def main():

    expected_checksum = "a" * 64

    production_profile = SimpleNamespace(
        values=(
            SimpleNamespace(
                code="PDF_STANDARD",
                value_text="PDF/X-4",
            ),
            SimpleNamespace(
                code="ICC_PROFILE_REFERENCE",
                value_text="PSOcoated_v3.icc",
            ),
            SimpleNamespace(
                code="ICC_PROFILE_CHECKSUM",
                value_text=expected_checksum,
            ),
        )
    )

    family_tree = SimpleNamespace(
        chart_height=180.0,
    )

    assembly = SimpleNamespace(
        interior=(
            PublicationSection(
                section_type=(
                    PublicationSectionType.FAMILY_TREE
                ),
                content=family_tree,
            ),
            PublicationSection(
                section_type=(
                    PublicationSectionType.INDEX
                ),
                content=(),
            ),
        ),
        theme_properties=(
            SimpleNamespace(
                code=(
                    "PUBLICATION_ELEMENTS."
                    "INDEX.ENTRY_SPACING"
                ),
                value=2.0,
            ),
            SimpleNamespace(
                code=(
                    "PUBLICATION_ELEMENTS."
                    "INDEX.COLUMNS"
                ),
                value=2,
            ),
        ),
        production_profile=production_profile,
    )

    measurement_representation = SimpleNamespace(
        html="<html>measurement</html>",
    )

    final_representation = SimpleNamespace(
        publication_id=7,
        html="<html>final</html>",
        production_profile=production_profile,
    )

    class FakeRepresentationBuilder:

        def build_index_measurement(
            self,
            received_assembly,
        ):

            assert received_assembly is assembly

            return measurement_representation

        def build(
            self,
            received_assembly,
            index_pagination,
        ):

            assert received_assembly is assembly

            return final_representation

    resolver = FakeIccResourceResolver()
    renderer = FakeRenderer()

    service = PublisherService(
        icc_resource_resolver=resolver,
    )

    with patch.object(
        service,
        "build_publication_assembly",
        return_value=assembly,
    ), patch.object(
        service,
        "publication_output_path",
        return_value=Path(
            "/tmp/familybook-production.pdf"
        ),
    ), patch(
        "familybook.application.publisher."
        "publisher_service."
        "PublicationRepresentationBuilder",
        FakeRepresentationBuilder,
    ):

        result = service.render_publication(
            project_name="verification",
            publication_id=7,
            renderer=renderer,
        )

    assert result.success is True

    assert resolver.calls == [
        (
            "PSOcoated_v3.icc",
            expected_checksum,
        )
    ]

    assert renderer.rendering_request is not None

    assert (
        renderer.rendering_request.output_intent_path
        == "/controlled/PSOcoated_v3.icc"
    )

    assert (
        renderer.rendering_request.production_profile
        is production_profile
    )

    print(
        "[PASS] Publisher Production Rendering"
    )


if __name__ == "__main__":

    main()