# FB-M05-01 — External Preflight Requirements and Evidence Contract

**Project:** Family Book  
**Milestone:** FB-M05 — External Preflight Lifecycle  
**Status:** Revised design baseline — DD-01–DD-16, R01–R07, SG-01–SG-06, C01–C03 approved as qualified below; implementation ongoing  
**Date:** 2026-10-18  
**Scope:** Requirements, architecture resolutions, and persistence contracts; this document records separately authorized implementation work

## 1. Purpose

Define how Family Book requests, executes, records, validates, retains, and uses evidence from independent external PDF preflight providers. External preflight is a source of evidence, not an automatic production approval mechanism.

## 2. System boundaries and authority

- **Production Artifact:** The registered output PDF, identified by its artifact record and verified SHA-256 digest.
- **External preflight provider:** A CLI, service, or imported-report source performing checks and emitting a native report.
- **Adapter:** Provider-specific invocation, collection, and translation boundary.
- **External Preflight Lifecycle:** Family Book-owned request orchestration, status, evidence integrity, and historical execution record.
- **Production compliance evaluation:** Family Book-owned interpretation of requirements against validated evidence, including internal checks.
- **Final production approval:** A separate decision requiring all applicable checks and any mandated human authorization.

A provider's `PASS` statement is not by itself Family Book compliance `PASS`, and compliance `PASS` is not by itself final production approval.

## 3. Normative requirements

The terms **MUST**, **MUST NOT**, and **SHOULD** express required, prohibited, and recommended behavior respectively. Each requirement traces to an approved design decision.

### 3.1 Identity, history, and lifecycle

| ID | Requirement | Decision |
|---|---|---|
| EP-001 | Each intentional external preflight run MUST produce its own distinct historical execution record associated with a registered Production Artifact. | DD-01 |
| EP-002 | Finalized execution records MUST be immutable; retries MUST NOT overwrite them. | DD-01, DD-11 |
| EP-003 | Persisted executions MUST transition through `PENDING`, `RUNNING`, then exactly one terminal execution status: `COMPLETED` or `FAILED`; unsupported operations are `FAILED` with structured classification `UNSUPPORTED`. | DD-02, DD-11 |
| EP-004 | Execution status MUST be independent of compliance outcome: `PASS`, `FAIL`, or `NOT_EVALUATED`. | DD-02 |
| EP-005 | Each manual report-upload submission MUST have a unique submission identifier; replay of the same submission identifier MUST NOT create a second run. Identical report bytes MAY be imported again only as a new intentional submission. | DD-12 |
| EP-006 | An intentional re-import MUST use a new submission identifier and preserve independent run and evidence history, even when the report bytes match a previous import. | DD-12 |
| EP-007 | Concurrent manual imports MUST retain isolated evidence without overwriting another run; database finalization MUST NOT present incomplete imports as successful. Automated provider concurrency is outside the current manual-import scope. | DD-12 |
| EP-008 | Automated-provider execution timeouts do not apply to manual Acrobat report imports. If automated execution is added later, its timeout and failure-handling policy MUST be specified and verified before release. | DD-13 |
| EP-009 | After interruption or restart, an incomplete manual import MUST NOT be represented as a successful completed preflight. Retained orphan evidence or unfinished run records MUST remain available for explicit reconciliation; automated-provider process resumption is outside the current scope. | DD-13 |

### 3.2 Artifact and profile identity

| ID | Requirement | Decision |
|---|---|---|
| EP-010 | Family Book MUST retain the registered artifact SHA-256 and verify the managed artifact bytes against it when preparing evidence for use. For manually executed Acrobat preflight, Family Book does not assert that it verified the PDF before the operator opened it. | DD-03 |
| EP-011 | Manually imported external reports MUST be explicitly associated with a registered artifact through operator confirmation; the association MUST be identified as operator-attested, not independently cryptographically proven. A known mismatch MUST NOT be accepted as matching evidence. | DD-03 |
| EP-012 | Each imported report MUST preserve the provider and preflight profile name reported by the provider, together with available version and execution details. A profile-definition fingerprint is not required for manual Acrobat imports. | DD-04 |
| EP-013 | Family Book MUST retain the report's declared profile name and the operator's association with the artifact. Where `PREFLIGHT_PROFILE_REFERENCE` is configured, a known name mismatch MUST be disclosed rather than silently treated as a match; independent proof of the profile definition is not required for manual imports. | DD-04 |
| EP-014 | Subsequent artifact or profile changes MUST NOT rewrite historical execution identity, operator attestation, retained report, or results. | DD-03, DD-04 |

