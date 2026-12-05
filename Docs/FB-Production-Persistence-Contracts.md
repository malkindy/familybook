# Family Book — Production Persistence Contracts

**Milestone:** M01 — Production Persistence Contracts  
**Status:** Consolidated specification candidate — M01-01 through M01-15 approved; repository commit pending  
**Date:** 2026-10-09  
**Proposed repository path:** `Docs/FB-Production-Persistence-Contracts.md`  
**Implementation branch:** `fb-production-persistence-contracts`

## 1. Purpose and authority

Define implementation-ready boundaries between the Production subsystem, the existing Database subsystem, and the Family Book web application for controlled Production Artifact evidence.

This document is an **M01 contract draft**, not a replacement for FB-1000, FB-1100, FB-10000, FB-10100, or FB-10300. The approved decisions M01-01 through M01-07 are binding planning inputs. The proposed class and operation names below are **subject to implementation review**.

M01 defines contracts; M02 and later milestones implement them. M01 does not introduce production evidence records or change the SQLite schema.

## 2. Existing implementation baseline

The uploaded repository snapshot contains:

- `src/familybook/db/contracts.py`: `PersistenceRequest`, `OperationResult`, and request/result classes for existing features.
- `src/familybook/db/operations.py`: `Operations.execute()` and transaction coordination methods.
- `src/familybook/db/persistence.py`: request dispatch, SQL handlers, and `begin_transaction`, `commit_transaction`, `rollback_transaction`.
- `resources/database/schema.sql`: `production_artifact`, `production_evaluation`, `production_finding`, `production_preflight_run`, `production_authorization`, and `production_artifact_event`.
- Existing Production Profile persistence, PDF inspection, and compliance capabilities.

The inspected `Persistence.execute()` has no handlers for the six production evidence tables. This is an implementation gap, not a reason to add a second database access layer.

**Integration issues to verify before M02:** The inspected `persistence.py` defines `_execute_create_publication()` twice; the later definition takes precedence. Several existing handlers commit directly, while `Operations` also exposes coordinated transactions. `db/exceptions.py` defines `DatabaseSubsystemError` twice. These are observations requiring targeted review, not authorized refactoring under M01.

## 3. Approved architectural decisions

| ID | Decision | Approved rule |
|---|---|---|
| M01-01 | Ownership | Production owns semantics; Database owns persistence and transactions; Web uses Production services. |
| M01-02 | Contract groups | Artifact, Evaluation, Preflight, Authorization, Lifecycle, and read-only Evidence Retrieval. |
| M01-03 | Registration | Registration is explicit and separate from PDF generation; each separately retained artifact gets a new identity. |
| M01-04 | Immutability | Retained historical evidence is not overwritten; controlled preflight transitions are allowed before completion. |
| M01-05 | Atomicity | Logical multi-record operations commit completely or roll back; filesystem recovery is separate. |
| M01-06 | Requests/results | Explicit, typed requests and responses compatible with existing Database conventions. |
| M01-07 | Retrieval | Retrieve complete evidence history without equating evidence retrieval with readiness determination. |

### 3.1 Approved detailed decisions

| ID | Approved decision | Contract consequence |
|---|---|---|
| M01-08 | Transaction Ownership | Production defines operations; `Operations` coordinates commit/rollback; `Persistence` executes SQL without committing coordinated operations. |
| M01-09 | PDF Retention and Failure Recovery | Stage/retain files before registration, reconcile failed registration, never delete files belonging to registered artifacts. |
| M01-10 | Preflight Execution State Transitions | `PENDING → RUNNING → COMPLETED/FAILED`; terminal states immutable, retry creates a new run, interrupted runs recover as `FAILED` with reason. |
| M01-11 | Evaluation Records with No Findings | A completed evaluation may have zero findings; incomplete execution is not a successful zero-finding evaluation. |
| M01-12 | Evidence Retrieval Consistency and Ordering | Consistent read snapshot; deterministic chronological ordering with persistent-ID tie-breakers; explicit not-found. |
| M01-13 | Authorization Identity and Accountability | Trusted authenticated actor, role at decision time, project-scoped authority, evidence linkage, append-only decisions. |
| M01-14 | Persistence Errors and Failure Reporting | Distinguish invalid request, not found, conflict, integrity, transaction, and storage failures; safe UI messages and diagnostic logs. |
| M01-15 | Milestone Acceptance Criteria | Contract completeness, schema consistency, transaction and recovery precision, reviewed specification, and Git commit required. |

