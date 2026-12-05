# FB-M05-08 — External Preflight Provenance Design

**Status:** EP-011 implemented and regression-verified on `fb-m05-08-provenance`; formal closure review pending
**Branch:** `fb-m05-08-provenance`
**Scope:** EP-011 initially; EP-012–EP-014 tracked for subsequent review
**Baseline:** FB-M05-07 merged to `main` (`d07d0fc`)

## 1. Purpose and boundaries

Define the operator-attested association between an externally generated Adobe Acrobat Pro preflight report and a registered Family Book production PDF. Family Book cannot independently prove which source PDF Acrobat examined. Neither a matching filename nor an operator's attestation constitutes cryptographic execution proof.

FB-M05-07 already verifies the managed registered PDF's SHA-256 and size before report retention. FB-M05-08 must preserve that prerequisite, the original report, its digest, and the separation between provider-reported PASS and Family Book's authoritative compliance/production approval.

Sections 2–8 retain the original design proposal and open questions as historical context. Section 10 records the subsequent EP-011 implementation and verification; formal closure remains subject to review.

## 2. Observed baseline (historical, before EP-011 implementation)

The uploaded repository's `acrobat_preflight_report_parser.py` extracts `document_name`, `profile`, `pages_checked`, `processed_at`, `acrobat_version`, `outcome`, and `findings`. It expressly does not authenticate the source PDF.

The uploaded `acrobat_preflight_import_service.py` requires `operator_confirmed=True`, retains the report, and records a preflight run and findings. It does not yet distinguish a confirmed filename discrepancy from a known wrong-artifact association. The uploaded archive predates the FB-M05-07 integrity integration; the current repository version must be checked before implementing changes.

## 3. EP-011 policy decision

1. **Matching names:** Show the Acrobat-reported document name and the registered artifact filename; require the ordinary operator attestation. A name match is not identity proof.
2. **Different names:** Do not automatically reject. Show both names and require a **separate explicit confirmation** that the difference is understood and attributable to renaming or another documented benign naming difference. Without that additional confirmation, reject the import before retaining evidence.
3. **Known wrong artifact:** If the operator knows that Acrobat examined a different PDF, reject the import regardless of ordinary or additional confirmation. A user interface must not permit a known mismatch to be overridden as a harmless filename difference.
4. **Missing reported name:** Disclose that the Acrobat document name is unavailable, require explicit operator attestation, and do not imply that a name comparison was performed. The currently supported parser requires a report header containing a document name; handling genuinely absent names may require a separately approved parser/report-format change.
5. **Indeterminate association:** Where the operator cannot truthfully attest to the report's association with the registered PDF, do not import it as evidence for that artifact.

The decision distinguishes **filename discrepancy** (not conclusive) from **known artifact mismatch** (disqualifying).

## 4. Proposed service contract and validation order (historical)

The exact API shape remains subject to implementation review. The service boundary must receive independently meaningful declarations rather than relying on a UI-only warning. Candidate inputs are:

- `operator_confirmed`: explicit report-to-artifact attestation (existing).
- `known_artifact_mismatch`: operator's affirmative declaration that the report belongs to a different PDF; true must cause rejection.
- `filename_difference_confirmed`: separate affirmative declaration when reported and registered filenames differ.

Validation order:

1. Validate artifact identifier and ordinary attestation.
2. Verify the registered managed PDF using FB-M05-07 integrity verification.
3. Read/parse the supplied Acrobat report **without retaining it** and obtain its reported document name.
4. Compare the reported name with the registered filename using a narrowly defined, documented comparison policy; do not infer content identity from matching names.
5. Reject a known wrong-artifact declaration; reject an unexplained/unconfirmed name difference; reject inability to attest.
6. Only after all checks pass, retain the original report and create/transition the preflight run and findings using the established persistence workflow.

**Implementation constraint:** Do not introduce a second report parser with divergent semantics. Investigate whether evidence storage can accept a previously parsed report or otherwise avoid inconsistent validation/retention. Do not add database columns without a separate architecture decision. Historical recording of the additional attestation, if required, must be designed explicitly rather than assumed to exist.

## 5. Presentation and audit expectations

Before confirmation, show the selected registered artifact identifier and filename, Acrobat-reported document name, and a clear statement that Family Book cannot independently verify which PDF Acrobat examined. For differing names, present a separate explicit confirmation and make the discrepancy visible. The operator must be able to stop rather than attest.

The system must not display a filename match, additional confirmation, or provider PASS as verified source identity or as internal compliance approval. Define how any additional attestation is preserved in historical evidence during the EP-014 review; a transient checkbox alone is not proof of durable auditability.

