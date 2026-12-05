# PD-06A — Technical Compliance Coverage Audit

**Project:** Family Book
**Date:** 2026-11-29
**Baseline:** `fb-production-dashboard`, reported commit `38dfa09` (PD-05B)
**Status:** Static source audit; implementation and runtime coverage verification pending.

## 1. Purpose and scope

Determine which production requirements are supported, what the existing findings actually establish, and what prevents a defensible READY decision. Reuse the existing production subsystem; do not attempt to recreate a complete commercial PDF/X validator.

Source basis: `familybook-src(20261128-072411).zip`, with the six PD-01A through PD-05B patches applied successfully in a temporary extraction. The reported Git commit is from the developer's console; the reconstructed tree was not independently matched to that Git commit. This is a static audit, not a new execution of the verification suite. Existing test filenames below identify regression entry points, not newly certified test results.

## 2. Current observed publication

The development project `historical development project`, Publication 1, Artifact 3, Evaluation 5, has 24 internal findings: 22 PASS, one FAIL (minimum image resolution: 120.41 DPI against 300 DPI), one NOT_EVALUATED (white overprint safety). Acrobat run 4 reports PDF/X-4 PASS with operator-confirmation-only identity and no configured external profile comparison. These are previously observed records, not a fresh inspection of the PDF. Overall readiness remains NOT READY.

## 3. Controlled property coverage

The catalog defines 19 properties; the archived Testing Production Profile configures 14. The installed database profile must be independently checked for currency in PD-07. “Bounded” means the implementation supports a specific claim, not necessarily every PDF construct. “Partial” means the current implementation cannot establish comprehensive coverage. “External” and “Workflow” identify requirements outside ordinary PDF inspection.

| Controlled property | Testing YAML | Existing inspection/evaluation | Coverage and outstanding work |
|---|---|---|---|
| PDF_STANDARD | PDF/X-4 | `PdfArtifactInspector.inspect` reads `/GTS_PDFXVersion`; checker compares string | Partial: declaration is not ISO conformance; independent standard evidence required |
| FINISHED_WIDTH | 297 mm | Inherited TrimBox; checker converts points to mm and checks dimensions | Bounded: test missing individual boxes, page rotation and UserUnit; prevent exception or false PASS |
| FINISHED_HEIGHT | 210 mm | Same paired dimension check | Bounded: same limitations |
| MIXED_ORIENTATION_ALLOWED | true | `_page_size_matches` permits swapped dimensions | Supporting policy, not a separate finding; account for it in coverage mapping |
| BLEED_TOP | 3 mm | TrimBox/BleedBox difference | Bounded geometric check; verify rotation, units, missing boxes; does not establish artwork extends to bleed |
| BLEED_RIGHT | 3 mm | Same | Same |
| BLEED_BOTTOM | 3 mm | Same | Same |
| BLEED_LEFT | 3 mm | Same | Same |
| PRINTER_MARKS | Not configured | `printer_marks_inspector`, `printer_marks_evaluator`; explicit requirements accepted by service | Partial: dashboard does not pass explicit requirements; map profile policy to supported marks and prove coverage |
| ICC_PROFILE_REFERENCE | PSOcoated_v3.icc | Resource reference/resolver; inspector extracts first output intent profile | Supporting configuration; verify reference resolves to expected bytes and intended output intent |
| ICC_PROFILE_CHECKSUM | Configured SHA-256 | Inspector hashes embedded profile; checker compares checksum | Bounded identity check; first output intent only, not full color conformance |
| MAXIMUM_TOTAL_INK_COVERAGE | Not configured | `total_ink_coverage` evaluator and Ghostscript adapter | Evidence-dependent; inspector does not supply authoritative TAC; integrate only validated final-output measurements |
| MINIMUM_IMAGE_DPI | 300 DPI | `_inspect_page_images`; checker compares minimum effective DPI | Partial: page-level Image XObjects only; nested forms and inline images not covered; empty observations currently PASS |
| MINIMUM_LINE_WIDTH | Not configured | Render stroke capture and artifact-bound stroke evidence | Partial: Family Book-controlled strokes only; external vector graphics excluded; dashboard does not supply stroke evidence |
| TRANSPARENCY_POLICY | PROHIBIT | `_count_live_transparency` with recursive resource inspection | Partial: establish complete reachable content/resource coverage before relying on absence |
| OVERPRINT_POLICY | Not configured | `_inspect_page_overprint`; checker detects observed prohibited overprint | Partial: absence cannot establish PASS; policy-specific evidence needed |
| FONT_EMBEDDING_POLICY | ALL_FONTS_EMBEDDED | Page-level font dictionaries and direct FontDescriptor font-file entries | Partial: nested/inherited resources and descendant fonts require review; prove complete font inventory |
| PREFLIGHT_PROFILE_REFERENCE | Not configured | Acrobat import and profile comparison; readiness policy | External: require matching profile and verified artifact/report identity when configured |
| HUMAN_APPROVAL_REQUIRED | false | Separate workflow policy; readiness engine explicitly technical only | Workflow: do not conflate technical readiness with human approval |