## 4. Architectural boundary

```text
Family Book Web Production Workspace
    -> Production application/service layer (semantics and authorization)
        -> Existing Database Operations / Persistence contracts
            -> SQLite schema and transaction management
```

The Publisher generates PDFs. Production validates a deliberately retained PDF and requests registration. The Database subsystem stores and retrieves records. The Web layer must not issue direct SQL for evidence or compute authoritative readiness.

No second Production-owned SQLite connection or repository is introduced.

## 5. Contract-wide invariants

1. Production must validate business/workflow semantics before submitting persistence requests.
2. SQLite must enforce structural constraints defined in FB-1000 and FB-1100.
3. Registration and evidence writes must use the currently open Family Book project database.
4. Every evidence record must reference its exact persistent parent identity.
5. Historical records must not be rewritten to reflect new profiles, themes, renderings, evaluations, or decisions.
6. Readiness is derived by Production; it is not a mutable artifact field.
7. The Database layer returns persisted facts, not readiness judgments.
8. Each write operation has a defined transaction boundary and predictable failure outcome.
9. Retries must not silently transform a failed operation into an overwrite of historical evidence.
10. Project databases and existing records must be preserved; M01 requires no migration.

## 6. Logical contract catalog

Names below are **proposals**, not established Python APIs.

| Group | Proposed commands | Proposed queries |
|---|---|---|
| Artifact | `RegisterArtifactRequest` | `GetArtifactRequest`, `ListArtifactsRequest` |
| Evaluation | `RecordEvaluationWithFindingsRequest` | `ListArtifactEvaluationsRequest`, `GetEvaluationFindingsRequest` |
| Preflight | `CreatePreflightRunRequest`, `TransitionPreflightRunRequest` | `ListArtifactPreflightRunsRequest` |
| Authorization | `RecordAuthorizationRequest` | `ListArtifactAuthorizationsRequest` |
| Lifecycle | `RecordArtifactEventRequest` | `ListArtifactEventsRequest` |
| Evidence Retrieval | None (read-only) | `GetArtifactEvidenceRequest` |

A query that finds no matching record should have a documented empty/not-found result; it must not fabricate a production state.

## 7. Artifact registration (M02 implementation target)

### 7.1 Required request payload

The registration request must map to the existing `production_artifact` columns:

| Field | Contract type / condition |
|---|---|
| `publication_id` | Existing persistent Publication ID (`int`) |
| `artifact_type` | `PDF` |
| `artifact_purpose` | `PREVIEW`, `DEVELOPMENT`, or `FINAL` |
| `file_reference` | Stable reference to deliberately retained PDF bytes |
| `filename` | Nonempty filename |
| `checksum` | SHA-256 hex digest of exact retained PDF bytes |
| `file_size_bytes` | Positive integer |
| `generated_at` | Timestamp in approved project representation |
| `renderer_name`, `renderer_version` | Recorded renderer identity |
| `generation_state_version` | Positive integer |
| `generation_state` | Immutable serialized generation snapshot |

The Database response should include the assigned `production_artifact_id` and a success/failure result consistent with `OperationResult`. It must not imply that registration means `READY`.

### 7.2 Registration rules

- Registration is never triggered merely by rendering.
- Production verifies file identity, checksum, size, provenance, and snapshot semantics.
- Each separately retained generation receives a **new row**, including when content hashes happen to match.
- A failed SQL registration creates no artifact row.
- A failure in filesystem retention requires an explicit cleanup/reconciliation policy; SQLite cannot roll back filesystem changes.
- M02 must define the exact point at which bytes are considered retained and how a crash between retention and database registration is recovered.

## 8. Evaluation and findings (M03 target)