## 6. Acceptance verification originally proposed

| Case | Expected result |
|---|---|
| Same reported and registered filename, ordinary attestation | Import permitted if all existing validations pass |
| Different filenames, no additional confirmation | Reject before evidence retention and run creation |
| Different filenames, separate affirmative confirmation | Import permitted, association remains operator-attested |
| Known wrong artifact, even with both confirmations | Reject before evidence retention and run creation |
| Ordinary confirmation absent | Reject before evidence retention and run creation |
| Registered PDF missing, changed, or unsafe | Reject under FB-M05-07 checks |
| Unsupported/malformed Acrobat report | Reject without creating a completed run |
| Missing reported name | Explicitly handle only after supported parser behavior is defined |
| Accepted report with provider PASS | No automatic Family Book compliance PASS or production approval |

Add permanent tests under `verification/`, including service-level tests that bypass the UI and check for **no new retained evidence or preflight run on rejection**. Preserve existing Acrobat PASS/FAIL regression coverage.

## 7. EP-012–EP-014 follow-on work

- **EP-012:** Confirm the provider name, reported profile, available Acrobat version and report metadata are retained accurately, without inventing a profile fingerprint.
- **EP-013:** Define how the provider-reported profile is compared with configured `PREFLIGHT_PROFILE_REFERENCE`, and how a known mismatch is disclosed. Do not assume string equivalence proves profile-content equivalence.
- **EP-014:** Verify that later changes to the registered PDF or profile do not rewrite historical run identity, attestation, retained report, digest, or results. Determine whether extra attestation data needs durable representation before declaring closure.

## 8. Open implementation questions (historical)

1. What comparison rule should be applied to Acrobat's `document_name` and the registered artifact's `filename` (for example, exact case-sensitive basename comparison)? No normalization policy is approved yet.
2. How will the separate filename-difference attestation be recorded and made available to historical review without an unapproved schema change?
3. Does the current evidence storage interface allow parsing/validation before retention without duplicate parsing or inconsistent results?
4. Which web/dashboard route gathers the operator's declarations, and how will it distinguish filename discrepancy from known wrong artifact?

**Next controlled action:** Review current service, evidence storage, and dashboard interfaces against this proposal. Resolve open contract/audit questions before implementing EP-011. Do not declare EP-011–EP-014 closed on the basis of this document.

## 9. EP-011 — Simplified Implementation Decision

The existing Acrobat import architecture will be retained.

1. Require operator confirmation for every report import.
2. When filenames differ, require additional confirmation and a brief explanation.
3. Reject imports when the operator identifies a known wrong-document association.
4. Preserve the explanation using the existing evidence-storage mechanism.
5. Verify the registered PDF integrity before accepting the report.

No new database tables or separate attestation subsystem are required
for this implementation.

Operator confirmation does not independently prove which PDF Acrobat examined.

## 10. EP-011 — Implementation and verification record

**Branch:** `fb-m05-08-provenance`
**Implementation commits:**

- `5e9c33c` — Reject known wrong-document Acrobat reports; add regression coverage.
- `1268163` — Add Acrobat report filename comparison, separate mismatch confirmation, written explanation, accompanying attestation evidence, and regression coverage.

The implementation retains the existing Acrobat import service and evidence-storage architecture. The original Acrobat report remains unchanged. A filename difference requires additional operator confirmation and a brief written explanation, preserved alongside the retained report. An operator-declared known wrong-document association is rejected. Ordinary operator confirmation and the FB-M05-07 registered PDF integrity check remain prerequisites. No new database tables or independent attestation subsystem were introduced.

**Verification reported after commit `1268163`:**

```text
python verification/verify_m05_02_acrobat_import_service.py \
    [historical PASS report — not distributed] \
    [historical FAIL report — not distributed]
[PASS] Acrobat report import, findings, evidence recovery and operator confirmation
```

The working-tree change review before that commit showed only the import service, evidence storage, and existing permanent verification file. This record is based on the successful local verification and commit output; the archived repository snapshot used to prepare this documentation update predates `1268163`.

**Limitations and follow-up:** The attestation is procedural, not cryptographic proof of which PDF Acrobat examined. A matching filename does not establish PDF identity. The earlier missing-name/parser-format question is not claimed resolved. User-interface presentation requirements should be assessed separately if not already implemented. EP-012, EP-013, and EP-014 remain open. This section records implementation and regression verification of EP-011, not closure of the entire M05 provenance workstream.
