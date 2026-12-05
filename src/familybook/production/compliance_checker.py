from math import isfinite

from familybook.production.pdf_page_geometry import valid_box

from familybook.production.compliance_result import (
    ProductionComplianceResult,
    ProductionFinding,
)


class ProductionComplianceChecker:
    """
    Evaluate Production requirements against artifact evidence.
    """

    def _structural_finding(
        self,
        requirement_code,
        prohibited_condition,
        pass_message,
        fail_message,
        coverage_complete=True,
    ):

        if prohibited_condition:

            return ProductionFinding(
                source="VALIDATION",
                requirement_code=requirement_code,
                severity="ERROR",
                status="FAIL",
                message=fail_message,
                blocks_approval=True,
            )

        if not coverage_complete:
            return ProductionFinding(
                source="VALIDATION",
                requirement_code=requirement_code,
                severity="ERROR",
                status="NOT_EVALUATED",
                message="Complete structural inspection evidence is unavailable.",
                blocks_approval=True,
            )

        return ProductionFinding(
            source="VALIDATION",
            requirement_code=requirement_code,
            severity="INFO",
            status="PASS",
            message=pass_message,
            blocks_approval=False,
        )

    def _profile_value(
        self,
        production_profile,
        code,
    ):

        return next(
            (
                record.value
                for record in production_profile.properties
                if record.code == code
            ),
            None,
        )

    def _points_to_mm(
        self,
        points,
    ):

        return float(points) * 25.4 / 72.0

    def _geometry_matches(
        self,
        actual_mm,
        required_mm,
    ):

        return abs(
            float(actual_mm) - float(required_mm)
        ) <= 0.01

    def _page_size_matches(
        self,
        width_mm,
        height_mm,
        required_width,
        required_height,
        mixed_orientation_allowed,
    ):

        normal_orientation = (
            self._geometry_matches(
                width_mm,
                required_width,
            )
            and self._geometry_matches(
                height_mm,
                required_height,
            )
        )

        if normal_orientation:
            return True

        if not mixed_orientation_allowed:
            return False

        return (
            self._geometry_matches(
                width_mm,
                required_height,
            )
            and self._geometry_matches(
                height_mm,
                required_width,
            )
        )

    def _box_contains(
        self,
        outer_box,
        inner_box,
    ):
        return (
            outer_box[0] <= inner_box[0]
            and outer_box[1] <= inner_box[1]
            and outer_box[2] >= inner_box[2]
            and outer_box[3] >= inner_box[3]
        )

    def _bleed_mm(
        self,
        trim_box,
        bleed_box,
    ):

        return {
            "BLEED_LEFT": self._points_to_mm(
                trim_box[0] - bleed_box[0]
            ),
            "BLEED_BOTTOM": self._points_to_mm(
                trim_box[1] - bleed_box[1]
            ),
            "BLEED_RIGHT": self._points_to_mm(
                bleed_box[2] - trim_box[2]
            ),
            "BLEED_TOP": self._points_to_mm(
                bleed_box[3] - trim_box[3]
            ),
        }

    def check(
        self,
        production_profile,
        artifact_inspection,
        stroke_evidence=None,
        artifact_sha256=None,
        printer_mark_requirements=None,
        printer_marks_evidence=None,
    ) -> ProductionComplianceResult:

        findings = []
        structural_complete = getattr(
            artifact_inspection, "structural_inspection_issues", None
        ) == ()

        def flag(name):
            return getattr(artifact_inspection, name, None)

        def count(name):
            value = getattr(artifact_inspection, name, None)
            return value if type(value) is int and value >= 0 else None

        intent_complete = flag("output_intent_inspection_issues") == ()
        pdfx_count = count("pdfx_output_intent_count")
        intent_selected = intent_complete and pdfx_count == 1
        icc_present = flag("embedded_icc")
        icc_issues = flag("icc_validation_issues")
        icc_invalid = isinstance(icc_issues, tuple) and bool(icc_issues)
        icc_absent = intent_complete and (
            pdfx_count == 0 or (pdfx_count == 1 and icc_present is False)
        )

        findings.extend(
            (
                self._structural_finding(
                    requirement_code="PDF_ENCRYPTION",
                    prohibited_condition=artifact_inspection.encrypted,
                    pass_message="PDF artifact is not encrypted.",
                    fail_message="PDF artifact is encrypted.",
                ),
                self._structural_finding(
                    requirement_code="PDF_EMBEDDED_FILES",
                    prohibited_condition=(flag("has_embedded_files") is True),
                    coverage_complete=structural_complete and type(flag("has_embedded_files")) is bool,
                    pass_message=(
                        "PDF artifact contains no embedded files."
                    ),
                    fail_message=(
                        "PDF artifact contains embedded files."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_ACROFORM",
                    prohibited_condition=(
                        artifact_inspection.has_acroform
                    ),
                    pass_message=(
                        "PDF artifact contains no AcroForm."
                    ),
                    fail_message=(
                        "PDF artifact contains an AcroForm."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_JAVASCRIPT",
                    prohibited_condition=(flag("has_javascript") is True),
                    coverage_complete=structural_complete and type(flag("has_javascript")) is bool,
                    pass_message=(
                        "PDF artifact contains no JavaScript."
                    ),
                    fail_message=(
                        "PDF artifact contains JavaScript."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_DOCUMENT_ACTIONS",
                    prohibited_condition=(flag("has_open_action") is True or flag("has_additional_actions") is True),
                    coverage_complete=structural_complete and type(flag("has_open_action")) is bool and type(flag("has_additional_actions")) is bool,
                    pass_message=(
                        "PDF artifact contains no prohibited "
                        "document actions."
                    ),
                    fail_message=(
                        "PDF artifact contains prohibited "
                        "document actions."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_COLLECTION",
                    prohibited_condition=(
                        artifact_inspection.has_collection
                    ),
                    pass_message=(
                        "PDF artifact contains no collection."
                    ),
                    fail_message=(
                        "PDF artifact contains a collection."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_MULTIMEDIA",
                    prohibited_condition=any(
                        (count(name) or 0) > 0 for name in (
                            "multimedia_object_count", "three_d_annotation_count",
                            "movie_annotation_count", "sound_annotation_count",
                            "screen_annotation_count",
                        )
                    ),
                    coverage_complete=structural_complete and count("multimedia_object_count") is not None,
                    pass_message=(
                        "PDF artifact contains no prohibited "
                        "multimedia or 3D annotations."
                    ),
                    fail_message=(
                        "PDF artifact contains prohibited "
                        "multimedia or 3D annotations."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_TRANSFER_FUNCTIONS",
                    prohibited_condition=((count("transfer_function_count") or 0) > 0),
                    coverage_complete=structural_complete and count("transfer_function_count") is not None,
                    pass_message=(
                        "PDF artifact contains no transfer functions."
                    ),
                    fail_message=(
                        "PDF artifact contains transfer functions."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_ALTERNATE_IMAGES",
                    prohibited_condition=((count("alternate_image_count") or 0) > 0),
                    coverage_complete=structural_complete and count("alternate_image_count") is not None,
                    pass_message=(
                        "PDF artifact contains no alternate images."
                    ),
                    fail_message=(
                        "PDF artifact contains alternate images."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_OUTPUT_INTENT",
                    coverage_complete=intent_selected,
                    prohibited_condition=(
                        intent_complete and pdfx_count == 0
                    ),
                    pass_message=(
                        "PDF contains an unambiguous PDF/X Output Intent."
                    ),
                    fail_message=(
                        "PDF does not contain a PDF/X Output Intent."
                    ),
                ),
                self._structural_finding(
                    requirement_code="PDF_EMBEDDED_ICC",
                    coverage_complete=intent_selected and icc_present is True and icc_issues == (),
                    prohibited_condition=(
                        icc_absent or icc_invalid
                    ),
                    pass_message=(
                        "Embedded ICC profile passed binary structural checks."
                    ),
                    fail_message=(
                        "Required embedded ICC profile is absent or structurally invalid."
                    ),
                ),
            )
        )

        page_box_failure = None
        page_box_not_evaluated = None

        if (
            not artifact_inspection.media_boxes
            or not artifact_inspection.trim_boxes
            or len(artifact_inspection.media_boxes)
            != artifact_inspection.page_count
            or len(artifact_inspection.trim_boxes)
            != artifact_inspection.page_count
        ):
            page_box_not_evaluated = (
                "Complete MediaBox and TrimBox evidence "
                "was not available for every page."
            )

        else:
            for page_number, (
                media_box,
                trim_box,
            ) in enumerate(
                zip(
                    artifact_inspection.media_boxes,
                    artifact_inspection.trim_boxes,
                ),
                start=1,
            ):
                if not valid_box(media_box) or not valid_box(trim_box):
                    page_box_not_evaluated = (
                        "MediaBox or TrimBox evidence is "
                        f"missing on page {page_number}."
                    )
                    break

                bleed_box = (
                    artifact_inspection.bleed_boxes[
                        page_number - 1
                    ]
                    if (
                        page_number
                        <= len(artifact_inspection.bleed_boxes)
                    )
                    else None
                )

                if not self._box_contains(
                    media_box,
                    trim_box,
                ):
                    page_box_failure = (
                        f"MediaBox does not contain TrimBox "
                        f"on page {page_number}."
                    )
                    break

                if bleed_box is not None:
                    if not valid_box(bleed_box):
                        page_box_not_evaluated = f"Invalid BleedBox on page {page_number}."
                        break
                    if not self._box_contains(
                        media_box,
                        bleed_box,
                    ):
                        page_box_failure = (
                            "MediaBox does not contain "
                            f"BleedBox on page {page_number}."
                        )
                        break

                    if not self._box_contains(
                        bleed_box,
                        trim_box,
                    ):
                        page_box_failure = (
                            "BleedBox does not contain "
                            f"TrimBox on page {page_number}."
                        )
                        break

        if getattr(artifact_inspection, "page_geometry_issues", ()) and page_box_failure is None:
            page_box_not_evaluated = "; ".join(artifact_inspection.page_geometry_issues)

        if page_box_not_evaluated is not None:
            findings.append(
                ProductionFinding(
                    source="VALIDATION",
                    requirement_code=(
                        "PDF_PAGE_BOX_RELATIONSHIPS"
                    ),
                    severity="ERROR",
                    status="NOT_EVALUATED",
                    message=page_box_not_evaluated,
                    blocks_approval=True,
                )
            )

        elif page_box_failure is not None:
            findings.append(
                ProductionFinding(
                    source="VALIDATION",
                    requirement_code=(
                        "PDF_PAGE_BOX_RELATIONSHIPS"
                    ),
                    severity="ERROR",
                    status="FAIL",
                    message=page_box_failure,
                    blocks_approval=True,
                )
            )

        else:
            findings.append(
                ProductionFinding(
                    source="VALIDATION",
                    requirement_code=(
                        "PDF_PAGE_BOX_RELATIONSHIPS"
                    ),
                    severity="INFO",
                    status="PASS",
                    message=(
                        "PDF page-box relationships are "
                        "valid on all pages."
                    ),
                    blocks_approval=False,
                )
            )

        finished_width = self._profile_value(
            production_profile,
            "FINISHED_WIDTH",
        )

        finished_height = self._profile_value(
            production_profile,
            "FINISHED_HEIGHT",
        )

        mixed_orientation_allowed = self._profile_value(
            production_profile,
            "MIXED_ORIENTATION_ALLOWED",
        )

        if mixed_orientation_allowed is None:
            mixed_orientation_allowed = False

        if (
            finished_width is not None
            and finished_height is not None
        ):

            if (not artifact_inspection.trim_boxes
                or len(artifact_inspection.trim_boxes) != artifact_inspection.page_count
                or not all(valid_box(box) for box in artifact_inspection.trim_boxes)):

                for requirement_code in (
                    "FINISHED_WIDTH",
                    "FINISHED_HEIGHT",
                ):

                    findings.append(
                        ProductionFinding(
                            source="PREFLIGHT",
                            requirement_code=requirement_code,
                            severity="ERROR",
                            status="NOT_EVALUATED",
                            message=(
                                "Finished page size could not be "
                                "evaluated because no TrimBox "
                                "evidence was available."
                            ),
                            blocks_approval=True,
                        )
                    )

            else:

                invalid_pages = []

                for page_number, trim_box in enumerate(
                    artifact_inspection.trim_boxes,
                    start=1,
                ):

                    width_mm = self._points_to_mm(
                        trim_box[2] - trim_box[0]
                    )

                    height_mm = self._points_to_mm(
                        trim_box[3] - trim_box[1]
                    )

                    if not self._page_size_matches(
                        width_mm,
                        height_mm,
                        finished_width,
                        finished_height,
                        mixed_orientation_allowed,
                    ):

                        invalid_pages.append(
                            (
                                page_number,
                                width_mm,
                                height_mm,
                            )
                        )

                if invalid_pages:

                    page_number, width_mm, height_mm = (
                        invalid_pages[0]
                    )

                    for requirement_code in (
                        "FINISHED_WIDTH",
                        "FINISHED_HEIGHT",
                    ):

                        findings.append(
                            ProductionFinding(
                                source="PREFLIGHT",
                                requirement_code=requirement_code,
                                severity="ERROR",
                                status="FAIL",
                                message=(
                                    "Finished page size requirement "
                                    f"failed on page {page_number}: "
                                    f"{width_mm:.4f} × "
                                    f"{height_mm:.4f} mm."
                                ),
                                blocks_approval=True,
                            )
                        )

                else:

                    for requirement_code in (
                        "FINISHED_WIDTH",
                        "FINISHED_HEIGHT",
                    ):

                        findings.append(
                            ProductionFinding(
                                source="PREFLIGHT",
                                requirement_code=requirement_code,
                                severity="INFO",
                                status="PASS",
                                message=(
                                    "Finished page size requirement "
                                    "satisfied on all pages."
                                ),
                                blocks_approval=False,
                            )
                        )

        for bleed_code in (
            "BLEED_TOP",
            "BLEED_RIGHT",
            "BLEED_BOTTOM",
            "BLEED_LEFT",
        ):

            required_bleed = self._profile_value(
                production_profile,
                bleed_code,
            )

            if required_bleed is None:
                continue

            if (
                not artifact_inspection.trim_boxes
                or not artifact_inspection.bleed_boxes
                or len(artifact_inspection.trim_boxes)
                != len(artifact_inspection.bleed_boxes)
                or len(artifact_inspection.trim_boxes) != artifact_inspection.page_count
                or not all(valid_box(box) for box in artifact_inspection.trim_boxes)
                or not all(valid_box(box) for box in artifact_inspection.bleed_boxes)
            ):

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code=bleed_code,
                        severity="ERROR",
                        status="NOT_EVALUATED",
                        message=(
                            f"{bleed_code} could not be evaluated "
                            "because complete TrimBox and BleedBox "
                            "evidence was unavailable for every page."
                        ),
                        blocks_approval=True,
                    )
                )

                continue

            invalid_pages = []

            for page_number, (
                trim_box,
                bleed_box,
            ) in enumerate(
                zip(
                    artifact_inspection.trim_boxes,
                    artifact_inspection.bleed_boxes,
                ),
                start=1,
            ):

                bleed_values = self._bleed_mm(
                    trim_box,
                    bleed_box,
                )

                actual_bleed = bleed_values[bleed_code]

                if not self._geometry_matches(
                    actual_bleed,
                    required_bleed,
                ):

                    invalid_pages.append(
                        (
                            page_number,
                            actual_bleed,
                        )
                    )

            if invalid_pages:

                page_number, actual_bleed = (
                    invalid_pages[0]
                )

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code=bleed_code,
                        severity="ERROR",
                        status="FAIL",
                        message=(
                            f"Required {bleed_code} is "
                            f"{required_bleed} mm; "
                            f"page {page_number} has "
                            f"{actual_bleed:.4f} mm."
                        ),
                        blocks_approval=True,
                    )
                )

            else:

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code=bleed_code,
                        severity="INFO",
                        status="PASS",
                        message=(
                            f"{bleed_code} requirement satisfied "
                            "on all pages."
                        ),
                        blocks_approval=False,
                    )
                )

        icc_profile_checksum = self._profile_value(
            production_profile,
            "ICC_PROFILE_CHECKSUM",
        )
        if icc_profile_checksum is not None:
            icc_profile_checksum = str(
                icc_profile_checksum
            ).strip().lower()

        if icc_profile_checksum is not None:

            embedded_icc_sha256 = (
                artifact_inspection.embedded_icc_sha256
            )

            if embedded_icc_sha256 is None:
                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code=(
                            "ICC_PROFILE_CHECKSUM"
                        ),
                        severity="ERROR",
                        status="NOT_EVALUATED",
                        message=(
                            "The Production Profile requires "
                            "ICC profile identity verification, "
                            "but no embedded ICC checksum "
                            "evidence is available."
                        ),
                        blocks_approval=True,
                    )
                )

            elif (
                embedded_icc_sha256.lower()
                != icc_profile_checksum
            ):
                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code=(
                            "ICC_PROFILE_CHECKSUM"
                        ),
                        severity="ERROR",
                        status="FAIL",
                        message=(
                            "The embedded ICC profile checksum "
                            "does not match the Production "
                            "Profile requirement."
                        ),
                        blocks_approval=True,
                    )
                )

            elif not intent_selected or icc_present is not True:
                findings.append(ProductionFinding(
                    source="PREFLIGHT", requirement_code="ICC_PROFILE_CHECKSUM",
                    severity="ERROR", status="NOT_EVALUATED",
                    message="Unambiguous embedded ICC identity evidence is unavailable.",
                    blocks_approval=True,
                ))
            else:
                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code=(
                            "ICC_PROFILE_CHECKSUM"
                        ),
                        severity="INFO",
                        status="PASS",
                        message=(
                            "The embedded ICC profile matches "
                            "the Production Profile checksum."
                        ),
                        blocks_approval=False,
                    )
                )

        pdf_standard = next(
            (
                record.value
                for record in production_profile.properties
                if record.code == "PDF_STANDARD"
            ),
            None,
        )

        if pdf_standard is not None:

            if artifact_inspection.pdfx_version == pdf_standard:

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code="PDF_STANDARD",
                        severity="INFO",
                        status="PASS",
                        message=(
                            "PDF standard requirement satisfied."
                        ),
                        blocks_approval=False,
                    )
                )

            else:

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code="PDF_STANDARD",
                        severity="ERROR",
                        status="FAIL",
                        message=(
                            f"Required PDF standard is "
                            f"{pdf_standard}; artifact reports "
                            f"{artifact_inspection.pdfx_version}."
                        ),
                        blocks_approval=True,
                    )
                )

        transparency_policy = next(
            (
                record.value
                for record in production_profile.properties
                if record.code == "TRANSPARENCY_POLICY"
            ),
            None,
        )

        if transparency_policy == "PROHIBIT":

            live_transparency_count = getattr(
                artifact_inspection,
                "live_transparency_count",
                None,
            )

            if live_transparency_count is None or (
                live_transparency_count == 0
                and getattr(artifact_inspection, "transparency_inspection_issues", ())
            ):

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code="TRANSPARENCY_POLICY",
                        severity="ERROR",
                        status="NOT_EVALUATED",
                        message=(
                            "Transparency policy could not be "
                            "evaluated because complete transparency "
                            "inspection evidence was not available."
                        ),
                        blocks_approval=True,
                    )
                )

            elif live_transparency_count > 0:

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code="TRANSPARENCY_POLICY",
                        severity="ERROR",
                        status="FAIL",
                        message=(
                            "Live transparency was detected but "
                            "the Production Profile prohibits it."
                        ),
                        blocks_approval=True,
                    )
                )

            else:

                findings.append(
                    ProductionFinding(
                        source="PREFLIGHT",
                        requirement_code="TRANSPARENCY_POLICY",
                        severity="INFO",
                        status="PASS",
                        message=(
                            "No live transparency was detected."
                        ),
                        blocks_approval=False,
                    )
                )

        elif transparency_policy == "ALLOW_LIVE":

            findings.append(
                ProductionFinding(
                    source="PREFLIGHT",
                    requirement_code="TRANSPARENCY_POLICY",
                    severity="INFO",
                    status="PASS",
                    message=(
                        "Production Profile permits live "
                        "transparency."
                    ),
                    blocks_approval=False,
                )
            )

        font_embedding_policy = next(
            (
                record.value
                for record in production_profile.properties
                if record.code == "FONT_EMBEDDING_POLICY"
            ),
            None,
        )

        if font_embedding_policy is not None:

            fonts = artifact_inspection.fonts
            issues = getattr(artifact_inspection, "font_inspection_issues", None)
            if any(not font.embedded for font in fonts):
                status = "FAIL"
                message = "One or more observed fonts are not embedded."
            elif issues is None:
                status = "NOT_EVALUATED"
                message = "Font inspection coverage evidence is unavailable."
            elif issues:
                status = "NOT_EVALUATED"
                message = "Font inspection is incomplete: " + "; ".join(issues)
            elif not fonts:
                status = "NOT_EVALUATED"
                message = "No font evidence was available."
            else:
                status = "PASS"
                message = "All observed fonts are embedded; no inspection issues reported."

            findings.append(
                ProductionFinding(
                    source="PREFLIGHT",
                    requirement_code="FONT_EMBEDDING_POLICY",
                    severity="INFO" if status == "PASS" else "ERROR",
                    status=status,
                    message=message,
                    blocks_approval=status != "PASS",
                )
            )
        # M04-02B: Evaluate only claims supported by final-PDF evidence.
        # The current inspector covers a subset of painting operators,
        # so absence of observed overprint cannot establish a PASS.
        overprint_policy = self._profile_value(
            production_profile, "OVERPRINT_POLICY",
        )
        if overprint_policy is not None:
            observations = getattr(
                artifact_inspection, "overprint_evidence", None,
            )
            active = tuple(
                item for item in (observations or ())
                if item.overprint
            )
            if overprint_policy == "PROHIBIT" and active:
                status = "FAIL"
                message = (
                    f"Detected {len(active)} overprinting painting "
                    "operation(s) prohibited by the profile."
                )
            else:
                status = "NOT_EVALUATED"
                message = (
                    "Overprint compliance cannot be established: "
                    "inspection coverage and/or policy-specific "
                    "authorization or required-operation evidence "
                    "is incomplete."
                )
            findings.append(
                ProductionFinding(
                    source="PREFLIGHT",
                    requirement_code="OVERPRINT_POLICY",
                    severity="ERROR" if status == "FAIL" else "WARNING",
                    status=status,
                    message=message,
                    blocks_approval=True,
                )
            )

        # M04-04B4: compare the evidence identity to the evaluated PDF.
        # Matching identity does not establish comprehensive coverage.
        from hmac import compare_digest
        from familybook.production.artifact_inspection import WhiteOverprintEvidence
        from familybook.production.white_overprint_safety import (
            evaluate_white_overprint_safety,
        )
        white_evidence = getattr(
            artifact_inspection, "white_overprint_evidence", None
        )
        white_bound = (
            isinstance(white_evidence, WhiteOverprintEvidence)
            and isinstance(artifact_sha256, str)
            and len(artifact_sha256) == 64
            and isinstance(white_evidence.artifact_sha256, str)
            and compare_digest(white_evidence.artifact_sha256, artifact_sha256)
        )
        white_status, white_message = evaluate_white_overprint_safety(
            white_evidence.observations if white_bound else None,
            artifact_bound=white_bound,
            artifact_coverage_complete=(
                white_evidence.artifact_coverage_complete if white_bound else False
            ),
            overprint_absence_outcome=(
                white_evidence.overprint_absence_outcome if white_bound else None
            ),
            overprint_absence_issues=(
                white_evidence.overprint_absence_issues if white_bound else None
            ),
        )
        findings.append(
            ProductionFinding(
                source="PREFLIGHT",
                requirement_code="WHITE_OVERPRINT_SAFETY",
                severity=(
                    "ERROR" if white_status == "FAIL"
                    else "INFO" if white_status == "PASS"
                    else "WARNING"
                ),
                status=white_status,
                message=white_message,
                blocks_approval=(white_status != "PASS"),
            )
        )

        # M04-05B3: independent, artifact-bound final-output TAC evidence.
        # The PDF inspector does not currently measure authoritative TAC.
        tac_limit = self._profile_value(
            production_profile, "MAXIMUM_TOTAL_INK_COVERAGE",
        )
        if tac_limit is not None:
            from familybook.production.total_ink_coverage import (
                evaluate_total_ink_coverage,
            )

            tac_status, tac_message = evaluate_total_ink_coverage(
                getattr(artifact_inspection, "total_ink_coverage_evidence", None),
                artifact_sha256=artifact_sha256,
                configured_limit_percent=tac_limit,
            )
            findings.append(
                ProductionFinding(
                    source="PREFLIGHT",
                    requirement_code="MAXIMUM_TOTAL_INK_COVERAGE",
                    severity=(
                        "ERROR" if tac_status == "FAIL"
                        else "INFO" if tac_status == "PASS"
                        else "WARNING"
                    ),
                    status=tac_status,
                    message=tac_message,
                    blocks_approval=(tac_status != "PASS"),
                )
            )

        minimum_image_dpi = self._profile_value(
            production_profile,
            "MINIMUM_IMAGE_DPI",
        )
        if minimum_image_dpi is not None:
            status = "NOT_EVALUATED"
            message = "Invalid minimum image DPI threshold: expected a finite positive number."
            try:
                if isinstance(minimum_image_dpi, bool):
                    raise ValueError("Boolean threshold")
                required_dpi = float(minimum_image_dpi)
                if not isfinite(required_dpi) or required_dpi <= 0:
                    raise ValueError("Invalid threshold")
            except (ValueError, TypeError, OverflowError):
                pass
            else:
                bound = (
                    isinstance(artifact_sha256, str)
                    and len(artifact_sha256) == 64
                    and getattr(artifact_inspection, "image_artifact_sha256", None)
                    == artifact_sha256
                )
                images = artifact_inspection.images
                valid = [image for image in images if all(
                    isfinite(value) and value > 0 for value in
                    (image.effective_dpi_x, image.effective_dpi_y)
                )]
                worst = min(valid, key=lambda image: min(
                    image.effective_dpi_x, image.effective_dpi_y
                ), default=None)
                status = "NOT_EVALUATED"
                message = "Image inspection evidence is unbound or incomplete."
                if bound:
                    if worst is not None:
                        dpi = min(worst.effective_dpi_x, worst.effective_dpi_y)
                        resource = " / ".join(worst.resource_path) or "unknown resource"
                        message = (
                            f"Required resolution: {minimum_image_dpi} DPI; "
                            f"minimum observed resolution: {dpi:.2f} DPI; "
                            f"page {worst.page_number}, {resource}, "
                            f"{worst.pixel_width} x {worst.pixel_height} pixels."
                        )
                        if worst.width_inches is not None and worst.height_inches is not None:
                            message += (f" Placement: {worst.width_inches:.3f} x "
                                        f"{worst.height_inches:.3f} inches.")
                        if dpi < required_dpi:
                            status = "FAIL"
                    if status != "FAIL":
                        if (getattr(artifact_inspection, "image_coverage_complete", False)
                                and len(valid) == len(images)
                                and not getattr(artifact_inspection, "image_inspection_issues", ())):
                            status = "PASS"
                            if worst is None:
                                message = "Complete inspection detected no raster images."
                        else:
                            message += " Complete image coverage has not been established."
            findings.append(ProductionFinding(
                source="PREFLIGHT",
                requirement_code="MINIMUM_IMAGE_DPI",
                severity="ERROR" if status == "FAIL" else "INFO" if status == "PASS" else "WARNING",
                status=status,
                message=message,
                blocks_approval=status != "PASS",
            ))
        # M04-03C1: Only Family Book-controlled stroke geometry is covered.
        threshold = self._profile_value(production_profile, "MINIMUM_LINE_WIDTH")
        if threshold is not None:
            from familybook.production.stroke_geometry_evidence import (
                StrokeGeometryEvidence,
            )
            status = "NOT_EVALUATED"
            message = (
                "Family Book-generated strokes: minimum width cannot be "
                "evaluated without valid threshold and PDF-bound evidence. "
                "External vector graphics are not covered."
            )
            try:
                if isinstance(threshold, bool) or threshold is None:
                    raise ValueError("Missing or invalid minimum line width")
                required = float(threshold)
                if not isfinite(required) or required <= 0:
                    raise ValueError("Invalid minimum line width threshold in pt")
                if not isinstance(stroke_evidence, StrokeGeometryEvidence):
                    raise ValueError("Missing or invalid stroke evidence")
                if (
                    not isinstance(artifact_sha256, str)
                    or stroke_evidence.artifact_sha256 != artifact_sha256
                ):
                    raise ValueError("Stroke evidence PDF SHA-256 mismatch")
                present = tuple(
                    measurement for measurement in stroke_evidence.measurements
                    if measurement.present
                )
                undersized = tuple(
                    measurement for measurement in present
                    if measurement.width_pt < required
                )
                if undersized:
                    status = "FAIL"
                    details = ", ".join(
                        f"{m.kind}={m.width_pt:g} pt" for m in undersized
                    )
                    message = (
                        f"Family Book-generated strokes below {required:g} pt: "
                        f"{details}. Source: {stroke_evidence.source}. "
                        "External vector graphics are not covered."
                    )
                else:
                    status = "NOT_EVALUATED"
                    message = (
                        f"Family Book-generated strokes meet {required:g} pt "
                        f"({len(present)} present; "
                        f"{len(stroke_evidence.measurements) - len(present)} "
                        "explicitly absent). Publication-wide stroke coverage is not established; "
                        "external vector graphics are not covered."
                    )
            except (ValueError, TypeError, OverflowError) as exc:
                message = f"{message} Reason: {exc}"
            findings.append(
                ProductionFinding(
                    source="VALIDATION",
                    requirement_code="MINIMUM_LINE_WIDTH",
                    severity=("INFO" if status == "PASS" else "ERROR" if status == "FAIL" else "WARNING"),
                    status=status,
                    message=message,
                    blocks_approval=(status != "PASS"),
                )
            )

        # Configured requirements cannot be bypassed by a direct checker call.
        from familybook.production.printer_marks import resolve_printer_marks
        configured_marks = resolve_printer_marks(
            self._profile_value(production_profile, "PRINTER_MARKS")
        )
        if configured_marks is not None:
            if (printer_mark_requirements is not None
                    and tuple(printer_mark_requirements) != configured_marks.requirements):
                raise ValueError("Explicit printer marks requirements conflict with Production Profile")
            printer_mark_requirements = configured_marks.requirements
        if printer_mark_requirements is not None:
            from familybook.production.printer_marks_evaluator import (
                evaluate_printer_marks,
            )

            marks_status, marks_message = evaluate_printer_marks(
                tuple(printer_mark_requirements),
                printer_marks_evidence,
                artifact_sha256=artifact_sha256,
                page_count=artifact_inspection.page_count,
            )
            findings.append(
                ProductionFinding(
                    source="VALIDATION",
                    requirement_code="PRINTER_MARKS",
                    severity=(
                        "ERROR" if marks_status == "FAIL"
                        else "INFO" if marks_status == "PASS"
                        else "WARNING"
                    ),
                    status=marks_status,
                    message=marks_message,
                    blocks_approval=(marks_status != "PASS"),
                )
            )

        return ProductionComplianceResult(
            findings=tuple(findings),
            passed=not any(
                finding.blocks_approval
                for finding in findings
            ),
        )