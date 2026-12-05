"""
Publisher Application Services.

This module provides application-level services for the
Family Book Publisher subsystem.

Application services expose publication-generation
capabilities to external clients while preserving the
boundaries of Project, Layout, Production, and Publisher
components.
"""
from pathlib import Path
import hashlib
import inspect
import json
import subprocess

from familybook.db.project import (
    Project,
)
from familybook.db.contracts import ListArtifactPreflightRunsRequest

from familybook.publisher.publication_assembly_builder import (
    PublicationAssemblyBuilder,
)

from familybook.publisher.individual_index_builder import (
    IndividualIndexBuilder,
)

from familybook.application.layout.layout_service import (
    LayoutService,
)
from familybook.publisher.family_tree_content import (
    FamilyTreeContent,
)

from familybook.publisher.publisher_theme import (
    select_publisher_theme_properties,
)

from familybook.publisher.index_paginator import (
    IndexPaginator,
)

from familybook.publisher.references_builder import (
    ReferencesBuilder,
)
from familybook.publisher.references_paginator import (
    ReferencesPaginator,
)

from familybook.publisher.publication_representation_builder import (
    PublicationRepresentationBuilder,
)
from familybook.publisher.publication_section import (
    PublicationSectionType,
)
from familybook.renderer.measurement_request import (
    MeasurementRequest,
)
from familybook.renderer.renderer_adapter import (
    RendererAdapter,
)
from familybook.renderer.rendering_request import (
    RenderingRequest,
)
from familybook.renderer.rendering_result import (
    RenderingResult,
)
from familybook.production.publisher_render_capture import (
    publisher_render_capture_result,
)

from familybook.production.pdf_artifact_inspector import (
    PdfArtifactInspector,
)
from familybook.production.compliance_checker import (
    ProductionComplianceChecker,
)
from familybook.application.publisher.production_acceptance_result import (
    ProductionAcceptanceResult,
)