`RecordEvaluationWithFindingsRequest` is one logical transaction: insert one `production_evaluation` and its complete set of `production_finding` rows. A failure in any finding rolls back the evaluation and all its findings.

Re-evaluation creates a new evaluation and new findings. Existing completed evaluations/findings are never updated to describe later checks. The application validates result/severity/blocking meaning and evidence provenance; SQLite validates its enumerations, domains, and foreign keys.

A completed evaluation with zero findings is valid; the evaluation record itself retains the outcome and provenance. An incomplete/failed inspection must not be recorded as a successful zero-finding evaluation. The `evaluation_result` must use the schema values `PASS`, `FAIL`, or `NOT_EVALUATED`.

## 9. External preflight (M05 target)

A preflight run is tied to one exact `production_artifact_id`. Allowed persisted execution states in the current schema are `PENDING`, `RUNNING`, `COMPLETED`, and `FAILED`.

The Production service controls legal transitions and ensures that completed execution evidence is immutable. Completed runs retain report reference and checksum; later attempts create new run records. Each permitted state transition is one atomic database operation.

The approved transition matrix is `PENDING → RUNNING → COMPLETED` or `PENDING → RUNNING → FAILED`. `COMPLETED` and `FAILED` are terminal; a retry creates a new `PENDING` run. An interrupted `RUNNING` execution may be closed as `FAILED` by a controlled recovery process. The recovery reason must be recorded through an approved evidence/report reference mechanism without silently changing the schema. `COMPLETED` means the tool finished, not necessarily that it passed. The SQLite `CHECK` constraints alone do not enforce transitions.

## 10. Authorization (M06 target)

`RecordAuthorizationRequest` appends one human decision (`APPROVAL`, `REJECTION`, `REVOCATION`, `WARNING_ACCEPTANCE`) with actor, role, time, reason, and applicable evidence references.

Revocation references the prior authorization. Warning acceptance references either the internal finding or the external preflight evidence as permitted by the existing schema. The Production layer verifies that references are semantically associated with the same artifact and that decisions satisfy governing policy. Actor identity must originate from trusted application authentication; the actor role is recorded as of decision time and authority must be project-scoped. M01 does not presume an existing authentication mechanism or authorize building a new one. An approval cannot override a mandatory blocking technical failure.

Previously recorded decisions are not edited or deleted to change the effective authorization state.

## 11. Artifact lifecycle (M08 target)

`RecordArtifactEventRequest` appends an event with a fixed artifact identity and checksum. The schema permits `SELECT_CURRENT_MASTER`, `SUPERSEDE`, `ARCHIVE`, and `DELIVER`.

The Production layer validates event ordering, related artifact identity, applicable readiness evidence, and delivery authorization. `DELIVER` must include its delivery and readiness-evidence references as required by the schema.

Lifecycle state is derived from recorded events; historical events are not overwritten.

## 12. Evidence retrieval (supports M02–M09)

`GetArtifactEvidenceRequest` returns a read-only aggregation for a single artifact:

- Artifact metadata and generation snapshot.
- All evaluations and their associated findings.
- All preflight runs and report references.
- All authorizations and supporting evidence references.
- All lifecycle events.

The result must retain database identities and timestamps, and preserve distinguishable historical records. Each collection is returned in chronological order by its persisted timestamp, then its persistent ID as a tie-breaker. Retrieval uses a consistent read snapshot; a nonexistent artifact returns an explicit not-found outcome, not an empty history.

The Database subsystem supplies facts. A separate Production readiness service selects authoritative evidence and determines `READY`, `NOT_READY`, or `NOT_EVALUATED` according to the governing readiness design.

## 13. Transactions and failures

| Logical operation | Database transaction |
|---|---|
| Register artifact | Single insert, atomic |
| Record evaluation + findings | One transaction for all rows |
| Create or transition preflight | One transaction per permitted transition |
| Record authorization | Atomic insertion and evidence references |
| Record lifecycle event | Atomic insertion and any required related database changes |
| Retrieve evidence | Consistent read of the relevant historical records |

The implementation must use the existing `Operations`/`Persistence` transaction conventions, with a **single clear owner of commit/rollback per logical operation**. Existing direct commits in some handlers must be reviewed before multi-record handlers are introduced.