### 3.3 Reports, findings, and authority

| ID | Requirement | Decision |
|---|---|---|
| EP-015 | Family Book MUST retain the original provider-native report (e.g., XML, JSON, PDF) and its SHA-256 digest, associated with the execution. | DD-09 |
| EP-016 | Parsed findings MUST retain per-rule observation, affected page/object when available, original provider severity/message, and report/execution provenance. | DD-05 |
| EP-017 | Parsed findings MUST be treated as derived from, not replacements for, the original report. | DD-05, DD-09 |
| EP-018 | A missing, corrupt, or unverified required report MUST NOT support authoritative compliance `PASS`. | DD-09 |
| EP-019 | `FAILED` executions, including those classified `UNSUPPORTED`, MUST preserve reasons and available partial diagnostics; partial evidence MUST NOT support authoritative `PASS`. | DD-08, DD-13 |
| EP-020 | Family Book MUST apply an explicit evidence-selection policy; it MUST NOT automatically designate the latest execution as authoritative. | DD-06 |
| EP-021 | Eligibility for selection MUST require valid retained evidence, explicit operator-attested artifact association for manual imports, and disclosure of any known artifact or required-profile mismatch. Selection alone MUST NOT imply independently verified Acrobat execution or final production approval; insufficient evidence yields `NOT_EVALUATED`. | DD-06 |
| EP-022 | Family Book MUST independently interpret the findings against its production requirements. | DD-05, DD-10 |
| EP-023 | Final approval MUST be separate from external preflight execution and compliance evaluation, and MUST bind the exact artifact and supporting evidence; human approval is required where policy demands it. | DD-10 |

### 3.4 Provider boundary and operational safety

| ID | Requirement | Decision |
|---|---|---|
| EP-024 | Lifecycle, validation, retention, and compliance authority MUST remain provider-independent; provider-specific behavior belongs in adapters. | DD-07 |
| EP-025 | Initial delivery MAY implement one provider adapter without embedding that provider's semantics in the core contract. | DD-07 |
| EP-026 | External tools MUST execute with restricted permissions, read-only PDF access, and per-execution isolated working directories. | DD-14 |
| EP-027 | Network access MUST be disabled unless required by an approved provider; executable paths and arguments MUST be controlled and untrusted input MUST NOT be interpolated into commands. | DD-14 |
| EP-028 | CPU, memory, disk, and runtime limits MUST protect the application; reports MUST be validated before persistence. | DD-14 |
| EP-029 | Temporary working files MUST be cleaned up appropriately without deleting retained evidence; credentials MUST NOT appear in logs or reports. | DD-14 |

### 3.5 Persistence, retention, and disposal

| ID | Requirement | Decision |
|---|---|---|
| EP-030 | SQLite MUST hold structured metadata, execution statuses, artifact/profile identities, report digests, and findings; original report files MUST reside in controlled project storage. | DD-15 |
| EP-031 | Evidence files MUST use managed references rather than arbitrary unrestricted paths. | DD-15 |
| EP-032 | Database access MUST use existing Persistence and Operations boundaries. | DD-15 |
| EP-033 | Finalization MUST NOT commit `COMPLETED` with missing or unverified required evidence; failed persistence MUST leave recoverable, non-authoritative evidence. | DD-15 |
| EP-034 | Artifact deletion/replacement or subsequent executions MUST NOT silently remove historical evidence. | DD-15, DD-16 |
| EP-035 | Finalized records and evidence MUST be retained by default; disposal MUST be explicit, authorized, policy-controlled, and audited. | DD-16 |
| EP-036 | Evidence supporting active approvals or applicable retention obligations MUST NOT be disposed of. | DD-16 |
| EP-037 | Disposal MUST preserve an immutable audit record of what, when, why, and authorizing actor; it MUST NOT convert historical `FAIL` to `PASS`. | DD-16 |
| EP-038 | When evidence has been disposed of, Family Book MUST NOT represent the historical conclusion as currently independently verifiable. | DD-16 |
| EP-039 | Retention periods and disposal authorization MUST be configurable rather than hard-coded. | DD-16 |

