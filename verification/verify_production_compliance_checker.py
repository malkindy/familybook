#!/usr/bin/env python3



"""

FB-10300 — Production Compliance Checker Verification

"""



from types import SimpleNamespace



from familybook.production.compliance_checker import (

    ProductionComplianceChecker,

)

from familybook.production.model import (

    ProductionProfileDefinition,

    ProductionPropertyRecord,

)

from familybook.production.artifact_inspection import (
    FontInspection,
    ImageInspection,
    OverprintInspection,
    WhiteOverprintEvidence,
)





STRUCTURAL_REQUIREMENT_CODES = (

    "PDF_ENCRYPTION",

    "PDF_EMBEDDED_FILES",

    "PDF_ACROFORM",

    "PDF_JAVASCRIPT",

    "PDF_DOCUMENT_ACTIONS",

    "PDF_COLLECTION",

    "PDF_MULTIMEDIA",

    "PDF_TRANSFER_FUNCTIONS",

    "PDF_ALTERNATE_IMAGES",

    "PDF_OUTPUT_INTENT",

    "PDF_EMBEDDED_ICC",

    "PDF_PAGE_BOX_RELATIONSHIPS",

)





def build_profile(

    pdf_standard,

):



    return ProductionProfileDefinition(

        name="Verification Profile",

        description="FB-10300 verification profile",

        printer_name="Verification Printer",

        properties=(

            ProductionPropertyRecord(

                code="PDF_STANDARD",

                property_group="DOCUMENT",

                data_type="STRING",

                value=pdf_standard,

                unit=None,

            ),

            ProductionPropertyRecord(

                code="FINISHED_WIDTH",

                property_group="PAGE",

                data_type="DECIMAL",

                value=297.0,

                unit="mm",

            ),

            ProductionPropertyRecord(

                code="FINISHED_HEIGHT",

                property_group="PAGE",

                data_type="DECIMAL",

                value=210.0,

                unit="mm",

            ),

            ProductionPropertyRecord(

                code="MIXED_ORIENTATION_ALLOWED",

                property_group="PAGE",

                data_type="BOOLEAN",

                value=True,

                unit=None,

            ),

            ProductionPropertyRecord(

                code="BLEED_TOP",

                property_group="PAGE",

                data_type="DECIMAL",

                value=3.0,

                unit="mm",

            ),

            ProductionPropertyRecord(

                code="BLEED_RIGHT",

                property_group="PAGE",

                data_type="DECIMAL",

                value=3.0,

                unit="mm",

            ),

            ProductionPropertyRecord(

                code="BLEED_BOTTOM",

                property_group="PAGE",

                data_type="DECIMAL",

                value=3.0,

                unit="mm",

            ),

            ProductionPropertyRecord(

                code="BLEED_LEFT",

                property_group="PAGE",

                data_type="DECIMAL",

                value=3.0,

                unit="mm",

            ),

            ProductionPropertyRecord(

                code="FONT_EMBEDDING_POLICY",

                property_group="FONTS",

                data_type="STRING",

                value="ALL_FONTS_EMBEDDED",

                unit=None,

            ),
            
            ProductionPropertyRecord(
                code="MINIMUM_IMAGE_DPI",
                property_group="IMAGE",
                data_type="INTEGER",
                value=300,
                unit="dpi",
            ),            

            ProductionPropertyRecord(
                code="TRANSPARENCY_POLICY",
                property_group="COLOR",
                data_type="STRING",
                value="PROHIBIT",
                unit=None,
            ),

            ProductionPropertyRecord(

                code="ICC_PROFILE_CHECKSUM",

                property_group="COLOR",

                data_type="STRING",

                value=(

                    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

                    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

                ),

                unit=None,

            ),

        ),

    )



def build_fixed_orientation_profile():



    profile = build_profile(

        "PDF/X-4"

    )



    properties = tuple(

        ProductionPropertyRecord(

            code=record.code,

            property_group=record.property_group,

            data_type=record.data_type,

            value=(

                False

                if record.code == "MIXED_ORIENTATION_ALLOWED"

                else record.value

            ),

            unit=record.unit,

        )

        for record in profile.properties

    )



    return ProductionProfileDefinition(

        name=profile.name,

        description=profile.description,

        printer_name=profile.printer_name,

        properties=properties,

    )

