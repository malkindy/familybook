from pathlib import Path

import pikepdf
from familybook.production.pdf_output_intent import inspect_output_intents
from familybook.production.pdf_structural_inspection import inspect_structural_objects
from familybook.production.pdf_transparency import inspect_transparency

from familybook.production.pdf_page_geometry import normalize_box

from familybook.production.artifact_inspection import (
    ArtifactInspection,
    OverprintInspection,
    WhiteOverprintEvidence,
    ImageInspection,
)

from familybook.production.pdf_font_inventory import inspect_font_resources

import hashlib

from familybook.production.pdf_content_traversal import traverse_page
from familybook.production.pdf_white_overprint_inspection import inspect_white_paint
from familybook.production.pdf_overprint_absence import inspect_overprint_absence
from familybook.production.pdf_image_coverage import assess_image_contexts
from familybook.production.pdf_image_resolution import inspect_page_images

class PdfArtifactInspector:
    """
    Inspect observable facts from a finished PDF artifact.

    This component gathers artifact evidence only.
    It does not determine Production compliance.
    """

    def _inherited_page_value(
        self,
        page_object,
        key,
    ):
        """
        Return the effective value of an inheritable
        PDF page-tree attribute.
        """

        current = page_object
        visited = set()
        depth = 0

        while current is not None:
            depth += 1
            identity = tuple(getattr(current, "objgen", (0, 0)))
            if depth > 256 or (identity != (0, 0) and identity in visited):
                raise ValueError("Cyclic or excessively deep PDF page tree")
            if identity != (0, 0):
                visited.add(identity)

            value = current.get(
                key
            )

            if value is not None:
                return value

            current = current.get(
                "/Parent"
            )

        return None

    @staticmethod
    def _inspect_page_overprint(
        page,
        page_number: int,
    ) -> tuple[OverprintInspection, ...]:
        """
        Inspect effective non-stroking overprint state for
        supported painting operations in a page content
        stream.

        Initial scope intentionally covers the operations
        demonstrated by the controlled Prince verification:
        q, Q, k, gs, Tj, TJ, f, and f*.
        """

        resources = page.obj.get(
            "/Resources",
        )

        extgstates = {}

        if resources is not None:
            extgstates = resources.get(
                "/ExtGState",
                {},
            )

        overprint = False
        overprint_mode = 0
        color_space = None
        color_components = None

        state_stack = []
        findings = []

        for instruction in pikepdf.parse_content_stream(
            page
        ):
            operator = str(
                instruction.operator
            )
            operands = instruction.operands

            if operator == "q":
                state_stack.append(
                    (
                        overprint,
                        overprint_mode,
                        color_space,
                        color_components,
                    )
                )

            elif operator == "Q":
                if state_stack:
                    (
                        overprint,
                        overprint_mode,
                        color_space,
                        color_components,
                    ) = state_stack.pop()

            elif operator == "k":
                color_space = "DeviceCMYK"
                color_components = tuple(
                    float(value)
                    for value in operands
                )

            elif operator in ("g", "rg", "cs", "sc", "scn"):
                # A new nonstroking color invalidates the previous CMYK
                # interpretation unless explicitly handled above.
                color_space = None
                color_components = None

            elif operator == "gs":
                if not operands:
                    continue

                state_name = operands[0]
                state = extgstates.get(
                    state_name,
                )

                if state is None:
                    continue

                if "/op" in state:
                    overprint = bool(
                        state["/op"]
                    )

                if "/OPM" in state:
                    overprint_mode = int(
                        state["/OPM"]
                    )

            elif operator in (
                "Tj",
                "TJ",
                "f",
                "f*",
            ):
                findings.append(
                    OverprintInspection(
                        page_number=page_number,
                        operation=operator,
                        stroking=False,
                        overprint=overprint,
                        overprint_mode=overprint_mode,
                        color_space=color_space,
                        color_components=color_components,
                        # This initial interpreter does not prove that
                        # the path/text operation paints visible ink.
                        paints=None,
                        # Only DeviceCMYK component values are interpreted.
                        # This is color evidence, not a hazard verdict.
                        white_ink=(
                            all(component == 0.0 for component in color_components)
                            if color_space == "DeviceCMYK"
                            and color_components is not None
                            and len(color_components) == 4
                            else None
                        ),
                        color_interpretation_supported=(
                            True if color_space == "DeviceCMYK"
                            and color_components is not None
                            and len(color_components) == 4
                            else False
                        ),
                        # Unsupported operators, resources and color
                        # models prevent a completeness claim.
                        operation_coverage_complete=False,
                        exception_verified=None,
                    )
                )

        return tuple(
            findings
        )
        
    def inspect(
        self,
        path: Path,
    ) -> ArtifactInspection:

        # Hash the original PDF bytes, not pikepdf's rewritten representation.
        pdf_sha256 = hashlib.sha256(Path(path).read_bytes()).hexdigest()

        with pikepdf.open(path) as pdf:

            pdfx_version = pdf.docinfo.get(
                "/GTS_PDFXVersion"
            )

            trapped = pdf.docinfo.get(
                "/Trapped"
            )

            media_boxes = []
            trim_boxes = []
            bleed_boxes = []
            page_geometry_issues = []

            for page in pdf.pages:

                page_object = page.obj

                try:
                    unit = float(page_object.get("/UserUnit", 1))
                    rotation = self._inherited_page_value(page_object, "/Rotate")
                    rotation = float(rotation) if rotation is not None else 0
                except (TypeError, ValueError, OverflowError):
                    unit, rotation = 0, 0

                media_boxes.append(normalize_box(
                    self._inherited_page_value(page_object, "/MediaBox"),
                    unit, rotation,
                ))
                # Preserve explicit production box evidence. TrimBox and
                # BleedBox are not inheritable page-tree attributes.
                trim_boxes.append(normalize_box(
                    page_object.get("/TrimBox"), unit, rotation,
                ))
                bleed_boxes.append(normalize_box(
                    page_object.get("/BleedBox"), unit, rotation,
                ))
                if "/BleedBox" in page_object and bleed_boxes[-1] is None:
                    page_geometry_issues.append(
                        f"Invalid BleedBox on page {len(bleed_boxes)}."
                    )

            output_intent = inspect_output_intents(pdf.Root)
            fonts = []
            font_issues = []
            for page in pdf.pages:
                observed, issues = inspect_font_resources(
                    self._inherited_page_value(page.obj, "/Resources")
                )
                fonts.extend(observed)
                font_issues.extend(issues)
                if page.obj.get("/Annots"):
                    font_issues.append("Annotation appearance fonts not inspected")

            structural = inspect_structural_objects(pdf.Root)
            has_embedded_files = structural.has_embedded_files
            has_javascript = structural.has_javascript

            has_acroform = (
                pdf.Root.get("/AcroForm") is not None
            )

            has_open_action = (
                pdf.Root.get("/OpenAction") is not None
            )

            has_additional_actions = structural.has_additional_actions

            has_collection = (
                pdf.Root.get("/Collection") is not None
            )

            annotation_type_counts = {}

            for page in pdf.pages:

                annotations = page.obj.get(
                    "/Annots"
                )

                if annotations is None:
                    continue

                for annotation in annotations:

                    subtype = annotation.get(
                        "/Subtype"
                    )

                    subtype_name = (
                        str(subtype)
                        if subtype is not None
                        else "None"
                    )

                    annotation_type_counts[
                        subtype_name
                    ] = (
                        annotation_type_counts.get(
                            subtype_name,
                            0,
                        )
                        + 1
                    )

            annotation_types = tuple(
                sorted(
                    annotation_type_counts.items()
                )
            )

            live_transparency_count = 0
            transparency_issues = []
            for page in pdf.pages:
                count, issues = inspect_transparency(
                    page.obj, self._inherited_page_value(page.obj, "/Resources")
                )
                live_transparency_count += count
                transparency_issues.extend(issues)
            transfer_function_count = structural.transfer_function_count
            white_observations = []
            white_issues = []
            overprint_evidence = []
            
            image_evidence = []
            image_issues = []
            image_pages_complete = []

            for page_number, page in enumerate(
                pdf.pages,
                start=1,
            ):
                overprint_evidence.extend(
                    self._inspect_page_overprint(
                        page,
                        page_number,
                    )
                )
                
                traversal = traverse_page(page)
                candidates = inspect_white_paint(traversal)
                white_issues.extend(
                    f"Page {page_number}: {issue}" for issue in candidates.issues
                )
                white_issues.extend(
                    f"Page {page_number}: {issue}"
                    for issue in assess_image_contexts(page, traversal)
                )
                for candidate in candidates.candidates:
                    color = candidate.color
                    white_observations.append(OverprintInspection(
                        page_number=page_number,
                        operation=candidate.operator,
                        stroking=candidate.channel == "stroke",
                        overprint=candidate.overprint,
                        overprint_mode=candidate.overprint_mode,
                        color_space=color[0] if color else None,
                        color_components=color[1:] if color else None,
                        paints=None,
                        # Device CMYK components are candidate evidence only.
                        white_ink=(candidate.white_ink if color and
                                   color[0] == "DeviceCMYK" else None),
                        color_interpretation_supported=None,
                        operation_coverage_complete=False,
                        exception_verified=None,
                    ))

                resolution = inspect_page_images(page, page_number)
                image_pages_complete.append(resolution.page_coverage_complete)
                image_issues.extend(
                    f"Page {page_number}: {issue}" for issue in resolution.issues
                )
                image_evidence.extend(
                    ImageInspection(
                        page_number=item.page_number,
                        pixel_width=item.width_pixels,
                        pixel_height=item.height_pixels,
                        effective_dpi_x=item.dpi_x,
                        effective_dpi_y=item.dpi_y,
                        resource_path=item.path,
                        width_inches=item.width_inches,
                        height_inches=item.height_inches,
                    ) for item in resolution.placements
                )
            alternate_image_count = structural.alternate_image_count
            three_d_annotation_count = 0
            movie_annotation_count = 0
            sound_annotation_count = 0
            screen_annotation_count = 0

            for page in pdf.pages:

                annotations = page.obj.get(
                    "/Annots",
                    []
                )

                for annotation in annotations:

                    subtype = str(
                        annotation.get("/Subtype")
                    )

                    if subtype == "/3D":
                        three_d_annotation_count += 1

                    elif subtype == "/Movie":
                        movie_annotation_count += 1

                    elif subtype == "/Sound":
                        sound_annotation_count += 1

                    elif subtype == "/Screen":
                        screen_annotation_count += 1

            absence = inspect_overprint_absence(pdf)

        # Refuse evidence if the source changed during inspection.
        if hashlib.sha256(Path(path).read_bytes()).hexdigest() != pdf_sha256:
            raise ValueError("PDF changed during inspection")

        return ArtifactInspection(
            pdf_version=str(pdf.pdf_version),
            page_count=len(pdf.pages),
            encrypted=pdf.is_encrypted,
            pdfx_version=(
                str(pdfx_version)
                if pdfx_version is not None
                else None
            ),
            trapped=(
                str(trapped)
                if trapped is not None
                else None
            ),
            media_boxes=tuple(media_boxes),
            trim_boxes=tuple(trim_boxes),
            bleed_boxes=tuple(bleed_boxes),
            page_geometry_issues=tuple(page_geometry_issues),
            output_intent_count=output_intent.count,
            output_condition_identifier=output_intent.identifier,
            output_intent_info=output_intent.info,
            embedded_icc=output_intent.embedded_icc,
            embedded_icc_size=output_intent.size,
            embedded_icc_sha256=output_intent.sha256,
            pdfx_output_intent_count=output_intent.pdfx_count,
            output_intent_inspection_issues=output_intent.issues,
            icc_validation_issues=output_intent.icc_validation_issues,
            fonts=tuple(
                dict.fromkeys(fonts)
            ),
            font_inspection_issues=tuple(dict.fromkeys(font_issues)),
            structural_inspection_issues=structural.issues,
            multimedia_object_count=structural.multimedia_object_count,
            has_embedded_files=has_embedded_files,
            has_acroform=has_acroform,
            has_javascript=has_javascript,
            has_open_action=has_open_action,
            has_additional_actions=has_additional_actions,
            has_collection=has_collection,
            annotation_types=annotation_types,
            transparency_inspection_issues=tuple(dict.fromkeys(transparency_issues)),
            live_transparency_count=(
                live_transparency_count
            ),
            transfer_function_count=transfer_function_count,
            alternate_image_count=alternate_image_count,
            three_d_annotation_count=three_d_annotation_count,
            movie_annotation_count=movie_annotation_count,
            sound_annotation_count=sound_annotation_count,
            screen_annotation_count=screen_annotation_count,
            image_artifact_sha256=pdf_sha256,
            image_coverage_complete=(
                len(image_pages_complete) == len(pdf.pages)
                and bool(image_pages_complete)
                and all(image_pages_complete)
                and not image_issues
            ),
            image_inspection_issues=tuple(dict.fromkeys(image_issues)),
            images=tuple(
                image_evidence
            ),
            overprint_evidence=tuple(
                overprint_evidence
            ),
            white_overprint_evidence=WhiteOverprintEvidence(
                artifact_sha256=pdf_sha256,
                observations=tuple(white_observations),
                overprint_absence_outcome=absence.outcome,
                overprint_absence_issues=absence.issues,
                artifact_coverage_complete=False,
                unsupported_features=(
                    "Painting operators, color spaces, and resource traversal "
                    "are not comprehensively supported",
                    *dict.fromkeys(white_issues),
                ),
            ),
        )