### 3.2.1 Approved manual Acrobat provenance simplification (2026-10-21)

For manually imported Acrobat reports, EP-010–EP-014 use **operator-attested provenance** rather than cryptographic proof of Acrobat's historical execution. Family Book verifies its managed registered artifact digest, preserves the original report and its digest, records the provider-reported profile name and available metadata, and requires explicit operator confirmation of the report-to-artifact association. The association does not establish which bytes Acrobat actually examined. No `.kfp` fingerprint, execution fingerprint, or cryptographic report-to-PDF binding is required. A provider `PASS` remains distinct from Family Book compliance evaluation and final approval. Automated-provider execution controls elsewhere in this contract remain subject to separate applicability review.

## 3.6 Approved architecture-review resolutions (R01–R07)

These resolutions supplement DD-01–DD-16 and govern interpretation of the requirements above. They are approved architectural directions, **not** approval of physical schema migrations, interfaces, or implementation.

| Review | Approved resolution | Consequence / requirement clarification |
|---|---|---|
| R01 | `REQUESTED` is a service action; `PENDING` is the persisted initial state. Represent unsupported operations as `FAILED` with structured diagnostic classification `UNSUPPORTED` (SG-02). | EP-003 uses `PENDING → RUNNING → COMPLETED / FAILED`. No status CHECK migration is proposed (SG-02). |
| R02 | Extend existing Production Persistence structures, not a parallel database. | Retain `production_preflight_run`; reuse `production_preflight_run_id` for request identity (SG-01), existing provider/profile fields where contract-compatible (SG-03), native reports for provider findings (SG-04), and `production_evaluation.evidence_reference` for selected-run linkage (SG-05). Keep `production_finding` for Family Book interpretations. |
| R03 | Retain reports in controlled project storage with managed references and SHA-256 verification. | Keep `report_reference` and `report_checksum`; design immutable writes, integrity checks, recovery across filesystem/SQLite, and audited disposal. |
| R04 | Distinguish the requested `PREFLIGHT_PROFILE_REFERENCE` from the profile name reported by Acrobat. | Preserve reported provider, profile name, and version when available; disclose known name mismatches. No profile-definition fingerprint or cryptographic proof of historical profile execution is required for manual import. Historical identity remains unchanged. |
| R05 | Native provider observations are evidence, not Family Book findings. | Preserve raw reports, normalized provider findings, provenance, unmapped findings, and separate versioned compliance interpretations. Unreliable interpretation cannot produce `PASS`. |
| R06 | Evidence is explicitly selected, never implicitly latest-wins. | For manual Acrobat imports, eligibility uses validated report integrity, registered artifact identity, operator attestation, and declared profile information. Selection does not prove Acrobat examined those bytes or itself grant compliance `PASS`; bind selected run to evaluation. |
| R07 | Execution, compliance evaluation, and final production authorization are separate. | Approval requires all applicable validated checks, exact artifact/evaluation evidence binding, and human authorization where policy requires; later activity never rewrites historical approvals. |

### Repository compatibility observations

The reviewed repository snapshot (`familybook-src(20261018-111702).zip`) contains `resources/database/schema.sql` with `production_preflight_run` and persisted statuses `PENDING`, `RUNNING`, `COMPLETED`, `FAILED`, but **not yet** `UNSUPPORTED`. The table already includes `production_artifact_id`, `preflight_provider`, `preflight_version`, `preflight_profile_reference`, `preflight_result`, `report_reference`, and `report_checksum`. `production_finding` references `production_evaluation`, not a preflight execution. These are verified **current-schema facts**, not claims that the proposed extensions already exist.

The schema currently constrains `preflight_result` to `PASS`, `FAIL`, `NOT_EVALUATED`. This field must be reconciled with the approved separation between provider-reported outcome and Family Book's authoritative compliance result before migration. Do **not** assume that renaming the field or reusing it as an approval decision is already authorized.

## 4. Logical evidence contract (conceptual, not physical schema)

**Execution Request:** service action creating a persisted `PENDING` record; durable request ID; registered artifact reference; expected artifact digest; requested provider/profile; requested time; requester; current lifecycle status; operational timeout and recovery metadata.