class PublisherService:
    """
    Application services for Family Book publishing.
    """

    def __init__(
        self,
        project=None,
        icc_resource_resolver=None,
    ):
        """
        Initialize the Publisher service.
        """

        self._project = project or Project()
        self.icc_resource_resolver = (
            icc_resource_resolver
        )
        
    def get_publication_inputs(
        self,
        publication_id: int,
    ):
        """
        Obtain the persistent inputs required
        for one Publication.
        """

        configuration = (
            self._project
            .get_publication_configuration(
                publication_id
            )
        )

        content = (
            self._project
            .get_publication_content(
                publication_id
            )
        )

        production_profile = (
            self._project
            .get_production_profile_by_id(
                configuration.production_profile_id
            )
        )

        return (
            configuration,
            content,
            production_profile,
        )

    def list_publications(
        self,
    ):
        """
        Obtain the Publications available
        in the current Project.
        """

        return self._project.list_publications()

    def create_publication(
        self,
        production_profile_id: int,
    ):
        """
        Create one Publication using an installed
        Production Profile.
        """

        return self._project.create_publication(
            production_profile_id
        )

    def set_publication_content(
        self,
        publication_id: int,
        content_type: str,
        content_text: str,
    ):
        """
        Create or replace one authored
        Publication content item.
        """

        return self._project.set_publication_content(
            publication_id,
            content_type,
            content_text,
        )

    def set_publication_contents(self, publication_id: int, contents: dict[str, str]):
        return self._project.set_publication_contents(publication_id, contents)

    def list_production_profiles(
        self,
    ):
        """
        Obtain the installed Production Profiles
        available in the current Project.
        """

        return self._project.list_production_profiles()
    
    def list_production_artifacts(self, publication_id: int | None = None):
        """Expose registered artifact metadata through the project service."""
        return self._project.list_production_artifacts(
            publication_id=publication_id
        )

    def list_artifact_preflight_runs(self, production_artifact_id: int):
        """Expose read-only preflight history to the Publication workspace."""
        return self._project._operations.execute(
            ListArtifactPreflightRunsRequest(production_artifact_id)
        )

    def register_production_pdf(
        self,
        *,
        project_name: str,
        publication_id: int,
        artifact_purpose: str,
    ):
        """Explicitly register the existing PDF; never render here.

        Generation metadata is observed at registration time, not a
        complete reproducible snapshot of the earlier render.
        """
        if artifact_purpose not in ("PREVIEW", "DEVELOPMENT", "FINAL"):
            raise ValueError("Unsupported artifact purpose")

        source_pdf = self.publication_output_path(
            project_name=project_name, publication_id=publication_id
        )
        if not source_pdf.is_file():
            raise FileNotFoundError("Generate the Publication PDF first")

        configuration = self._project.get_publication_configuration(
            publication_id
        )
        version_result = subprocess.run(
            ["prince", "--version"],
            capture_output=True, text=True, check=True, timeout=15,
        )
        version_line = version_result.stdout.splitlines()
        if not version_line or not version_line[0].startswith("Prince "):
            raise RuntimeError("Cannot determine Prince renderer version")
        renderer_version = version_line[0].removeprefix("Prince ").strip()
        if not renderer_version:
            raise RuntimeError("Prince renderer version is empty")

        generation_state = json.dumps(
            {
                "provenance_scope": "observed_at_registration",
                "publication_id": publication_id,
                "production_profile_id": configuration.production_profile_id,
                "renderer_name": "Prince",
                "renderer_version_observed_at_registration": renderer_version,
            },
            sort_keys=True,
        )
        return self._project.register_production_pdf(
            project_name=project_name,
            publication_id=publication_id,
            source_pdf=source_pdf,
            artifact_purpose=artifact_purpose,
            renderer_name="Prince",
            renderer_version=renderer_version,
            generation_state_version=1,
            generation_state=generation_state,
        )

    def bind_publication_stroke_evidence(
        self,
        *,
        project_name: str,
        publication_id: int,
        production_artifact_id: int,
        captured_render: tuple,
    ):
        """Read-only binding for an explicitly registered PDF.

        The caller must supply the outcome returned by the matching captured
        render invocation. PDF byte equality is verified by the binding layer.
        """
        from familybook.db.project_name import validate_project_name
        from familybook.db.project import PROJECT_DIRECTORY
        from familybook.production.stroke_artifact_binding import (
            bind_registered_stroke_evidence,
        )
        from familybook.production.render_stroke_capture import RenderStrokeCapture

        validate_project_name(project_name)
        if type(publication_id) is not int or publication_id <= 0:
            raise ValueError("publication_id must be positive")
        if type(production_artifact_id) is not int or production_artifact_id <= 0:
            raise ValueError("production_artifact_id must be positive")
        if not isinstance(captured_render, tuple) or len(captured_render) != 2:
            raise ValueError("A captured rendering outcome is required")
        render_result, stroke_capture = captured_render
        if not isinstance(render_result, RenderingResult) or not render_result.success:
            raise ValueError("Successful rendering is required")
        if not isinstance(stroke_capture, RenderStrokeCapture):
            raise ValueError("Successful rendering must include stroke capture")
        lookup = self._project.get_production_artifact(production_artifact_id)
        if not lookup.success or lookup.artifact is None:
            raise ValueError("Registered artifact was not found")
        artifact = lookup.artifact
        if (artifact.production_artifact_id != production_artifact_id
                or artifact.publication_id != publication_id):
            raise ValueError("Artifact does not belong to the publication")
        return bind_registered_stroke_evidence(
            render_result=render_result,
            stroke_capture=stroke_capture,
            artifact=artifact,
            project_directory=PROJECT_DIRECTORY / "output" / project_name,
        )

    def build_publication_assembly(
        self,
        project_name: str,
        publication_id: int,
        capture_strokes: bool = False,
    ):
        content_result = (
            self._project
            .get_publication_content(
                publication_id
            )
        )
        configuration = (
            self._project
            .get_publication_configuration(
                publication_id
            )
        )

        production_profile = (
            self._project
            .get_production_profile_by_id(
                configuration.production_profile_id
            )
        )
        theme_properties = (
            select_publisher_theme_properties(
                self._project
                .load_current_theme_properties()
            )
        )
        
        cover_background_image = None
        
        for property_value in theme_properties:
            if (
                property_value.code
                == "PUBLICATION_ELEMENTS.COVER.BACKGROUND_IMAGE"
            ):
                cover_background_asset = (
                    property_value.value
                )
                break
        else:
            cover_background_asset = None
            
        if cover_background_asset is not None:
            cover_background_image = (
                self._project.resolve_theme_image_asset(
                    cover_background_asset
                )
            )

        back_cover_background_image = None

        for property_value in theme_properties:
            if (
                property_value.code
                == (
                    "PUBLICATION_ELEMENTS.COVER.BACK."
                    "BACKGROUND_IMAGE"
                )
            ):
                back_cover_background_asset = (
                    property_value.value
                )
                break
        else:
            back_cover_background_asset = None

        if back_cover_background_asset is not None:
            back_cover_background_image = (
                self._project.resolve_theme_image_asset(
                    back_cover_background_asset
                )
            )

        layout_result = (
            LayoutService()
            .generate_publication(
                project_name,
                capture_strokes=capture_strokes,
            )
        )

        if capture_strokes:
            layout_result, stroke_capture = layout_result

        family_tree_content = FamilyTreeContent(
            html=layout_result.html,
            stylesheet=layout_result.stylesheet,
            body_html=layout_result.body_html,
            page_width=layout_result.page_width,
            page_height=layout_result.page_height,
            chart_x=layout_result.chart_x,
            chart_y=layout_result.chart_y,
            chart_width=layout_result.chart_width,
            chart_height=layout_result.chart_height,
            footer_x=layout_result.footer_x,
            footer_y=layout_result.footer_y,
            footer_width=layout_result.footer_width,
            footer_height=layout_result.footer_height,
            family_ids=layout_result.family_ids,
            chunk_count=layout_result.chunk_count,
            person_occurrences=(
                layout_result.person_occurrences
            ),
        )

        individual_index = IndividualIndexBuilder().build(
            persons=(
                self._project
                .get_publication_graph_data()
                .persons
            ),
            occurrences=(
                layout_result.person_occurrences
            ),
        )

        assembly = PublicationAssemblyBuilder().build(
            publication_id=publication_id,
            contents=content_result.contents,
            family_tree_content=(
                family_tree_content
            ),
            individual_index=(
                individual_index
            ),
            theme_properties=(
                theme_properties
            ),
            production_profile=production_profile,
            cover_background_image=cover_background_image,
            back_cover_background_image=(
                back_cover_background_image
            ),
        )

        if capture_strokes:
            return assembly, stroke_capture
        return assembly

    def publication_output_path(
        self,
        project_name: str,
        publication_id: int,
    ) -> Path:

        from familybook.db.project_name import validate_project_name

        validate_project_name(project_name)

        if type(publication_id) is not int or publication_id <= 0:
            raise ValueError("Invalid publication ID")

        projects_directory = (
            Path(__file__).resolve().parents[4]
            / "projects"
        ).resolve()

        output_root = projects_directory / "output"
        output_directory = output_root / project_name

        if output_root.is_symlink() or output_directory.is_symlink():
            raise ValueError("Unsafe publication output directory")

        output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        pdf_path = (
            output_directory
            / f"publication-{publication_id}.pdf"
        )

        if pdf_path.is_symlink():
            raise ValueError("Unsafe publication output file")

        if not pdf_path.resolve().is_relative_to(output_root):
            raise ValueError("Publication output path is outside its directory")

        return pdf_path

    def render_publication(
        self,
        project_name: str,
        publication_id: int,
        renderer: RendererAdapter,
        capture_strokes: bool = False,
    ) -> RenderingResult | tuple[RenderingResult, object | None]:

        output_path = str(
            self.publication_output_path(
                project_name=project_name,
                publication_id=publication_id,
            )
        )

        assembly_result = self.build_publication_assembly(
            project_name=project_name,
            publication_id=publication_id,
            **({"capture_strokes": True} if capture_strokes else {}),
        )
        if capture_strokes:
            assembly, stroke_capture = assembly_result
        else:
            assembly = assembly_result
            stroke_capture = None

        builder = PublicationRepresentationBuilder()

        measurement_representation = (
            builder.build_index_measurement(
                assembly
            )
        )

        index_section = next(
            section
            for section in assembly.interior
            if (
                section.section_type
                is PublicationSectionType.INDEX
            )
        )
    
        references_section = next(
            (
                section
                for section in assembly.interior
                if (
                    section.section_type
                    is PublicationSectionType.REFERENCES
                )
            ),
            None,
        )

        reference_entries = ()

        if references_section is not None:
            reference_entries = (
                ReferencesBuilder().build(
                    references_section.content
                )
            )

        family_tree = next(
            section.content
            for section in assembly.interior
            if (
                section.section_type
                is PublicationSectionType.FAMILY_TREE
            )
        )

        entry_spacing = next(
            property_
            for property_ in assembly.theme_properties
            if (
                property_.code
                == (
                    "PUBLICATION_ELEMENTS."
                    "INDEX.ENTRY_SPACING"
                )
            )
        )

        index_columns = next(
            property_
            for property_ in assembly.theme_properties
            if (
                property_.code
                == (
                    "PUBLICATION_ELEMENTS."
                    "INDEX.COLUMNS"
                )
            )
        )

        references_column_count = next(
            (
                property_
                for property_ in assembly.theme_properties
                if (
                    property_.code
                    == (
                        "PUBLICATION_ELEMENTS."
                        "REFERENCES.COLUMN_COUNT"
                    )
                )
            ),
            None,
        )

        references_entry_spacing = next(
            (
                property_
                for property_ in assembly.theme_properties
                if (
                    property_.code
                    == (
                        "PUBLICATION_ELEMENTS."
                        "REFERENCES.ENTRY_SPACING"
                    )
                )
            ),
            None,
        )

        element_ids = tuple(
            f"index-entry-{number:04d}"
            for number in range(
                1,
                len(index_section.content) + 1,
            )
        )

        measurement_result = renderer.measure(
            MeasurementRequest(
                html=measurement_representation.html,
                element_ids=element_ids,
                base_url=(
                    str(
                        Path(output_path)
                        .parent
                        .parent
                        .resolve()
                    )
                    + "/"
                ),
            )
        )

        if not measurement_result.success:

            return publisher_render_capture_result(
                RenderingResult(
                success=False,
                output_path=output_path,
                exit_code=(
                    measurement_result.exit_code
                ),
                stdout=measurement_result.stdout,
                stderr=measurement_result.stderr,
                ),
                capture_strokes=capture_strokes,
                stroke_capture=stroke_capture,
            )

        references_measurement_result = None

        if references_section is not None:
            if (
                references_column_count is None
                or references_entry_spacing is None
            ):
                raise ValueError(
                    "References Theme properties are incomplete."
                )

            references_measurement_representation = (
                builder.build_references_measurement(
                    assembly,
                    column_count=int(
                        references_column_count.value
                    ),
                )
            )

            reference_element_ids = (
                "references-heading",
            ) + tuple(
                f"reference-entry-{number:04d}"
                for number in range(
                    1,
                    len(reference_entries) + 1,
                )
            )

            references_measurement_result = renderer.measure(
                MeasurementRequest(
                    html=references_measurement_representation.html,
                    element_ids=reference_element_ids,
                    base_url=(
                        str(
                            Path(output_path)
                            .parent
                            .parent
                            .resolve()
                        )
                        + "/"
                    ),
                )
            )

            if not references_measurement_result.success:
                return publisher_render_capture_result(
                    RenderingResult(
                    success=False,
                    output_path=output_path,
                    exit_code=(
                        references_measurement_result.exit_code
                    ),
                    stdout=references_measurement_result.stdout,
                    stderr=references_measurement_result.stderr,
                    ),
                    capture_strokes=capture_strokes,
                    stroke_capture=stroke_capture,
                )

        points_per_mm = 72.0 / 25.4

        pagination = IndexPaginator().paginate(
            entries=index_section.content,
            measurements=measurement_result.boxes,
            column_height_points=(
                family_tree.chart_height
                * points_per_mm
            ),
            entry_spacing_points=(
                float(entry_spacing.value)
                * points_per_mm
            ),
            columns_per_page=int(
                index_columns.value
            ),
        )

        references_pagination = None

        if (
            references_section is not None
            and references_measurement_result is not None
        ):
            references_heading_measurement = (
                references_measurement_result.boxes[0]
            )

            references_entry_measurements = (
                references_measurement_result.boxes[1:]
            )

            references_column_height_points = (
                family_tree.chart_height
                * points_per_mm
                - references_heading_measurement.height
            )

            if references_column_height_points <= 0:
                raise ValueError(
                    "References heading consumes the available chart height."
                )

            references_pagination = (
                ReferencesPaginator().paginate(
                    entries=reference_entries,
                    measurements=(
                        references_entry_measurements
                    ),
                    column_height_points=(
                        references_column_height_points
                    ),
                    entry_spacing_points=(
                        float(
                            references_entry_spacing.value
                        )
                        * points_per_mm
                    ),
                    columns_per_page=int(
                        references_column_count.value
                    ),
                )
            )

        final_representation = builder.build(
            assembly,
            index_pagination=pagination,
            references_pagination=references_pagination,
        )

        production_profile = (
            final_representation.production_profile
        )

        output_intent_path = None

        if production_profile is not None:

            icc_reference = next(
                (
                    value.value_text
                    for value
                    in production_profile.values
                    if (
                        value.code
                        == "ICC_PROFILE_REFERENCE"
                    )
                ),
                None,
            )

            icc_checksum = next(
                (
                    value.value_text
                    for value
                    in production_profile.values
                    if (
                        value.code
                        == "ICC_PROFILE_CHECKSUM"
                    )
                ),
                None,
            )

            if (
                icc_reference is not None
                or icc_checksum is not None
            ):

                if (
                    icc_reference is None
                    or icc_checksum is None
                ):
                    raise ValueError(
                        "Production Profile ICC configuration "
                        "requires both ICC_PROFILE_REFERENCE "
                        "and ICC_PROFILE_CHECKSUM."
                    )

                if self.icc_resource_resolver is None:
                    raise RuntimeError(
                        "Production rendering requires an "
                        "ICC resource resolver."
                    )

                resolved_icc_path = (
                    self.icc_resource_resolver.resolve(
                        reference=icc_reference,
                        expected_checksum=icc_checksum,
                    )
                )

                output_intent_path = str(
                    resolved_icc_path
                )

        result = renderer.render(
            RenderingRequest(
                publication_id=(
                    final_representation.publication_id
                ),
                html=final_representation.html,
                production_profile=(
                    production_profile
                ),
                output_path=output_path,
                output_intent_path=(
                    output_intent_path
                ),
                base_path=(
                    str(
                        Path(output_path)
                        .parent
                        .parent
                        .resolve()
                    )
                    + "/"
                ),
            )
        )
        return publisher_render_capture_result(
            result,
            capture_strokes=capture_strokes,
            stroke_capture=stroke_capture,
        )

    def load_current_theme_properties(
        self,
        project_name: str,
    ):
        """
        Load the current resolved Theme properties
        for Publisher use.
        """

        self._project.open_project(
            project_name
        )

        try:

            return (
                self._project
                .load_current_theme_properties()
            )

        finally:

            self._project.close_project()
            
    def load_publisher_theme_properties(
        self,
        project_name: str,
    ):
        """
        Load the resolved Theme properties owned by
        the Publisher subsystem.
        """

        properties = (
            self.load_current_theme_properties(
                project_name
            )
        )

        return (
            select_publisher_theme_properties(
                properties
            )
        )

    def evaluate_production_acceptance(
        self,
        project_name: str,
        publication_id: int,
        renderer: RendererAdapter,
    ) -> ProductionAcceptanceResult:
        """
        Render a candidate Publication PDF and evaluate
        its technical Production compliance.

        This does not retain the candidate as a controlled
        Production Artifact and does not perform human
        approval.
        """

        # Legacy injected renderers may not implement the optional capture
        # contract. Keep their invocation and return type unchanged.
        supports_capture = (
            "capture_strokes" in inspect.signature(
                self.render_publication
            ).parameters
        )
        rendered = self.render_publication(
            project_name=project_name,
            publication_id=publication_id,
            renderer=renderer,
            **({"capture_strokes": True} if supports_capture else {}),
        )
        if supports_capture:
            if not isinstance(rendered, tuple) or len(rendered) != 2:
                raise ValueError("Captured Publisher render must return a pair")
            rendering_result, stroke_capture = rendered
        else:
            rendering_result = rendered
            stroke_capture = None

        if not rendering_result.success:
            return ProductionAcceptanceResult(
                rendering_result=rendering_result,
                artifact_inspection=None,
                compliance_result=None,
            )

        artifact_inspection = (
            PdfArtifactInspector().inspect(
                Path(rendering_result.output_path)
            )
        )

        (
            _configuration,
            _content,
            production_profile,
        ) = self.get_publication_inputs(
            publication_id
        )

        production_profile = (
            self._project.get_production_profile_definition_by_id(
                production_profile.production_profile_id
            )
        )

        checker = ProductionComplianceChecker()
        if supports_capture:
            from familybook.production.render_stroke_capture import (
                RenderStrokeCapture,
            )
            from familybook.production.stroke_geometry_evidence import (
                StrokeGeometryEvidence,
            )

            # Candidate PDFs are not registered artifacts. Bind the captured
            # measurements to the actual candidate bytes, not a database ID.
            candidate_sha256 = hashlib.sha256(
                Path(rendering_result.output_path).read_bytes()
            ).hexdigest()
            stroke_evidence = (
                StrokeGeometryEvidence(
                    artifact_sha256=candidate_sha256,
                    source="FAMILYBOOK_RENDER_GEOMETRY",
                    measurements=stroke_capture.measurements,
                )
                if isinstance(stroke_capture, RenderStrokeCapture)
                else None
            )
            compliance_result = checker.check(
                production_profile,
                artifact_inspection,
                stroke_evidence=stroke_evidence,
                artifact_sha256=candidate_sha256,
            )
        else:
            compliance_result = checker.check(
                production_profile,
                artifact_inspection,
            )

        return ProductionAcceptanceResult(
            rendering_result=rendering_result,
            artifact_inspection=artifact_inspection,
            compliance_result=compliance_result,
        )