def build_allow_live_profile():

    profile = build_profile(
        "PDF/X-4"
    )

    properties = tuple(
        ProductionPropertyRecord(
            code=record.code,
            property_group=record.property_group,
            data_type=record.data_type,
            value=(
                "ALLOW_LIVE"
                if record.code == "TRANSPARENCY_POLICY"
                else record.value
            ),
            unit=record.unit,
        )
        for record in profile.properties
    )

    return ProductionProfileDefinition(
        name=profile.name,
        description=profile.description,
        printer_name=profile.printer_name,
        properties=properties,
    )

def main():



    print("=" * 70)

    print(

        "FB-10300 — Production Compliance Checker Verification"

    )

    print("=" * 70)



    checker = ProductionComplianceChecker()



    profile = build_profile(

        "PDF/X-4"

    )



    fixed_orientation_profile = (

        build_fixed_orientation_profile()

    )

    allow_live_profile = (
        build_allow_live_profile()
    )

    # ======================================================

    # Passing artifact

    # ======================================================



    passing_inspection = SimpleNamespace(
        structural_inspection_issues=(),
        multimedia_object_count=0,

        pdfx_version="PDF/X-4",

        encrypted=False,

        has_embedded_files=False,

        has_acroform=False,

        has_javascript=False,

        has_open_action=False,

        has_additional_actions=False,

        has_collection=False,

        three_d_annotation_count=0,

        movie_annotation_count=0,

        sound_annotation_count=0,

        screen_annotation_count=0,

        live_transparency_count=0,

        transfer_function_count=0,

        alternate_image_count=0,

        output_intent_count=1,
        pdfx_output_intent_count=1,
        output_intent_inspection_issues=(),
        icc_validation_issues=(),

        embedded_icc=True,

        embedded_icc_sha256=(

            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

        ),

        page_count=2,

        media_boxes=(

            (

                -3.0 * 72.0 / 25.4,

                -3.0 * 72.0 / 25.4,

                300.0 * 72.0 / 25.4,

                213.0 * 72.0 / 25.4,

            ),

            (

                -3.0 * 72.0 / 25.4,

                -3.0 * 72.0 / 25.4,

                213.0 * 72.0 / 25.4,

                300.0 * 72.0 / 25.4,

            ),

        ),

        trim_boxes=(

            (

                0.0,

                0.0,

                297.0 * 72.0 / 25.4,

                210.0 * 72.0 / 25.4,

            ),

            (

                0.0,

                0.0,

                210.0 * 72.0 / 25.4,

                297.0 * 72.0 / 25.4,

            ),

        ),

        bleed_boxes=(

            (

                -3.0 * 72.0 / 25.4,

                -3.0 * 72.0 / 25.4,

                300.0 * 72.0 / 25.4,

                213.0 * 72.0 / 25.4,

            ),

            (

                -3.0 * 72.0 / 25.4,

                -3.0 * 72.0 / 25.4,

                213.0 * 72.0 / 25.4,

                300.0 * 72.0 / 25.4,

            ),

        ),

        font_inspection_issues=(),
        fonts=(

            FontInspection(

                base_font="/VerificationFont",

                subtype="/TrueType",

                embedded=True,

                font_file_type="FontFile2",

            ),

        ),
        images=(),

    )



    # M04-02B: No unsupported overprint policy PASS is permitted.
    def check_overprint(policy, evidence, expected):
        base = build_profile("PDF/X-4")
        profile_with_policy = ProductionProfileDefinition(
            name=base.name,
            description=base.description,
            printer_name=base.printer_name,
            properties=base.properties + (
                ProductionPropertyRecord(
                    code="OVERPRINT_POLICY",
                    property_group="OVERPRINT",
                    data_type="ENUM",
                    value=policy,
                    unit=None,
                ),
            ),
        )
        artifact = SimpleNamespace(**vars(passing_inspection))
        artifact.overprint_evidence = evidence
        result = checker.check(profile_with_policy, artifact)
        finding = next(
            f for f in result.findings
            if f.requirement_code == "OVERPRINT_POLICY"
        )
        assert finding.status == expected, (
            f"{policy} with {evidence}: expected {expected}, "
            f"got {finding.status}"
        )
        assert finding.blocks_approval, "Incomplete/failed policy must block"
        print(f"[PASS] M04-02B {policy}: {expected}")

    normal_overprint = OverprintInspection(
        page_number=1, operation="f", stroking=False,
        overprint=True, overprint_mode=1,
        color_space="DeviceCMYK", color_components=(0.1, 0.2, 0.3, 1.0),
    )
    white_overprint = OverprintInspection(
        page_number=1, operation="f", stroking=False,
        overprint=True, overprint_mode=1,
        color_space="DeviceCMYK", color_components=(0.0, 0.0, 0.0, 0.0),
    )
    check_overprint("PROHIBIT", (normal_overprint,), "FAIL")
    check_overprint("PROHIBIT", (), "NOT_EVALUATED")
    check_overprint("CONTROLLED", (normal_overprint,), "NOT_EVALUATED")
    check_overprint("REQUIRE", (), "NOT_EVALUATED")
    check_overprint("CONTROLLED", (white_overprint,), "NOT_EVALUATED")
    check_overprint("REQUIRE", (white_overprint,), "NOT_EVALUATED")



    wrong_icc_inspection = SimpleNamespace(

        **vars(passing_inspection)

    )

    wrong_icc_inspection.embedded_icc_sha256 = (

        "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"

        "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"

    )



    passing_result = checker.check(

        production_profile=profile,

        artifact_inspection=passing_inspection,

    )
    
    for issues, fonts, expected in (
        ((), passing_inspection.fonts, "PASS"),
        (("Unsupported font context",), passing_inspection.fonts, "NOT_EVALUATED"),
        (None, passing_inspection.fonts, "NOT_EVALUATED"),
        ((), (), "NOT_EVALUATED"),
        (("Incomplete coverage",), (FontInspection(
            base_font="/Unembedded", subtype="/TrueType",
            embedded=False, font_file_type=None,
        ),), "FAIL"),
    ):
        fixture = SimpleNamespace(**vars(passing_inspection))
        fixture.fonts = fonts
        if issues is None:
            del fixture.font_inspection_issues
        else:
            fixture.font_inspection_issues = issues
        result = checker.check(profile, fixture)
        finding = next(f for f in result.findings
                       if f.requirement_code == "FONT_EMBEDDING_POLICY")
        assert finding.status == expected, finding
        assert finding.blocks_approval == (expected != "PASS")
        if issues and expected == "NOT_EVALUATED":
            assert issues[0] in finding.message
    print("[PASS] PD-06E4-B font coverage and approval safeguards")

    image_dpi_no_images = next(
        finding
        for finding in passing_result.findings
        if finding.requirement_code
        == "MINIMUM_IMAGE_DPI"
    )

    assert image_dpi_no_images.status == "NOT_EVALUATED"
    assert image_dpi_no_images.blocks_approval is True
    
    passing_image_inspection = SimpleNamespace(
        **vars(passing_inspection),
    )

    passing_image_inspection.images = (
        ImageInspection(
            page_number=1,
            pixel_width=1200,
            pixel_height=1200,
            effective_dpi_x=300.0,
            effective_dpi_y=300.0,
        ),
    )

    passing_image_result = checker.check(
        production_profile=profile,
        artifact_inspection=passing_image_inspection,
    )

    passing_image_dpi_finding = next(
        finding
        for finding in passing_image_result.findings
        if finding.requirement_code
        == "MINIMUM_IMAGE_DPI"
    )

    assert passing_image_dpi_finding.status == "NOT_EVALUATED"
    assert passing_image_dpi_finding.blocks_approval is True
    
    failing_image_inspection = SimpleNamespace(
        **vars(passing_inspection),
    )

    failing_image_inspection.images = (
        ImageInspection(
            page_number=1,
            pixel_width=1200,
            pixel_height=1200,
            effective_dpi_x=299.0,
            effective_dpi_y=300.0,
        ),
    )

    failing_image_inspection.image_artifact_sha256 = "a" * 64
    failing_image_result = checker.check(
        artifact_sha256="a" * 64,
        production_profile=profile,
        artifact_inspection=failing_image_inspection,
    )

    failing_image_dpi_finding = next(
        finding
        for finding in failing_image_result.findings
        if finding.requirement_code
        == "MINIMUM_IMAGE_DPI"
    )

    assert failing_image_dpi_finding.status == "FAIL"
    assert failing_image_dpi_finding.blocks_approval is True
    assert failing_image_result.passed is False

    # M04-01: Every image and both effective DPI dimensions must be checked.
    for label, dpi_values in (
        ("multiple images: second below threshold", ((300.0, 300.0), (300.0, 299.0))),
        ("zero DPI", ((0.0, 300.0),)),
        ("negative DPI", ((-1.0, 300.0),)),
        ("NaN DPI", ((float("nan"), 300.0),)),
        ("infinite DPI", ((float("inf"), 300.0),)),
    ):
        probe = SimpleNamespace(**vars(passing_inspection))
        probe.images = tuple(
            ImageInspection(
                page_number=1,
                pixel_width=1200,
                pixel_height=1200,
                effective_dpi_x=x,
                effective_dpi_y=y,
            )
            for x, y in dpi_values
        )
        result = checker.check(
            production_profile=profile,
            artifact_inspection=probe,
        )
        finding = next(
            item for item in result.findings
            if item.requirement_code == "MINIMUM_IMAGE_DPI"
        )
        assert finding.status != "PASS", (
            f"{label}: invalid or insufficient image DPI must not pass"
        )
        assert finding.blocks_approval is True, (
            f"{label}: insufficient image DPI must block approval"
        )
        print(f"[PASS] M04-01 {label}")

    # PD-06E5-E2B1: Validate configured thresholds even with complete evidence.
    from dataclasses import replace
    probe = SimpleNamespace(**vars(passing_image_inspection))
    probe.image_artifact_sha256 = "a" * 64
    probe.image_coverage_complete = True
    probe.image_inspection_issues = ()
    for threshold, expected in (
        (None, None), (300, "PASS"), (301, "FAIL"),
        (0, "NOT_EVALUATED"), (-1, "NOT_EVALUATED"),
        (float("nan"), "NOT_EVALUATED"),
        (float("inf"), "NOT_EVALUATED"),
        (True, "NOT_EVALUATED"), ("invalid", "NOT_EVALUATED"),
    ):
        configured = replace(profile, properties=tuple(
            replace(record, value=threshold)
            if record.code == "MINIMUM_IMAGE_DPI" else record
            for record in profile.properties
            if threshold is not None or record.code != "MINIMUM_IMAGE_DPI"
        ))
        result = checker.check(configured, probe, artifact_sha256="a" * 64)
        rows = [f for f in result.findings if f.requirement_code == "MINIMUM_IMAGE_DPI"]
        if expected is None:
            assert not rows
        else:
            assert len(rows) == 1 and rows[0].status == expected, rows
            assert rows[0].blocks_approval == (expected != "PASS")
        print(f"[PASS] PD-06E5-E2B1 threshold {threshold!r}: {expected or 'no finding'}")

    passing_transparency_finding = next(
        finding
        for finding in passing_result.findings
        if finding.requirement_code
        == "TRANSPARENCY_POLICY"
    )

    assert (
        passing_transparency_finding.source
        == "PREFLIGHT"
    )
    assert (
        passing_transparency_finding.severity
        == "INFO"
    )
    assert (
        passing_transparency_finding.status
        == "PASS"
    )
    assert (
        passing_transparency_finding.blocks_approval
        is False
    )

    wrong_icc_result = checker.check(

        production_profile=profile,

        artifact_inspection=wrong_icc_inspection,

    )

    wrong_icc_finding = next(

        finding

        for finding in wrong_icc_result.findings

        if finding.requirement_code

        == "ICC_PROFILE_CHECKSUM"

    )



    assert wrong_icc_finding.source == "PREFLIGHT"

    assert wrong_icc_finding.severity == "ERROR"

    assert wrong_icc_finding.status == "FAIL"

    assert wrong_icc_finding.blocks_approval is True

    assert wrong_icc_result.passed is False



    fixed_orientation_result = checker.check(

        production_profile=fixed_orientation_profile,

        artifact_inspection=passing_inspection,

    )



    fixed_width_finding = next(

        finding

        for finding in fixed_orientation_result.findings

        if finding.requirement_code == "FINISHED_WIDTH"

    )



    fixed_height_finding = next(

        finding

        for finding in fixed_orientation_result.findings

        if finding.requirement_code == "FINISHED_HEIGHT"

    )



    assert fixed_width_finding.status == "FAIL"

    assert fixed_width_finding.blocks_approval is True



    assert fixed_height_finding.status == "FAIL"

    assert fixed_height_finding.blocks_approval is True



    assert fixed_orientation_result.passed is False

    # M04-04: legacy baseline has no artifact-bound, complete white-overprint
    # evidence. Existing structural PASS findings remain valid, but overall
    # production approval must now be blocked.
    assert passing_result.passed is False
    white_finding = next(
        finding for finding in passing_result.findings
        if finding.requirement_code == "WHITE_OVERPRINT_SAFETY"
    )
    assert white_finding.status == "NOT_EVALUATED"
    assert white_finding.blocks_approval is True

    # A separate controlled synthetic fixture proves that a PASS requires
    # matching PDF identity and explicit complete coverage. It does not
    # represent coverage provided by the current PDF inspector.
    safe_observation = OverprintInspection(
        page_number=1,
        operation="f",
        stroking=False,
        overprint=True,
        overprint_mode=1,
        color_space="DeviceCMYK",
        color_components=(0.0, 0.0, 0.0, 1.0),
        paints=True,
        white_ink=False,
        color_interpretation_supported=True,
        operation_coverage_complete=True,
        exception_verified=False,
    )
    synthetic_sha = "a" * 64
    synthetic_inspection = SimpleNamespace(**vars(passing_inspection))
    synthetic_inspection.white_overprint_evidence = WhiteOverprintEvidence(
        artifact_sha256=synthetic_sha,
        observations=(safe_observation,),
        artifact_coverage_complete=True,
    )
    synthetic_result = checker.check(
        production_profile=profile,
        artifact_inspection=synthetic_inspection,
        artifact_sha256=synthetic_sha,
    )
    synthetic_white = next(
        finding for finding in synthetic_result.findings
        if finding.requirement_code == "WHITE_OVERPRINT_SAFETY"
    )
    assert synthetic_white.status == "PASS"
    assert synthetic_white.blocks_approval is False

    mismatched_result = checker.check(
        production_profile=profile,
        artifact_inspection=synthetic_inspection,
        artifact_sha256="b" * 64,
    )
    mismatched_white = next(
        finding for finding in mismatched_result.findings
        if finding.requirement_code == "WHITE_OVERPRINT_SAFETY"
    )
    assert mismatched_white.status == "NOT_EVALUATED"
    assert mismatched_white.blocks_approval is True
    print("[PASS] M04-04 artifact-bound safety approval regression")

    # PD-06E5-C2B: recursive structural evidence must be explicit.
    structural_cases = {
        "PDF_EMBEDDED_FILES": ("has_embedded_files", True),
        "PDF_JAVASCRIPT": ("has_javascript", True),
        "PDF_DOCUMENT_ACTIONS": ("has_additional_actions", True),
        "PDF_TRANSFER_FUNCTIONS": ("transfer_function_count", 1),
        "PDF_ALTERNATE_IMAGES": ("alternate_image_count", 1),
        "PDF_MULTIMEDIA": ("multimedia_object_count", 1),
    }
    for code, (field, positive) in structural_cases.items():
        for issues, value, expected in (
            ((), getattr(passing_inspection, field), "PASS"),
            (("Incomplete scan",), getattr(passing_inspection, field), "NOT_EVALUATED"),
            (None, getattr(passing_inspection, field), "NOT_EVALUATED"),
            ((), None, "NOT_EVALUATED"),
            (("Incomplete scan",), positive, "FAIL"),
            (None, positive, "FAIL"),
        ):
            probe = SimpleNamespace(**vars(passing_inspection))
            probe.structural_inspection_issues = issues
            setattr(probe, field, value)
            finding = next(f for f in checker.check(profile, probe).findings
                           if f.requirement_code == code)
            assert finding.status == expected, (code, finding, expected)
            assert finding.blocks_approval == (expected != "PASS")
    print("[PASS] PD-06E5-C2B structural coverage and failure precedence")

    for n, issues, present, validation, expected_intent, expected_icc in (
        (1, (), True, (), "PASS", "PASS"),
        (0, (), False, None, "FAIL", "FAIL"),
        (1, (), False, None, "PASS", "FAIL"),
        (1, (), True, ("Invalid ICC",), "PASS", "FAIL"),
        (1, (), True, None, "PASS", "NOT_EVALUATED"),
        (2, ("Ambiguous",), False, None, "NOT_EVALUATED", "NOT_EVALUATED"),
        (1, ("Incomplete",), True, ("Invalid ICC",), "NOT_EVALUATED", "FAIL"),
        (None, None, True, (), "NOT_EVALUATED", "NOT_EVALUATED"),
    ):
        probe = SimpleNamespace(**vars(passing_inspection))
        probe.pdfx_output_intent_count = n
        probe.output_intent_inspection_issues = issues
        probe.embedded_icc = present
        probe.icc_validation_issues = validation
        result = checker.check(profile, probe)
        for code, expected in (("PDF_OUTPUT_INTENT", expected_intent), ("PDF_EMBEDDED_ICC", expected_icc)):
            finding = next(f for f in result.findings if f.requirement_code == code)
            assert finding.status == expected, (code, finding.status, expected)
            assert finding.blocks_approval == (expected != "PASS")
    print("[PASS] PD-06E5-D2C output intent and ICC compliance safeguards")

    # Verify all structural validation requirements PASS.



    for requirement_code in STRUCTURAL_REQUIREMENT_CODES:



        finding = next(

            finding

            for finding in passing_result.findings

            if finding.requirement_code == requirement_code

        )



        assert finding.source == "VALIDATION"

        assert finding.severity == "INFO"

        assert finding.status == "PASS"

        assert finding.blocks_approval is False



    passing_finding = next(

        finding

        for finding in passing_result.findings

        if finding.requirement_code == "PDF_STANDARD"

    )

    passing_width_finding = next(

        finding

        for finding in passing_result.findings

        if finding.requirement_code == "FINISHED_WIDTH"

    )



    passing_height_finding = next(

        finding

        for finding in passing_result.findings

        if finding.requirement_code == "FINISHED_HEIGHT"

    )



    assert passing_width_finding.source == "PREFLIGHT"

    assert passing_width_finding.severity == "INFO"

    assert passing_width_finding.status == "PASS"

    assert passing_width_finding.blocks_approval is False



    assert passing_height_finding.source == "PREFLIGHT"

    assert passing_height_finding.severity == "INFO"

    assert passing_height_finding.status == "PASS"

    assert passing_height_finding.blocks_approval is False

    for bleed_code in (

        "BLEED_TOP",

        "BLEED_RIGHT",

        "BLEED_BOTTOM",

        "BLEED_LEFT",

    ):



        passing_bleed_finding = next(

            finding

            for finding in passing_result.findings

            if finding.requirement_code == bleed_code

        )



        assert passing_bleed_finding.source == "PREFLIGHT"

        assert passing_bleed_finding.severity == "INFO"

        assert passing_bleed_finding.status == "PASS"

        assert passing_bleed_finding.blocks_approval is False

    assert passing_finding.source == "PREFLIGHT"

    assert passing_finding.severity == "INFO"

    assert passing_finding.status == "PASS"

    assert passing_finding.blocks_approval is False



    passing_font_finding = next(

        finding

        for finding in passing_result.findings

        if finding.requirement_code

        == "FONT_EMBEDDING_POLICY"

    )



    assert passing_font_finding.source == "PREFLIGHT"

    assert passing_font_finding.severity == "INFO"

    assert passing_font_finding.status == "PASS"

    assert passing_font_finding.blocks_approval is False



    passing_icc_finding = next(

        finding

        for finding in passing_result.findings

        if finding.requirement_code

        == "ICC_PROFILE_CHECKSUM"

    )



    assert passing_icc_finding.source == "PREFLIGHT"

    assert passing_icc_finding.severity == "INFO"

    assert passing_icc_finding.status == "PASS"

    assert passing_icc_finding.blocks_approval is False



    # ======================================================

    # Failing artifact

    # ======================================================



    failing_inspection = SimpleNamespace(

        pdfx_version=None,

        encrypted=True,

        has_embedded_files=True,

        has_acroform=True,

        has_javascript=True,

        has_open_action=True,

        has_additional_actions=True,

        has_collection=True,

        three_d_annotation_count=1,

        movie_annotation_count=1,

        sound_annotation_count=1,

        screen_annotation_count=1,

        live_transparency_count=1,

        transfer_function_count=1,

        alternate_image_count=1,

        output_intent_count=0,
        pdfx_output_intent_count=0,
        output_intent_inspection_issues=(),

        embedded_icc=False,

        embedded_icc_sha256=None,

        page_count=1,

        media_boxes=(

            (

                0.0,

                0.0,

                300.0 * 72.0 / 25.4,

                215.0 * 72.0 / 25.4,

            ),

        ),

        trim_boxes=(

            (

                0.0,

                0.0,

                300.0 * 72.0 / 25.4,

                215.0 * 72.0 / 25.4,

            ),

        ),

        bleed_boxes=(

            (

                -5.0 * 72.0 / 25.4,

                -2.0 * 72.0 / 25.4,

                302.0 * 72.0 / 25.4,

                217.0 * 72.0 / 25.4,

            ),

        ),

        font_inspection_issues=(),
        fonts=(

            FontInspection(

                base_font="/VerificationFont",

                subtype="/TrueType",

                embedded=False,

                font_file_type=None,

            ),

        ),
        images=(),

    )



    failing_result = checker.check(

        production_profile=profile,

        artifact_inspection=failing_inspection,

    )

    allow_live_result = checker.check(
        production_profile=allow_live_profile,
        artifact_inspection=failing_inspection,
    )

    allow_live_transparency_finding = next(
        finding
        for finding in allow_live_result.findings
        if finding.requirement_code
        == "TRANSPARENCY_POLICY"
    )

    assert (
        allow_live_transparency_finding.source
        == "PREFLIGHT"
    )
    assert (
        allow_live_transparency_finding.severity
        == "INFO"
    )
    assert (
        allow_live_transparency_finding.status
        == "PASS"
    )
    assert (
        allow_live_transparency_finding.blocks_approval
        is False
    )

    failing_transparency_finding = next(
        finding
        for finding in failing_result.findings
        if finding.requirement_code
        == "TRANSPARENCY_POLICY"
    )

    assert (
        failing_transparency_finding.source
        == "PREFLIGHT"
    )
    assert (
        failing_transparency_finding.severity
        == "ERROR"
    )
    assert (
        failing_transparency_finding.status
        == "FAIL"
    )
    assert (
        failing_transparency_finding.blocks_approval
        is True
    )


    assert failing_result.passed is False

    missing_icc_finding = next(

        finding

        for finding in failing_result.findings

        if finding.requirement_code

        == "ICC_PROFILE_CHECKSUM"

    )



    assert missing_icc_finding.source == "PREFLIGHT"

    assert missing_icc_finding.severity == "ERROR"

    assert missing_icc_finding.status == "NOT_EVALUATED"

    assert missing_icc_finding.blocks_approval is True



    # Verify all structural validation requirements FAIL.



    for requirement_code in STRUCTURAL_REQUIREMENT_CODES:



        finding = next(

            finding

            for finding in failing_result.findings

            if finding.requirement_code == requirement_code

        )



        assert finding.source == "VALIDATION"

        assert finding.severity == "ERROR"

        assert finding.status == "FAIL"

        assert finding.blocks_approval is True



    failing_finding = next(

        finding

        for finding in failing_result.findings

        if finding.requirement_code == "PDF_STANDARD"

    )

    failing_width_finding = next(

        finding

        for finding in failing_result.findings

        if finding.requirement_code == "FINISHED_WIDTH"

    )



    failing_height_finding = next(

        finding

        for finding in failing_result.findings

        if finding.requirement_code == "FINISHED_HEIGHT"

    )

    for bleed_code in (

        "BLEED_TOP",

        "BLEED_RIGHT",

        "BLEED_BOTTOM",

        "BLEED_LEFT",

    ):



        failing_bleed_finding = next(

            finding

            for finding in failing_result.findings

            if finding.requirement_code == bleed_code

        )



        assert failing_bleed_finding.source == "PREFLIGHT"

        assert failing_bleed_finding.severity == "ERROR"

        assert failing_bleed_finding.status == "FAIL"

        assert failing_bleed_finding.blocks_approval is True

    assert failing_width_finding.source == "PREFLIGHT"

    assert failing_width_finding.severity == "ERROR"

    assert failing_width_finding.status == "FAIL"

    assert failing_width_finding.blocks_approval is True



    assert failing_height_finding.source == "PREFLIGHT"

    assert failing_height_finding.severity == "ERROR"

    assert failing_height_finding.status == "FAIL"

    assert failing_height_finding.blocks_approval is True

    assert failing_finding.source == "PREFLIGHT"

    assert failing_finding.severity == "ERROR"

    assert failing_finding.status == "FAIL"

    assert failing_finding.blocks_approval is True



    failing_font_finding = next(

        finding

        for finding in failing_result.findings

        if finding.requirement_code

        == "FONT_EMBEDDING_POLICY"

    )



    assert failing_font_finding.source == "PREFLIGHT"

    assert failing_font_finding.severity == "ERROR"

    assert failing_font_finding.status == "FAIL"

    assert failing_font_finding.blocks_approval is True



    # ======================================================

    # Missing font evidence

    # ======================================================



    no_font_evidence_inspection = SimpleNamespace(

        pdfx_version="PDF/X-4",

        encrypted=False,

        has_embedded_files=False,

        has_acroform=False,

        has_javascript=False,

        has_open_action=False,

        has_additional_actions=False,

        has_collection=False,

        three_d_annotation_count=0,

        movie_annotation_count=0,

        sound_annotation_count=0,

        screen_annotation_count=0,

        live_transparency_count=None,

        transfer_function_count=0,

        alternate_image_count=0,

        output_intent_count=1,
        pdfx_output_intent_count=1,
        output_intent_inspection_issues=(),
        icc_validation_issues=(),

        embedded_icc=True,

        embedded_icc_sha256=(

            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

        ),

        page_count=1,

        media_boxes=(

            (

                -3.0 * 72.0 / 25.4,

                -3.0 * 72.0 / 25.4,

                300.0 * 72.0 / 25.4,

                213.0 * 72.0 / 25.4,

            ),

        ),

        trim_boxes=(

            (

                0.0,

                0.0,

                297.0 * 72.0 / 25.4,

                210.0 * 72.0 / 25.4,

            ),

        ),

        bleed_boxes=(

            (

                -3.0 * 72.0 / 25.4,

                -3.0 * 72.0 / 25.4,

                300.0 * 72.0 / 25.4,

                213.0 * 72.0 / 25.4,

            ),

        ),

        fonts=(),
        images=(),

    )



    no_geometry_evidence_inspection = SimpleNamespace(

        pdfx_version="PDF/X-4",

        encrypted=False,

        has_embedded_files=False,

        has_acroform=False,

        has_javascript=False,

        has_open_action=False,

        has_additional_actions=False,

        has_collection=False,

        three_d_annotation_count=0,

        movie_annotation_count=0,

        sound_annotation_count=0,

        screen_annotation_count=0,

        transfer_function_count=0,

        alternate_image_count=0,

        output_intent_count=1,
        pdfx_output_intent_count=1,
        output_intent_inspection_issues=(),
        icc_validation_issues=(),

        embedded_icc=True,

        embedded_icc_sha256=(

            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

        ),

        page_count=1,

        media_boxes=(),

        trim_boxes=(),

        bleed_boxes=(),

        font_inspection_issues=(),
        fonts=(

            FontInspection(

                base_font="TestFont",

                subtype="/TrueType",

                embedded=True,

                font_file_type="/FontFile2",

            ),

        ),
        images=(),

    )



    no_font_evidence_result = checker.check(

        production_profile=profile,

        artifact_inspection=no_font_evidence_inspection,

    )

    no_transparency_evidence_finding = next(
        finding
        for finding in no_font_evidence_result.findings
        if finding.requirement_code
        == "TRANSPARENCY_POLICY"
    )

    assert (
        no_transparency_evidence_finding.source
        == "PREFLIGHT"
    )
    assert (
        no_transparency_evidence_finding.severity
        == "ERROR"
    )
    assert (
        no_transparency_evidence_finding.status
        == "NOT_EVALUATED"
    )
    assert (
        no_transparency_evidence_finding.blocks_approval
        is True
    )



    no_geometry_evidence_result = checker.check(

        production_profile=profile,

        artifact_inspection=no_geometry_evidence_inspection,

    )



    font_finding = next(

        finding

        for finding in no_font_evidence_result.findings

        if finding.requirement_code

        == "FONT_EMBEDDING_POLICY"

    )



    for geometry_code in (

        "FINISHED_WIDTH",

        "FINISHED_HEIGHT",

        "BLEED_TOP",

        "BLEED_RIGHT",

        "BLEED_BOTTOM",

        "BLEED_LEFT",

    ):



        no_geometry_finding = next(

            finding

            for finding in no_geometry_evidence_result.findings

            if finding.requirement_code == geometry_code

        )



        assert no_geometry_finding.source == "PREFLIGHT"

        assert no_geometry_finding.severity == "ERROR"

        assert no_geometry_finding.status == "NOT_EVALUATED"

        assert no_geometry_finding.blocks_approval is True



    page_box_finding = next(

        finding

        for finding in no_geometry_evidence_result.findings

        if finding.requirement_code

        == "PDF_PAGE_BOX_RELATIONSHIPS"

    )



    assert page_box_finding.source == "VALIDATION"

    assert page_box_finding.severity == "ERROR"

    assert page_box_finding.status == "NOT_EVALUATED"

    assert page_box_finding.blocks_approval is True



    assert no_geometry_evidence_result.passed is False



    assert font_finding.source == "PREFLIGHT"

    assert font_finding.severity == "ERROR"

    assert font_finding.status == "NOT_EVALUATED"

    assert font_finding.blocks_approval is True

    assert no_font_evidence_result.passed is False



    # ======================================================

    # Report

    # ======================================================



    print(

        f"Structural PASS : "

        f"{len(STRUCTURAL_REQUIREMENT_CODES)} / "

        f"{len(STRUCTURAL_REQUIREMENT_CODES)}"

    )

    print(

        f"Structural FAIL : "

        f"{len(STRUCTURAL_REQUIREMENT_CODES)} / "

        f"{len(STRUCTURAL_REQUIREMENT_CODES)}"

    )

    print(

        f"PDF Standard PASS : "

        f"{passing_finding.status}"

    )

    print(

        f"PDF Standard FAIL : "

        f"{failing_finding.status}"

    )

    print(

        f"Font PASS         : "

        f"{passing_font_finding.status}"

    )

    print(

        f"Font FAIL         : "

        f"{failing_font_finding.status}"

    )

    print(

        f"Font No Data      : "

        f"{font_finding.status}"

    )

    print()

    print("[PASS] Production Compliance Checker")





if __name__ == "__main__":

    main()