**Finalized Execution Record:** execution ID and originating request ID; registered artifact ID and digest; operator-attested association for manual imports; reported provider identity/version and profile name if available; start/end timestamps; terminal execution status; reason and diagnostics; report references/digests; finalization timestamp.

**Native Evidence Report:** managed storage reference; report format; SHA-256 digest; originating execution ID; collection/validation metadata; original report bytes retained unchanged.

**Structured Finding:** execution/report provenance; provider rule identifier; original severity and message; observed value; page/object context if supplied; extraction version and optional normalized interpretation. Unknown provider fields should be preserved when practical without claiming a universal schema.

**Evidence Selection:** explicit selected execution/report set; policy identity; artifact/profile eligibility checks; validation time and outcome; rationale. A selection is not itself a compliance pass.

**Compliance Evaluation:** requirements assessed; evidence selection reference; individual rule outcomes; aggregate `PASS` / `FAIL` / `NOT_EVALUATED`; evaluation provenance. Distinct from execution status.

**Approval Record:** artifact identity and digest; referenced compliance evaluation and evidence; approver and authorization basis where required; decision/time; retained independently of execution history.

**Disposal Audit:** disposed evidence identity/digest; reason; policy; authorized actor; time; affected verification status. This record remains after evidence disposal.

Field names, identifiers, SQL tables, foreign keys, storage layout, and API signatures are **not approved by this draft** and require alignment with the existing repository schema and subsystem specifications.

## 5. State and outcome invariants

```text
PENDING -> RUNNING -> COMPLETED
                   -> FAILED (including classification UNSUPPORTED)
```

- No terminal-to-terminal mutation; retry means a new request.
- `COMPLETED` means provider execution and required evidence finalization completed, **not** that the PDF passed.
- `FAILED` describes inability to complete the preflight execution reliably, **not** a PDF compliance failure.
- `UNSUPPORTED` means the requested operation/provider capability cannot be performed, **not** PDF noncompliance.
- Compliance `FAIL` requires valid evaluated evidence of unmet requirements; absence of sufficient valid evidence yields `NOT_EVALUATED`, not `PASS`.
- The final approval decision remains separate, even where compliance is `PASS`.

## 6. Evidence validation and selection sequence

1. Resolve a registered Production Artifact and its recorded SHA-256.
2. Verify the managed PDF against the registered digest when preparing evidence for use. In a manual Acrobat workflow, record operator attestation; do not claim Family Book verified the PDF before Acrobat executed.
3. Resolve the requested provider/profile where applicable; for manual import, preserve the reported profile name and disclose any known mismatch.
4. Create or retrieve the idempotent request; start only if not already executing/finalized.
5. Execute within the approved isolated environment and time/resource limits.
6. Collect native reports, diagnostics, actual profile identity, and provider metadata.
7. Validate the retained report and registered artifact digest, record the operator-attested association for manual imports, and preserve original reports and derived findings.
8. Finalize an immutable execution record with its terminal status, ensuring evidence/database consistency.
9. Independently apply the explicit evidence-selection policy to eligible finalized executions.
10. Evaluate Family Book requirements and produce a separate compliance outcome.
11. Apply final production approval policy, including human decision if required.

This sequence describes logical responsibilities, not a mandated service class structure.

## 7. Acceptance verification requirements

Permanent verifiers under `verification/` SHOULD establish at minimum:

| ID | Verification scenario | Expected result |
|---|---|---|
| AV-01 | Same manual submission identifier submitted twice | One imported run; no duplicate registration |
| AV-02 | Intentional re-import of the same report using a new submission identifier | New historical run and separate evidence; original unchanged |
| AV-03 | Managed PDF bytes differ from the registered digest | Reject the mismatched managed artifact for evidence use; do not claim historical Acrobat execution identity |
| AV-04 | Reported Acrobat profile name conflicts with required profile reference | Mismatch disclosed; no silent qualification or claim of cryptographic profile proof |
| AV-05 | Valid completed run with rule violation | Execution `COMPLETED`, compliance `FAIL` |
| AV-06 | Manual import fails during persistence | No false successful completion; retained evidence and diagnostics available for reconciliation |
| AV-07 | Server restart with incomplete manual import | Never assumed `COMPLETED`; recoverable record/evidence |
| AV-08 | Native report missing/corrupt or digest mismatched | No authoritative `PASS` |
| AV-09 | Multiple eligible reports/executions | Explicit selection; never implicit latest-wins |
| AV-10 | Concurrent manual imports | No cross-run evidence overwrite or false completion |
| AV-11 | Persistence failure during finalization | No falsely authoritative completed record; recoverable evidence |
| AV-12 | Evidence disposal attempted under active approval | Denied |
| AV-13 | Authorized disposal | Immutable audit and loss-of-verifiability indication |
| AV-14 | Preflight `PASS` but other approval gate missing | No automatic final production approval |
| AV-15 | Malformed provider output or unsafe input | Rejected/contained without privileged execution |