## 4. Additional structural and safety checks

These findings are not one-to-one mappings to catalog properties. All are implemented in `compliance_checker.py` using `pdf_artifact_inspector.py` evidence.

| Finding | Current evidence and limitation |
|---|---|
| PDF_ENCRYPTION | PDF encryption flag; bounded check |
| PDF_EMBEDDED_FILES | Catalog Names/EmbeddedFiles presence; not comprehensive attachment traversal |
| PDF_ACROFORM | Catalog AcroForm presence |
| PDF_JAVASCRIPT | Catalog Names/JavaScript presence; other action locations not comprehensively inspected |
| PDF_DOCUMENT_ACTIONS | Catalog OpenAction and AA; not exhaustive action traversal |
| PDF_COLLECTION | Catalog Collection presence |
| PDF_MULTIMEDIA | Page annotation subtype counts; bounded to inspected annotations |
| PDF_TRANSFER_FUNCTIONS | Page-level ExtGState TR/TR2; nested resources not comprehensively inspected |
| PDF_ALTERNATE_IMAGES | Page-level XObject Alternates; nested resources not comprehensively inspected |
| PDF_OUTPUT_INTENT | Output intent count; not complete validation of output intent semantics |
| PDF_EMBEDDED_ICC | First output intent embedded profile presence; not full ICC validity |
| PDF_PAGE_BOX_RELATIONSHIPS | Page box containment/geometry; verify malformed, missing and unusual geometry cases |
| WHITE_OVERPRINT_SAFETY | Dedicated conservative evaluator; incomplete painting coverage and missing digest binding in ordinary dashboard evaluation |

## 5. Priority findings from source inspection

### 5.1 White overprint: two separate gaps

`pdf_artifact_inspector.py`, `_inspect_page_overprint` (around lines 182–320), tracks q/Q, k, gs and Tj/TJ/f/f*. It records non-stroking state, interprets DeviceCMYK only, leaves `paints=None`, and sets `operation_coverage_complete=False` (line 313). `inspect` sets `artifact_coverage_complete=False` (line 900). The evaluator must not return PASS merely because no hazard was observed.

There is also a distinct integration issue: `internal_evaluation_service.py` lines 92–120 invokes the checker without `artifact_sha256` when neither stroke evidence nor explicit printer-mark requirements are supplied. PD-01A's dashboard route uses that ordinary call path. The checker requires a matching digest for white-overprint evidence. Fix binding separately from inspection completeness; binding alone cannot establish PASS. Review the explicit marks branch's expectation of a top-level inspection digest against the inspection model before expanding it.

### 5.2 Image resolution: potentially misleading absence