Error categories to distinguish at the service boundary: `INVALID_REQUEST`, `NOT_FOUND`, `CONFLICT`, `INTEGRITY_ERROR`, `TRANSACTION_FAILED`, and `STORAGE_ERROR`. Semantic Production rejection is separate from persistence failure. Diagnostic logs may preserve internal detail, but dashboard messages must not expose SQL or sensitive filesystem paths. The concrete exception/result types must be reconciled with the current `OperationResult` and `db/exceptions.py` hierarchy before code is written.

## 14. Immutability enforcement boundary

Per FB-1100, SQLite enforces structural rules while Production enforces production semantics. M01-04 requires the application to prevent unauthorized updates/deletions of retained historical evidence.

The current schema's `ON DELETE RESTRICT` relationships protect referenced parents, **not every unreferenced historical row against deletion**, and do not inherently prohibit updates. Therefore the Production service and its write interface must expose only permitted operations; all write paths must be reviewed. A separate decision would be required to add database triggers or other database-level immutable-row enforcement.

Controlled preflight state progression is the documented exception to a general append-only approach; completed run evidence remains immutable.

## 15. Web dashboard delivery

The dashboard is implemented **incrementally** through the roadmap:

- M02: artifact list and detail.
- M03: evaluation history and findings.
- M04: compliance checks/results.
- M05: preflight history.
- M06: human decision controls.
- M07: derived readiness and reasons.
- M08: lifecycle actions and history.
- M09: integrated Production workspace.
- M10: end-to-end web acceptance.

Web routes must call Production services and must not bypass the persistence contract.

## 16. M01 verification and acceptance criteria

M01 can be considered complete when all M01-15 approved acceptance criteria are satisfied:

1. Every logical contract has an agreed owner, purpose, inputs, outputs, and failure behavior.
2. Every proposed request/result maps to existing schema fields and existing Database conventions.
3. Transaction ownership and rollback behavior are unambiguous.
4. Immutability and controlled preflight transitions are documented without contradictory write paths.
5. Evidence retrieval does not independently determine readiness.
6. Dashboard integration responsibilities are identified.
7. The open detailed-design points in this document are resolved or explicitly assigned to the implementing milestone.
8. The final specification is reviewed, approved, and committed on `fb-production-persistence-contracts`; a local draft does not satisfy this criterion.

No M01 coding or schema change is required merely to produce this specification.

## 17. Open items for detailed review

1. Confirm exact `PersistenceRequest`/`OperationResult` subclasses and field types before finalizing signatures.
2. Resolve transaction coordination where existing SQL handlers call `commit()` directly.
3. Define PDF byte retention/crash recovery and reconciliation between filesystem and SQLite.
4. Implement and verify the approved preflight state-transition matrix and retry rules in M05.
5. Implement and verify the approved zero-findings policy in M03.
6. Implement and verify the approved deterministic ordering and consistent snapshot semantics.
7. Identify the actual trusted actor identity and project-scoped authorization mechanism before M06 implementation.
8. Investigate duplicate `_execute_create_publication()` and duplicated `DatabaseSubsystemError` definition as separate maintenance findings; do not silently modify them in M01.

## 18. Source baseline

Reviewed against the user-provided repository snapshot `familybook-src(20261009-150147).zip`, especially:

- `resources/database/schema.sql`
- `src/familybook/db/contracts.py`
- `src/familybook/db/operations.py`
- `src/familybook/db/persistence.py`
- `src/familybook/db/exceptions.py`
- `Docs/FB-1000–Physical-Database-Schema.md`
- `Docs/FB-1100-SQLite-DDL-Implementation-Standard.md`
- `Docs/FB-10000-Production-Subsystem-Architecture.md`
- `Docs/FB-10100-Production-Compliance-Design.md`
- `Docs/FB-10300-Production-Readiness-Consolidated-Design-Record.md`

**Review status:** All M01-01–M01-15 decisions incorporated. Exact code signatures, transaction implementation reconciliation, and selected milestone-specific implementation details remain for code-level review. This document has not been committed to the user repository.