## 8. Dependencies and interfaces to confirm against repository

Before translating this contract into implementation specifications, inspect current versions of the following in the repository:

- Registered Production Artifact model, persistence, and checksum verification mechanisms.
- Production Profile catalog and `PREFLIGHT_PROFILE_REFERENCE` definition.
- Existing internal production compliance evaluation, findings, and approval interfaces.
- Persistence/Operations contracts and project storage conventions.
- FB-10300 production-readiness roadmap and relevant FB-10100/FB-10000 design constraints.

Do not infer new database tables or change existing subsystem boundaries without this review.

## 9. Open implementation questions (not additional approved decisions)

1. Which external preflight provider and report format should be the first adapter?
2. How is request idempotency persisted across crashes, and how are concurrent workers coordinated?
3. What constitutes an atomic or recoverable finalization across SQLite and filesystem storage?
4. Which existing service owns evidence selection, and how is its policy versioned?
5. How should the UI display operator-attested artifact association and any known profile-name mismatch without implying cryptographic proof?
6. What are the concrete storage, retention, authorization, and disposal mechanisms?
7. How will operator-visible history distinguish historical results from currently verifiable evidence?

These are deliberately unresolved pending source inspection and design review.

## 10. Decision traceability

| Decision | Subject | Primary requirements |
|---|---|---|
| DD-01 | Immutable execution history | EP-001–002 |
| DD-02 | Execution vs compliance outcomes | EP-003–004 |
| DD-03 | Exact PDF identity | EP-010–011, EP-014 |
| DD-04 | Profile identity | EP-012–014 |
| DD-05 | Structured findings | EP-016–017, EP-022 |
| DD-06 | Evidence selection | EP-020–021 |
| DD-07 | Provider independence | EP-024–025 |
| DD-08 | Failure/unsupported evidence | EP-019 |
| DD-09 | Native report preservation | EP-015, EP-017–018 |
| DD-10 | Separation from final approval | EP-022–023 |
| DD-11 | Request lifecycle | EP-002–003 |
| DD-12 | Idempotency and concurrency | EP-005–007 |
| DD-13 | Timeouts and recovery | EP-008–009, EP-019 |
| DD-14 | Security isolation | EP-026–029 |
| DD-15 | Storage and persistence boundaries | EP-030–034 |
| DD-16 | Retention and disposal | EP-034–039 |

## 11. Review and next gate

**Approved:** Design Decisions DD-01 through DD-16 and Architecture Review Decisions R01 through R07, as captured in this specification.  
**Draft:** Requirement wording, logical evidence fields, verification scenarios, and unresolved implementation questions.  
**Not yet authorized by this specification:** Schema migrations or provider-adapter choice. C03-B create-run implementation has separately been committed on the development branch; other operations remain pending.

**Next gate:** Verify field-level persistence contracts and implement/verify remaining C03 operations without presuming schema changes; resolve provider-adapter questions separately.

## 12. Architecture review traceability and outstanding design obligations