`_inspect_page_images` (lines 322–484) follows page-level q/Q/cm/Do and skips non-Image XObjects. It does not descend into forms or process inline images. The checker (around lines 1015–1089) returns PASS when no raster observations exist, even though the traversal is incomplete. Add explicit coverage evidence; incomplete absence must not establish PASS. Test nested transforms, matrix composition order, repeated placements, page UserUnit, malformed streams and unsupported image constructs. Retain a valid observed failure even if other content is uninspected.

### 5.3 Profile and evidence wiring

The dashboard calls `evaluate_artifact` with the current profile and a descriptive requirements reference, not a verified immutable profile snapshot. The existing readiness engine requires independently supplied artifact, profile, external evidence, standard and coverage verification flags. PD-05B supplies none of those flags; READY is intentionally unavailable. Preserve that safeguard.

## 6. Existing verification inventory

Paths below are relative to `verification/`. These scripts exist in the archive; they were not rerun for this document.

| Area | Regression entry points |
|---|---|
| Profile catalog/configuration | `verify_production_profile_loader.py`, `verify_production_profile_retrieval.py`, `verify_production_icc_resource_resolver.py` |
| Core inspection/checker | `verify_pdf_artifact_inspector.py`, `verify_production_compliance_checker.py`, `verify_production_compliance_result.py` |
| Transparency | `verify_pdf_transparency_inspection.py` |
| Overprint | `verify_pdf_overprint_inspection.py`, `verify_m04_04_overprint_inspector_evidence.py`, `verify_m04_04_white_overprint_safety.py`, `verify_m04_04_artifact_binding.py` |
| Line width | `verify_m04_03_minimum_line_width.py`, `verify_m04_03_stroke_artifact_binding.py`, `verify_m04_03_internal_evaluation_integration.py` |
| Ink coverage | `verify_m04_05_tac_evaluator.py`, `verify_m04_05_tac_ghostscript_adapter.py`, `verify_m04_05_tac_compliance_integration.py` |
| Printer marks | `verify_m04_06_printer_marks_pdf_inspector.py`, `verify_m04_06_printer_marks_evaluator.py`, `verify_m04_06_printer_marks_workflow_integration.py` |
| Evaluation persistence | `verify_m03_internal_evaluation.py`, `verify_m03_evaluation_history.py` |
| External evidence | `verify_m05_02_acrobat_dashboard_upload.py` |
| Readiness policy | `verify_pd_05a_print_readiness.py` (added by PD-05A) |

## 7. Recommended implementation sequence

1. PD-06B: establish a bounded reusable content/resource traversal and explicit coverage contract. Track resource scope, invocation context, graphics state, transforms, recursion/cycles and unsupported content. Do not claim complete coverage for unknown constructs. Start with focused synthetic fixtures, not a universal PDF interpreter.
2. PD-06C: integrate white-overprint inspection and digest binding. Test unsafe, safe within proven scope, unsupported and mismatched evidence cases. Retain NOT_EVALUATED outside supported scope.
3. PD-06D: extend image inspection to nested forms and inline images; require coverage before PASS or not-applicable. Include transform and repeated-placement tests.
4. PD-06E: map every applicable property and mandatory structural check to evidence and coverage. Review remaining partial checks and conditional marks/TAC/stroke wiring. Use independent external evidence where appropriate rather than duplicating a full PDF/X validator.
5. PD-07: verify retained artifact integrity, evaluation profile currency, external report identity and integrity, and independent standard evidence. Keep historical records immutable. Enable readiness flags only from verified inputs.

## 8. Acceptance and exclusions

PD-06A delivers the static inventory and prioritized gaps; it does not certify comprehensive PDF inspection, change database records, fix the actual low-resolution image, or authorize READY. The developer should review and commit this document before implementation. For subsequent milestones, every applicable requirement must be explicitly accounted for; unsupported or missing evidence must prevent readiness, and a proven blocking failure must remain NOT READY. Optional unconfigured requirements must not silently become mandatory. Human print approval remains separate.

The testing profile is not a confirmed commercial printer specification. The actual printer's requirements and independent PDF/X evidence must be established before production release.
