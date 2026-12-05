"""Coverage of the internal technical checklist, not PDF/X certification."""

STRUCTURAL = frozenset({
    'PDF_ENCRYPTION', 'PDF_EMBEDDED_FILES', 'PDF_ACROFORM',
    'PDF_JAVASCRIPT', 'PDF_DOCUMENT_ACTIONS', 'PDF_COLLECTION',
    'PDF_MULTIMEDIA', 'PDF_TRANSFER_FUNCTIONS', 'PDF_ALTERNATE_IMAGES',
    'PDF_OUTPUT_INTENT', 'PDF_EMBEDDED_ICC', 'PDF_PAGE_BOX_RELATIONSHIPS',
})
DIRECT = frozenset({
    'PDF_STANDARD', 'FINISHED_WIDTH', 'FINISHED_HEIGHT', 'BLEED_TOP',
    'BLEED_RIGHT', 'BLEED_BOTTOM', 'BLEED_LEFT', 'PRINTER_MARKS',
    'ICC_PROFILE_CHECKSUM', 'MAXIMUM_TOTAL_INK_COVERAGE',
    'MINIMUM_IMAGE_DPI', 'MINIMUM_LINE_WIDTH', 'TRANSPARENCY_POLICY',
    'OVERPRINT_POLICY', 'FONT_EMBEDDING_POLICY',
})
INDIRECT = frozenset({'MIXED_ORIENTATION_ALLOWED', 'ICC_PROFILE_REFERENCE',
                      'PREFLIGHT_PROFILE_REFERENCE', 'HUMAN_APPROVAL_REQUIRED'})


def expected_requirements(profile):
    """Return the supported checklist or None for an unsupported configuration."""
    if profile is None:
        return None
    values = {p.code: p.value for p in profile.properties}
    if len(values) != len(profile.properties) or values.keys() - (DIRECT | INDIRECT):
        return None
    if any(value is None for value in values.values()):
        return None
    dimensions = {'FINISHED_WIDTH', 'FINISHED_HEIGHT'}
    if dimensions & values.keys() or 'MIXED_ORIENTATION_ALLOWED' in values:
        if not dimensions <= values.keys():
            return None
    if 'MIXED_ORIENTATION_ALLOWED' in values and type(values['MIXED_ORIENTATION_ALLOWED']) is not bool:
        return None
    if 'ICC_PROFILE_REFERENCE' in values and not values.get('ICC_PROFILE_CHECKSUM'):
        return None
    for code, allowed in (
        ('TRANSPARENCY_POLICY', ('PROHIBIT', 'ALLOW_LIVE')),
        ('FONT_EMBEDDING_POLICY', ('ALL_FONTS_EMBEDDED',)),
        ('PRINTER_MARKS', ('NONE', 'CROP_MARKS', 'REGISTRATION_MARKS', 'CROP_AND_REGISTRATION_MARKS')),
    ):
        if code in values and values[code] not in allowed:
            return None
    # Orientation is evaluated by both dimension rows; ICC reference identifies
    # the resource whose bytes are checked by the checksum row. External
    # preflight and human approval are separate from the internal checklist.
    return STRUCTURAL | {'WHITE_OVERPRINT_SAFETY'} | (DIRECT & values.keys())


def verify_requirement_coverage(*, artifact, profile, evaluation,
                                artifact_verified, profile_verified):
    """Require exact, artifact-bound, conclusive internal findings."""
    if not artifact_verified or not profile_verified or evaluation is None:
        return False
    expected = expected_requirements(profile)
    if expected is None or evaluation.production_artifact_id != artifact.production_artifact_id:
        return False
    reference = getattr(artifact, 'file_reference', None)
    if not reference or getattr(evaluation, 'evidence_reference', None) != reference:
        return False
    seen = set()
    for finding in evaluation.findings:
        code = finding.requirement_code
        if (code not in expected or code in seen
                or finding.production_evaluation_id != evaluation.production_evaluation_id
                or getattr(finding, 'evidence_reference', None) != reference
                or getattr(finding, 'evidence_provenance', None) != ('VALIDATION' if code in STRUCTURAL else 'PREFLIGHT')
                or finding.evaluation_result not in ('PASS', 'FAIL')):
            return False
        seen.add(code)
    return seen == expected