| Review | Relevant baseline requirements | Detailed-design obligation |
|---|---|---|
| R01 | EP-003–004, EP-019 | Keep four existing statuses; verify structured `UNSUPPORTED` failure diagnostics, terminal transitions and crash recovery (SG-02, C01–C02). |
| R02 | EP-001–007, EP-010–017, EP-022 | Reuse existing run ID and evidence-reference field; preserve original provider reports and normalize findings at service boundary (SG-01, SG-04–SG-05). |
| R03 | EP-015, EP-018, EP-030–039 | Specify managed paths, atomic report publication, verification, disposal audit, and recovery. |
| R04 | EP-012–014, EP-021 | Define reported profile-name handling, known-mismatch disclosure, and operator-attested association for manual import; no profile fingerprint requirement. |
| R05 | EP-016–019, EP-022 | Define provider finding normalization, provenance, unmapped rule handling, and reevaluation. |
| R06 | EP-018, EP-020–021 | Define eligibility and explicit selection policy, and bind selected run to evaluation. |
| R07 | EP-004, EP-022–023, EP-034–038 | Define approval gate and immutable authorization/evidence links. |

**Acceptance status:** Individual decisions are approved; this consolidated document remains subject to final acceptance. Implementation checkpoint: commit `1ae221b` on `fb-m05-external-preflight` added create-run contracts, operations, persistence, and permanent verification; the GEDCOM import regression passed. No schema migration was made.


## 13. Subsequent schema-gap decisions (SG-01–SG-06) — controlling resolutions

These later approved resolutions **supersede conflicting implementation suggestions in R01–R07**. The earlier review decisions remain as architectural intent and history, not instructions to add database structures.

| Decision | Approved resolution | Remaining verification |
|---|---|---|
| SG-01 | Reuse `production_preflight_run_id` as request and historical execution identity; use atomic state claims for idempotency. | Verify concurrency/atomic claims in C03-C. |
| SG-02 | Persist only `PENDING`, `RUNNING`, `COMPLETED`, `FAILED`; represent unsupported as `FAILED` with structured classification `UNSUPPORTED`, result `NOT_EVALUATED`. | Verify diagnostic persistence contract. |
| SG-03 | Reuse existing provider, version, and profile-reference fields where semantically compatible; retain supplementary identity evidence with reports/metadata. | Verify exact resolved profile identity and matching. |
| SG-04 | Preserve native provider observations in the original immutable report; derive normalized observations in services. Keep `production_finding` for Family Book evaluations. | Verify extraction, provenance, and unmapped observations. |
| SG-05 | Reuse `production_evaluation.evidence_reference` to identify the selected preflight run using a controlled, validated format. | Specify and test reference format and resolution. |
| SG-06 | Enforce evidence integrity and retention through Production services and managed project storage; no new table without a proven auditability gap. | Verify disposal authorization and audit mechanism. |

**Schema policy:** No schema change is approved by SG-01–SG-06. A future change requires evidence of an unmet requirement and a separate explicit review.

## 14. Contract resolutions and persistence operations (C01–C03)

**C01 — Structured failure diagnostics.** Preserve failure classification (including `UNSUPPORTED`, `TIMEOUT`, `PROVIDER_ERROR`), reason, provider and run identity, timestamp, and available technical details in controlled diagnostic evidence.

**C02 — Diagnostic evidence persistence.** A `FAILED` run may reference a checksummed diagnostic file using the existing report-reference mechanism, distinctly classified from a successful native preflight report. The reviewed SQLite constraint requires a report reference/checksum for `COMPLETED`, but permits them for `FAILED`. A failed run's preflight result remains `NOT_EVALUATED`.

**C03-A — Atomic transitions.** Require an expected-state match; permitted transitions are `PENDING → RUNNING` and `RUNNING → COMPLETED / FAILED`. Reject conflicts and terminal-state updates; retries create new records.

**C03-B — CreatePreflightRunRequest.** Register an existing artifact's new `PENDING` execution, default `preflight_result` to `NOT_EVALUATED`, accept provider/profile metadata where permitted, and return the assigned run ID. Do not invoke the provider or evaluate compliance. **Implementation committed:** `1ae221b` on `fb-m05-external-preflight`; permanent verifier `verification/verify_m05_01_create_preflight_run.py` passed all four reported checks. `Persistence.connect()` now enables SQLite foreign-key enforcement; the reported `verify_project_import.py` regression passed.

**C03-C — TransitionPreflightRunRequest.** Expected/current status, new status, run ID, result, optional report reference/checksum, and execution timestamp are validated against schema constraints. `RUNNING` requires provider and execution timestamp; `COMPLETED` requires report reference/checksum; `FAILED` must be `NOT_EVALUATED`. Detailed field-level and service verification remain required.

**C03-D — ListArtifactPreflightRunsRequest.** Read-only, deterministic run history by artifact ID; empty collection for an existing artifact without runs; reject unknown artifact ID. Retrieval alone does not authorize evidence or determine compliance.

## 15. Explicit corrections to earlier architecture review text

- **R01 / EP-003 / lifecycle diagrams:** No persisted `UNSUPPORTED` state and no database status migration; `UNSUPPORTED` is a failure classification.
- **R02:** No second request-ID column is assumed; no new provider-findings table or evaluation foreign-key column is authorized by default.
- **R04:** Failure to resolve a required profile is `FAILED` with diagnostic classification `UNSUPPORTED`, not a fifth execution state.
- **R05:** Service-derived normalized observations are traceable to retained native reports; persistence of normalized observations is not presumed.
- **R06:** Reuse `evidence_reference` subject to explicit format and integrity checks.
- **R03 / retention:** Immutability, disposal, and auditability are service-level obligations unless a verified gap demands otherwise.

## 16. Documentation and implementation checkpoint

The canonical repository destination for this revised specification is:

`Docs/FB-M05-01-External-Preflight-Requirements-and-Evidence-Contract.md`

The duplicate downloaded consolidated filename should be removed **only after** the revised canonical file has been reviewed and safely saved. This specification is a document revision, not a database migration. The pending implementation work is C03-C and C03-D with permanent verifiers, followed by provider lifecycle services.


## 16. M05 schema exception and design reconciliation (2026-10-19)

**Scope:** This subsequent, narrowly scoped design amendment records the rationale for the already implemented `production_preflight_finding` table. It does not retroactively change the original SG-01–SG-06 decisions or authorize additional schema changes.

### 16.1 Requirement and auditability gap

EP-030 requires structured findings in SQLite, while R05 and SG-04 require native provider observations to remain distinguishable from Family Book interpretations. The original retained PDF report remains the evidence of record. Reliance on re-parsing that report for every historical findings display would make structured retrieval dependent on provider report layout and parser revisions. A run-linked, ordered, derived finding record addresses this retrieval and traceability gap.

### 16.2 Exception to SG-06 and clarification of SG-04

For M05, the separately reviewed exception is **limited to** `production_preflight_finding`, with the following fields: `production_preflight_finding_id`, `production_preflight_run_id`, `finding_order`, `severity`, `original_message`, and `affected_pages`. The run foreign key and unique `(production_preflight_run_id, finding_order)` constraint preserve association and ordering. This exception does **not** authorize a general provider-specific schema, an additional preflight execution state, or changes to `production_finding`.

SG-04 continues to govern evidence authority: the retained original provider report, its checksum, and its association with a registered artifact remain distinct from the service-derived rows. Parsed findings may be displayed and queried, but cannot independently prove PDF identity, preflight eligibility, production compliance, or approval. Unknown or unreliable provider report formats must not silently yield `PASS`.

### 16.3 Implementation and verification traceability

- `6c96a1c` — FB-M05-02B2A, provider-neutral finding schema; `verification/verify_m05_02_preflight_finding_schema.py`.
- `10c3639` — FB-M05-02B2B1, fresh/legacy project schema compatibility; `verification/verify_m05_02_project_schema_compatibility.py`.
- `b2ec48f` — FB-M05-02B2B2, finding persistence operations; `verification/verify_m05_02_preflight_finding_persistence.py`.
- `c34174b` — FB-M05-02B3A, Acrobat import orchestration; `verification/verify_m05_02_acrobat_import_service.py`.
- `c7f73c9` — FB-M05-02B3B, dashboard import and findings presentation; `verification/verify_m05_02_acrobat_dashboard_upload.py` and `verification/verify_m05_02_acrobat_failed_dashboard.py`.

The cited verification scripts have been reported passing during development, including the isolated failed-report dashboard test with five findings. This evidence supports the exception but **does not** establish that all EP-001–EP-039 requirements are satisfied. Existing database upgrades, identity binding, eligibility/selection, retention/disposal and remaining M05 acceptance obligations require separate review.

### 16.4 Review disposition

This amendment documents the explicitly discussed M05 schema exception for review and repository approval. Earlier sections remain intact as the historical baseline; where they say no findings table was *authorized by default*, this section records the subsequent exception rather than deleting that restriction.
