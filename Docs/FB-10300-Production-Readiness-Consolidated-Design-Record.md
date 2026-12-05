# FB-10300 --- Production Readiness Consolidated Design Record

**Status:** Stage 1 --- Consolidated Design Record\
**Purpose:** Capture the Production-readiness conclusions, architectural
decisions, implementation findings, and agreed future direction before
amendment of the authoritative Family Book specifications.\
**Project:** Family Book\
**Date:** 2026-10-05

------------------------------------------------------------------------

# 1. Purpose

This document consolidates the Production-readiness analysis performed
after implementation of the current Family Book Publication and
Production capabilities.

It is intentionally a **Stage 1 design record**.

It does **not** yet amend or supersede the existing authoritative
specifications. Its purpose is to establish one coherent baseline of
what has been inspected, what has been agreed, what is already
implemented, what remains incomplete, and what changes must subsequently
be propagated into the individual Family Book documents.

Stage 2 will use this document as the controlled basis for reviewing and
amending the applicable specifications, including FB-0900, FB-1000,
FB-1100, FB-10000, and FB-10100.

------------------------------------------------------------------------

# 2. Production Objective

The Production subsystem shall ultimately allow Family Book to generate
a PDF that can be submitted to a professional printing press with **no,
or only unavoidable administrative, prepress observations**.

The intended final artifact is a press-ready PDF/X-4 file satisfying:

1.  PDF/X-4 requirements.
2.  Family Book intrinsic Production-safety requirements.
3.  The selected printing press's Production requirements.
4.  Any required printer-specific or independent preflight.
5.  Any required human visual approval.

PDF/X-4 conformance is necessary but is not, by itself, sufficient to
establish press readiness.

A printing press may additionally impose requirements concerning bleed,
page geometry, output intent, ICC profile, total ink coverage, image
resolution, minimum line widths, printer marks, overprint, font
embedding, and other production characteristics.

------------------------------------------------------------------------

# 3. Target Production Lifecycle

The intended Production lifecycle is:

```text
Publication
    |
    v
Production Profile
    |
    v
Publisher + Theme
    |
    v
Prince Renderer
    |
    v
Candidate PDF/X-4
    |
    v
Register Controlled Production Artifact
    + immutable SHA-256 identity
    |
    v
Family Book PDF Artifact Inspection
    |
    v
Family Book Production Compliance
    |
    v
External / Printer-Specific Preflight
    |   (when required)
    v
Human Visual Approval
    |   (when required)
    v
Derived Production Readiness
    |
    v
READY FOR PRESS
    |
    v
Printing Press
```

The lifecycle deliberately separates generation, artifact registration, inspection, compliance evaluation, external preflight, human approval, and readiness determination.

A generated candidate becomes a controlled Production Artifact before Production evidence is attached to it. The artifact is identified by an immutable cryptographic checksum so that all subsequent findings, preflight results, approvals, and readiness decisions refer to the exact PDF bytes that were evaluated.

Registration as a controlled Production Artifact does **not** mean that the artifact is ready for press. Press readiness is a derived state reached only after all applicable technical requirements, required external preflight, and required human approval have been satisfied.

------------------------------------------------------------------------

# 4. Existing Production Implementation

The current implementation is more advanced than an earlier high-level
gap assessment suggested.

`PublisherService.evaluate_production_acceptance()` already provides an
automated technical-acceptance flow:

``` text
evaluate_production_acceptance()
        |
        +-- render_publication()
        |
        +-- PdfArtifactInspector.inspect()
        |
        +-- retrieve Production Profile definition
        |
        +-- ProductionComplianceChecker.check()
                |
                v
        ProductionAcceptanceResult
```

`ProductionAcceptanceResult.passed` requires successful rendering,
successful artifact inspection, and passing compliance.

Permanent verification already exists for this flow, including
real-publication verification.

The method intentionally does **not**:

-   retain the candidate as a controlled Production Artifact; or
-   perform human approval.

Therefore `ProductionAcceptanceResult` should continue to mean
**automated technical acceptance**, not complete press readiness.

------------------------------------------------------------------------

# 5. Production Profile Completeness Principle

The Production Profile shall provide a single, comprehensive,
printer-oriented declaration of all supported production requirements
that may legitimately vary between printing providers.

A person configuring a Production Profile should be able to take a
printing press specification and enter the corresponding values without
needing to understand:

-   Family Book internal subsystem boundaries;
-   renderer implementation;
-   inspector implementation;
-   compliance-checker implementation;
-   Theme internals;
-   database placement; or
-   where a requirement is evaluated.

The Production Profile describes **what the printing press requires**.

Family Book determines **how the requirement is generated, inspected, or
evaluated**.

Example:

``` text
Printer requirement:
    Minimum image resolution = 300 dpi

Production Profile:
    MINIMUM_IMAGE_DPI = 300

Family Book internally decides:
    how image DPI is inspected;
    how evidence is normalized;
    how PASS/FAIL is determined.
```

------------------------------------------------------------------------

# 6. Catalog-Owned Classification Principle

Production Profiles shall use stable Production Property Codes.

The Production Property Catalog, rather than YAML placement, owns the
authoritative metadata associated with each property, including as
applicable:

-   property group;
-   data type;
-   unit;
-   allowed values;
-   constraints;
-   semantic meaning.

Profile authors should not need to determine whether a requirement
belongs under a conceptual YAML section such as `color`, `preflight`,
`printing`, or `output`.

The stable property code is the contract.

Conceptually:

``` text
Production Profile
    property code + value
             |
             v
Production Property Catalog
    group
    type
    unit
    constraints
    meaning
```

The existing Production implementation already substantially follows
this architecture and should be preserved rather than redesigned.

------------------------------------------------------------------------

# 7. Boundary of Production Profile Completeness

"Comprehensive" does not mean that every PDF rule becomes a configurable
Production property.

Two classes of requirements must remain distinct.

## 7.1 Printer-variable requirements

These belong in the Production Profile because legitimate values may
vary between printing providers.

Examples include:

-   finished dimensions;
-   bleed;
-   printer marks;
-   ICC profile;
-   maximum total ink coverage;
-   minimum image resolution;
-   minimum line width;
-   transparency policy;
-   overprint policy;
-   font embedding policy;
-   required preflight profile;
-   human approval requirement.

## 7.2 Intrinsic Production-safety requirements

These are universal Family Book correctness rules and shall not be made
optional merely because a profile could contain a value.

Examples include:

-   PDF must not be encrypted;
-   prohibited embedded files must not be present;
-   prohibited JavaScript must not be present;
-   prohibited document actions must not be present;
-   prohibited multimedia must not be present;
-   Output Intent must exist where required by the PDF/X contract;
-   embedded ICC evidence must be valid;
-   page-box relationships must be valid.

The Production Profile answers:

> What does this printer require?

Intrinsic Production rules answer:

> What must always be true for a safe Family Book press artifact?

Both contribute to Production Readiness.

------------------------------------------------------------------------

# 8. Controlled Extensibility

It is not necessary or desirable to invent speculative Production
properties for every requirement a future printer might conceivably
request.

Instead:

> When a legitimate printer-variable requirement is encountered and
> Family Book does not yet recognize it, a stable Production Property
> definition shall be added to the Production Property Catalog before
> that requirement is represented by a Production Profile.

Unknown requirements or unknown property codes must not be silently
ignored.

The system should expose them as unsupported or unevaluated until the
catalog and applicable evaluator have been extended.

Recognition of a Production Property does not by itself establish Production compliance capability. A newly introduced printer-variable property shall not be considered fully supported until Family Book has an authoritative means to generate, observe, validate, or otherwise evaluate the requirement as appropriate to its nature. Until such evaluation capability exists, the requirement shall remain explicitly `NOT_EVALUATED` and shall prevent the affected Production Artifact from being declared `READY FOR PRESS` when that requirement is applicable.

------------------------------------------------------------------------

# 9. Production Property Audit

The current catalog contains nineteen established Production properties.

The audit reached the following conclusions.

  -----------------------------------------------------------------------
  Property                            Current Assessment
  ----------------------------------- -----------------------------------
  `PDF_STANDARD`                      Fully evaluable

  `FINISHED_WIDTH`                    Fully evaluable from TrimBox

  `FINISHED_HEIGHT`                   Fully evaluable from TrimBox

  `MIXED_ORIENTATION_ALLOWED`         Fully evaluable from page geometry

  `BLEED_TOP`                         Fully evaluable

  `BLEED_RIGHT`                       Fully evaluable

  `BLEED_BOTTOM`                      Fully evaluable

  `BLEED_LEFT`                        Fully evaluable

  `PRINTER_MARKS`                     Property exists;
                                      generation/inspection/compliance
                                      incomplete

| `ICC_PROFILE_REFERENCE` | Controlled ICC resource selection implemented; artifact identity verified through `ICC_PROFILE_CHECKSUM` |

  `ICC_PROFILE_CHECKSUM`              Fully evaluable against embedded
                                      ICC SHA-256

  `MAXIMUM_TOTAL_INK_COVERAGE`        Requirement represented; artifact
                                      evaluation missing

  `MINIMUM_IMAGE_DPI`                 Fully evaluable using effective DPI
                                      at painted size

  `MINIMUM_LINE_WIDTH`                Requirement represented;
                                      Theme/Production validation missing

  `TRANSPARENCY_POLICY`               Fully evaluable

  `OVERPRINT_POLICY`                  Detailed artifact evidence exists;
                                      policy evaluation incomplete

  `FONT_EMBEDDING_POLICY`             Fully evaluable

  `PREFLIGHT_PROFILE_REFERENCE`       Requirement represented;
                                      execution/result integration
                                      missing

  `HUMAN_APPROVAL_REQUIRED`           Requirement represented;
                                      operational approval workflow
                                      missing
  -----------------------------------------------------------------------

This matrix shall be treated as an implementation-status snapshot rather
than a replacement for normative specifications.

------------------------------------------------------------------------

# 10. PDF/X Structural Compliance

Production Readiness must include more than Production Profile
properties.

The current `ProductionComplianceChecker` already performs intrinsic PDF
structural and safety checks including checks in areas such as:

-   PDF encryption;
-   embedded files;
-   AcroForm;
-   JavaScript;
-   document actions;
-   collections;
-   multimedia;
-   transfer functions;
-   alternate images;
-   Output Intent;
-   embedded ICC profile;
-   page-box relationships.

These checks should ultimately appear in the Production Readiness
Dashboard as a distinct section such as:

**PDF/X-4 Structural Compliance**

They shall not be converted into printer-configurable profile switches
where doing so would weaken intrinsic Production safety.

------------------------------------------------------------------------

# 11. ICC Profile and Output Intent

`ICC_PROFILE_REFERENCE` and `ICC_PROFILE_CHECKSUM` have complementary
responsibilities.

`ICC_PROFILE_REFERENCE` selects the controlled ICC resource that
Production is intended to use.

`ICC_PROFILE_CHECKSUM` proves the identity of the ICC profile actually
embedded in the finished PDF.

The effective chain is:

``` text
Production Profile
        |
        v
ICC_PROFILE_REFERENCE
        |
        v
Resolve controlled ICC resource
        |
        v
Prince
        |
        v
PDF/X-4 Output Intent
        |
        v
PdfArtifactInspector
        |
        v
Actual embedded ICC SHA-256
        |
        v
ICC_PROFILE_CHECKSUM comparison
        |
        v
PASS / FAIL
```

A filename comparison is not required as the authoritative compliance
proof when the exact embedded ICC bytes can be cryptographically
identified.

------------------------------------------------------------------------

# 12. Printer Marks

`PRINTER_MARKS` is a legitimate printer-variable requirement.

The printing press may require:

-   no marks;
-   crop marks;
-   registration marks;
-   color bars; or
-   another explicitly supported configuration.

PDF/X-4 does not itself imply that printer marks must be present.

The Production Profile should therefore express the printer's
requirement rather than Family Book assuming marks are required.

The current state is:

-   property definition: implemented;
-   printer requirement representation: available;
-   renderer behavior driven by the property: incomplete;
-   finished-PDF inspection of marks: incomplete;
-   compliance evaluation: incomplete.

A future evaluator must distinguish what was required from what was
actually observed in the finished artifact.

------------------------------------------------------------------------

# 13. Maximum Total Ink Coverage

`MAXIMUM_TOTAL_INK_COVERAGE` is a genuine remaining press-readiness gap.

The requirement concerns the maximum combined CMYK ink coverage
permitted by the selected production condition.

This cannot safely be inferred merely from source CSS colors because
final output may involve:

-   ICC color conversion;
-   images;
-   transparency;
-   compositing;
-   color-managed content.

The authoritative concern is the finished production artifact.

The Production Profile already provides the correct place to state the
limit.

What remains is reliable evaluation evidence and compliance integration.

A future dashboard result should be capable of reporting, for example:

``` text
Maximum permitted: 300%
Maximum observed: 284%
Worst location: Page 127
Status: PASS
```

or a corresponding actionable failure.

The implementation method remains to be determined. It may require
specialized inspection or external preflight rather than simplistic
parsing of CMYK operands.

------------------------------------------------------------------------

# 14. Minimum Line Width

`MINIMUM_LINE_WIDTH` is currently primarily a **source-validation /
Theme-to-Production compatibility requirement** for Family
Book-generated content.

Family Book controls the relationship/routing lines it generates. Their
widths originate from controlled Theme properties.

Therefore, for current internally generated content, it is unnecessary
to reverse-engineer those same line widths from the finished PDF merely
to rediscover values Family Book already controls.

The required comparison is conceptually:

``` text
Theme / generated graphical widths
                |
                v
minimum generated width
                |
                | compare
                v
Production Profile
MINIMUM_LINE_WIDTH
                |
                v
PASS / FAIL
```

If arbitrary external vector artwork is supported in the future,
final-artifact preflight may additionally be required because Family
Book will not own the source geometry of that artwork.

------------------------------------------------------------------------

# 15. Overprint

Family Book already has substantial finished-PDF overprint inspection
capability.

`PdfArtifactInspector` can collect detailed overprint evidence including
information such as:

-   page number;
-   graphics operation/context;
-   stroking/non-stroking context;
-   overprint state;
-   overprint mode;
-   color space;
-   color components.

A permanent overprint inspection verifier already exists.

Therefore the difficult inspection foundation is substantially
implemented.

The remaining gap is primarily the mapping of normalized evidence to
printer-oriented Production policy.

The Production Profile must not require its author to understand PDF
graphics-state implementation details such as `op`, `OP`, `OPM`, or
graphics-state resource names.

Those belong inside the inspection/compliance implementation.

------------------------------------------------------------------------

# 16. White Overprint

The audit identified white overprint as an important case that deserves
clearer Production vocabulary.

White overprint is a production hazard because white commonly represents
no ink. White artwork set to overprint may disappear instead of knocking
out underlying artwork.

The current general `OVERPRINT_POLICY` may be too coarse to express this
safety-critical distinction.

The Production model shall explicitly address white-overprint policy rather than relying on a general `OVERPRINT_POLICY` where doing so would leave white-overprint safety ambiguous.

During Stage 2, the Production Property Catalog shall be reviewed to determine the appropriate controlled representation. This may be an explicit property such as:

```text
WHITE_OVERPRINT_POLICY
```

or another catalog representation that provides equivalent unambiguous printer-oriented semantics.

For example, the resulting model must be capable of expressing a requirement equivalent to:

```text
General overprint: allowed
White overprint: prohibited
```

The exact property code, type, and allowed values shall be established in the authoritative Production specifications during Stage 2.

The architectural requirement is that white-overprint behavior must be explicitly evaluable whenever applicable, while PDF graphics-state implementation details remain internal to Family Book.

------------------------------------------------------------------------

# 17. Image Resolution

Effective raster-image resolution is already substantially implemented.

The PDF artifact inspector determines image pixel dimensions and
effective DPI at actual painted size.

The compliance checker evaluates that evidence against
`MINIMUM_IMAGE_DPI`.

This is an example of the desired Production architecture:

``` text
Printer requirement
        |
        v
Production Profile
        |
        v
Finished-artifact observation
        |
        v
Compliance comparison
        |
        v
PASS / FAIL
```

Older documentation that describes effective image DPI as future or
deferred must be reviewed during Stage 2 and updated where necessary.

------------------------------------------------------------------------

# 18. External and Open-Source Inspection Strategy

Earlier Production research evaluated external/open-source PDF tooling.

The architectural conclusion was not to introduce tools merely because
they exist.

The governing principle is:

> Tool selection shall follow requirements. Requirements shall not be
> invented to justify tools.

The existing approach uses `pikepdf` as the primary Family Book
final-PDF inspection mechanism.

This has already proven useful for structural PDF inspection and
detailed evidence extraction.

Other tools considered during earlier research included structural
validators, PDF inspection/rendering tools, and standards-validation
tooling.

No single open-source tool should automatically be treated as equivalent
to a complete professional commercial prepress system.

Additional tooling should be introduced when a specific requirement is
demonstrated to be impractical or unreliable through the primary
mechanism.

Specialized areas identified during earlier work included:

-   total ink coverage;
-   overprint evaluation;
-   effective raster-image resolution;
-   future externally supplied vector artwork.

Since that earlier assessment:

-   effective image DPI has been implemented;
-   overprint evidence has been implemented;
-   overprint policy evaluation remains incomplete;
-   total ink coverage remains incomplete.

------------------------------------------------------------------------

# 19. Printer-Specific / Independent Preflight

`PREFLIGHT_PROFILE_REFERENCE` is correctly modeled as a Production
requirement/reference rather than a preflight result.

It identifies a printer-specific or otherwise required preflight
specification when such a requirement exists.

It must not store observed values such as:

-   preflight passed;
-   actual page count;
-   actual PDF standard;
-   actual BleedBox;
-   actual image DPI;
-   actual font embedding;
-   actual Output Intent.

Those are evaluation results associated with an artifact.

The intended distinction is:

``` text
Production requirement
        |
        v
PREFLIGHT_PROFILE_REFERENCE
        |
        v
Preflight execution
        |
        v
Observed preflight results
```

A printing press may also provide no specific preflight profile. That
situation must be representable without incorrectly treating the
Production Profile as incomplete.

Family Book's own deterministic Production checks remain applicable
regardless of whether printer-specific external preflight is required.

External preflight supplements Family Book inspection; it does not
replace it.

Every external preflight execution and its results shall be associated with the exact Production Artifact evaluated, identified by its immutable SHA-256 checksum. Preflight evidence obtained for one artifact shall not automatically apply to another artifact, even when both originate from the same Publication and use the same Production Profile.

A Production Artifact shall not satisfy a required external preflight merely because a preflight profile has been configured. The required preflight must have been executed, its results recorded, and its outcome accepted according to the applicable Production requirements. Until then, the external preflight requirement shall remain `NOT_EVALUATED`.

------------------------------------------------------------------------

# 20. Normalized Evaluation Evidence

The Production Readiness architecture should not require the dashboard
to understand which engine evaluated a requirement.

A requirement may ultimately be evaluated through:

-   Family Book PDF artifact inspection;
-   source/Theme validation;
-   external preflight;
-   another approved evaluator;
-   human inspection where inherently necessary.

The result should be normalized into a common evidence/finding model.

Conceptually:

``` text
Production requirement
        |
        v
Evaluation mechanism
        |
        v
Normalized Production Finding
        |
        v
PASS / FAIL / NOT_EVALUATED / NOT_REQUIRED
```

This allows the Production Readiness Dashboard to remain independent of
implementation details.

Normalized Production Findings shall represent observations and evaluations of applicable Production requirements, regardless of the evaluation mechanism used. Each finding shall be traceable to the exact Production Artifact and shall retain sufficient evidence to explain its evaluation result.

Human approval or rejection of a Production Artifact shall be represented as a distinct authorization record rather than merely as a Production Finding. Human observations that identify specific Production defects may, however, be recorded as findings. Both findings and approval records shall contribute to the derived Production Readiness determination according to their respective responsibilities.


------------------------------------------------------------------------

# 21. Human Approval

`HUMAN_APPROVAL_REQUIRED` represents the final human authorization
requirement.

Human approval must not duplicate technical compliance.

Humans should not be asked to manually decide facts that Family Book can
measure reliably, such as:

-   PDF/X version;
-   bleed dimensions;
-   font embedding;
-   image DPI;
-   ICC checksum.

Human approval is intended for matters such as:

-   overall visual correctness;
-   unexpected blank or missing pages;
-   visually acceptable family-tree layout;
-   correct positioning of text and graphics;
-   acceptable title, index, references, and other publication sections;
-   confirmation that this exact artifact is the version intended for
    press.

If human approval is not required by the applicable Production Profile,
its state should be `NOT_REQUIRED`, not falsely reported as `PASS`.

------------------------------------------------------------------------

# 22. Exact-Artifact Identity

Production acceptance, preflight, findings, approval, and readiness must
apply to one exact PDF artifact.

Filename or Publication ID alone is insufficient.

The controlled identity must include a cryptographic checksum,
preferably SHA-256.

Example:

``` text
publication-1.pdf
SHA-256 = ABC123...
```

If the PDF is regenerated and becomes:

``` text
publication-1.pdf
SHA-256 = DEF456...
```

it is a new Production Artifact.

Previous findings, preflight results, and human approval must not
automatically apply to the new bytes.

This is a fundamental Production-control rule.

------------------------------------------------------------------------

# 23. Production Artifact History

Regeneration must not overwrite Production history conceptually.

A Publication may have multiple Production Artifacts:

``` text
Publication 1
    |
    +-- Artifact 17
    |      SHA-256 = AAA...
    |      technical compliance = PASS
    |      external preflight = PASS
    |      human approval = APPROVED
    |      readiness = READY
    |
    +-- Artifact 18
           SHA-256 = BBB...
           technical compliance = PASS
           external preflight = NOT_EVALUATED
           human approval = PENDING
           readiness = NOT_EVALUATED
```

Artifact 17 remains an auditable historical record even when Artifact 18
becomes the newest candidate.

------------------------------------------------------------------------

# 24. ProductionAcceptanceResult

The existing `ProductionAcceptanceResult` should retain its current
technical meaning.

It answers approximately:

> Did this candidate render successfully, was it successfully inspected,
> and did it pass the currently implemented automated Production
> compliance checks?

It should not be silently expanded to mean:

> This PDF is fully ready for the printing press.

Complete readiness additionally depends on any required external
preflight, human approval, controlled artifact identity, and complete
evaluation of all applicable requirements.

------------------------------------------------------------------------

# 25. ProductionArtifact

The existing `ProductionArtifact` concept is the correct home for the
persistent identity of a generated Production PDF.

The Production Artifact should ultimately support the controlled
identity needed to bind downstream evidence to exact PDF bytes.

Conceptually it needs to identify:

-   Publication;
-   Production Profile;
-   generated artifact/reference;
-   creation information;
-   immutable SHA-256 identity;
-   applicable lifecycle evidence.

The detailed physical schema shall be determined during Stage 2 after
the normative architecture is updated.

A controlled Production Artifact shall reference a preserved PDF file whose contents correspond to the artifact's recorded SHA-256 checksum. Once registered, the PDF contents shall not be modified in place. Any change to the PDF contents shall result in a new Production Artifact identity and shall require the applicable Production evaluations and approvals to be performed for that new artifact.

The Production subsystem shall ensure that the preserved artifact can be retrieved and its integrity verified before it is submitted to the printing press. The specific storage mechanism, retention policy, and physical database representation shall be established during Stage 2.

------------------------------------------------------------------------

# 26. ProductionFinding

The existing `ProductionFinding` concept is the correct foundation for
normalized Production observations.

A useful finding should be capable of answering:

-   What requirement was evaluated?
-   What value was required?
-   What value was observed?
-   What was the evaluation result?
-   What evidence explains the result?
-   Which exact Production Artifact was evaluated?

Conceptually:

``` text
ProductionFinding
    production_artifact_id
    requirement_code
    required_value
    observed_value
    status
    evidence / message
```

The exact schema is intentionally not fixed by this Stage 1 document.

Production Findings should represent technical/evaluation observations.
Human approval should not be disguised as a Production Finding merely
for database convenience.

Each Production Finding shall be associated with the exact Production Artifact evaluated and shall identify the applicable Production requirement, evaluation result, and supporting evidence.

The Production Finding model shall also preserve sufficient evaluation provenance to identify the mechanism or execution that produced the finding, such as Family Book internal inspection, Theme/Production compatibility validation, or an external preflight execution.

Where multiple evaluations of the same requirement exist, the Production subsystem shall determine which evidence is authoritative for the current readiness assessment. Historical findings shall remain available for audit and shall not be silently overwritten.

The detailed finding structure, provenance relationships, and rules for selecting authoritative evidence shall be established during Stage 2.

------------------------------------------------------------------------

# 27. External Preflight Record

An external preflight run is a lifecycle event, not merely an individual
finding.

It may need to record:

-   exact Production Artifact;
-   preflight profile/reference;
-   evaluator/tool;
-   execution time;
-   overall outcome;
-   resulting normalized findings.

The detailed domain and persistence representation shall be designed
during Stage 2.

An External Preflight Record shall distinguish the execution outcome from the Production compliance outcome. Successful completion of a preflight execution shall not, by itself, establish that the evaluated Production Artifact has passed preflight.

Each preflight execution shall identify the exact Production Artifact evaluated, the applicable preflight profile, the evaluation mechanism, the execution time, and the resulting compliance outcome. Any detailed findings shall remain associated with that execution and artifact.

Where multiple preflight executions exist for the same Production Artifact, the Production subsystem shall determine which result is authoritative for the current readiness assessment while preserving earlier executions and their findings for audit.

The detailed preflight record structure, supported execution mechanisms, and rules for accepting authoritative preflight evidence shall be established during Stage 2.

------------------------------------------------------------------------

# 28. Production Approval Record

Human approval is also a lifecycle fact distinct from a technical
finding.

An approval must be bound to the exact Production Artifact.

The future representation should be capable of recording the information
required for an auditable approval, such as:

-   artifact identity;
-   approval status;
-   approver identity as appropriate to the application;
-   approval time;
-   optional approval/rejection note.

The precise fields and authorization model shall be specified later.

A Production Approval Record shall represent an explicit authorization decision concerning one exact Production Artifact, identified by its immutable artifact identity and SHA-256 checksum.

The Production subsystem shall preserve the identity of the approving authority, the decision, its timestamp, and any applicable explanatory remarks.

Approval shall not automatically transfer to another Production Artifact, including one generated from the same Publication.

The Production subsystem shall support the withdrawal or revocation of an earlier approval without deleting or overwriting the original authorization record. A revoked approval shall no longer satisfy the human approval requirement for current Production Readiness, while the original approval and subsequent revocation remain available for audit.

The detailed approval states, authorization permissions, revocation mechanism, and persistence representation shall be established during Stage 2.

------------------------------------------------------------------------

# 29. Production Readiness

Production Readiness should initially be a **derived state**, not an
independently editable database flag.

This prevents contradictory states such as:

``` text
ready_for_press = true
```

while an authoritative requirement simultaneously reports `FAIL`.

Conceptually:

``` text
READY =
    all applicable technical requirements satisfied
    AND required external preflight satisfied
    AND required human approval satisfied
    AND all evidence belongs to the same Production Artifact
```

At minimum, overall readiness should distinguish:

-   `NOT_EVALUATED`;
-   `NOT_READY`;
-   `READY`.

Individual requirement/evidence states should distinguish:

-   `PASS`;
-   `FAIL`;
-   `NOT_EVALUATED`;
-   `NOT_REQUIRED` or `NOT_APPLICABLE`, as appropriate.

A candidate that has not yet been fully evaluated is not the same thing
as an artifact known to have failed.

Production Readiness shall be derived exclusively from authoritative evidence associated with the exact Production Artifact being evaluated.

The readiness determination shall follow these principles:

1. `READY` — All applicable technical requirements have passed, all required external preflight evaluations have passed, and all required human approvals are valid.
2. `NOT_READY` — One or more applicable requirements have failed, a required approval has been rejected or revoked, or another authoritative blocking condition exists.
3. `NOT_EVALUATED` — No authoritative blocking failure is known, but one or more required evaluations or approvals remain incomplete.

A known failure shall take precedence over incomplete evaluations when determining the overall readiness status.

Requirements explicitly classified as `NOT_REQUIRED` or `NOT_APPLICABLE` shall not prevent readiness, provided that classification is itself justified by the applicable Production requirements.

The detailed readiness evaluation rules and precedence shall be formalized in the authoritative Production specifications during Stage 2.

------------------------------------------------------------------------

# 30. Canonical Production Readiness Model

The agreed conceptual model is:

```text
                 ProductionArtifact
                 (Immutable SHA-256)
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
     Production       External        Human
      Findings        Preflight      Approval
          |              |              |
          +--------------+--------------+
                         |
                         v
               Production Readiness
                   Evaluator
                         |
                         v
                Derived Readiness
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
           READY     NOT_READY   NOT_EVALUATED
                         |
                         v
              Production Readiness
                    Dashboard
```

The Production Readiness Evaluator shall determine readiness from the authoritative technical findings, applicable external preflight results, and valid human approval records associated with the exact Production Artifact.

The Production Readiness Dashboard shall display this derived result and its supporting evidence without independently evaluating compliance.

No separate `production_readiness` persistence table is presently required. The need for caching or materialized readiness results, if any, shall be assessed during implementation without introducing a second authoritative readiness state.

------------------------------------------------------------------------

# 31. Production Readiness Dashboard

The Production Readiness Dashboard is intended as permanent Family Book
product functionality, not merely a development tool.

Its purpose is:

> At any moment, show whether a specific Production Artifact is
> technically and procedurally ready to be submitted to the printing
> press, and exactly what prevents it from being ready.

The dashboard must contain **no independent compliance intelligence**.

It presents Production subsystem results.

A likely high-level structure is:

``` text
PRODUCTION READINESS
------------------------------------------------

Artifact
    filename/reference
    SHA-256
    Production Profile

PDF/X-4 STRUCTURAL COMPLIANCE
    requirement results...

PRODUCTION PROFILE COMPLIANCE
    requirement results...

EXTERNAL PREFLIGHT
    result / not required / pending...

HUMAN APPROVAL
    approved / not required / pending...

------------------------------------------------
OVERALL: READY / NOT READY / NOT EVALUATED
```

Each requirement should be capable of presenting:

-   requirement/property code;
-   human-readable label;
-   required value;
-   observed value;
-   evaluation status;
-   finding/message;
-   evidence where useful.

------------------------------------------------------------------------

# 32. Dashboard Status Semantics

The dashboard should use semantic states rather than a simplistic
red/green model.

Recommended semantics:

``` text
PASS / APPROVED                 green
FAIL / REJECTED                 red
NOT_EVALUATED / PENDING         amber
NOT_REQUIRED / NOT_APPLICABLE   neutral
```

Missing evidence must never silently become `PASS`.

This principle is already consistent with the Production Compliance
design and should remain fundamental.

------------------------------------------------------------------------

# 33. Example Dashboard Interpretation

A candidate might report:

``` text
PRODUCTION READINESS

Technical requirements     PASS
External preflight         NOT_EVALUATED
Human approval             PENDING

Overall                    NOT_EVALUATED
```

A known technical failure might report:

``` text
PRODUCTION READINESS

Technical requirements     FAIL
Minimum image DPI check    FAIL
External preflight         not yet relevant
Human approval             not yet relevant

Overall                    NOT_READY
```

A completed artifact might report:

``` text
PRODUCTION READINESS

PDF/X-4                     PASS
Production Profile          PASS
External Preflight          PASS
Human Approval              APPROVED

Artifact SHA-256            <checksum>

Overall                     READY FOR PRESS
```

------------------------------------------------------------------------

# 34. Current Principal Implementation Gaps

The audit identifies the following principal remaining areas.

## 34.1 Printer marks

Complete generation semantics, finished-artifact evidence, and
compliance evaluation.

## 34.2 Maximum total ink coverage

Provide reliable final-artifact or authoritative external-preflight
evidence and compliance evaluation.

## 34.3 Minimum line width

Implement Production-vs-Theme compatibility validation for current
Family Book-generated lines.

## 34.4 Overprint policy

Convert existing detailed PDF evidence into printer-oriented policy
evaluation.

## 34.5 White overprint

Introduce explicit policy semantics where appropriate and evaluate
white-overprint safety.

## 34.6 External preflight

Implement the lifecycle around required preflight reference,
execution/result capture, artifact binding, and normalized findings.

## 34.7 Human approval

Implement artifact-bound approval when required by the Production
Profile.

## 34.8 Controlled Production Artifact retention

Persist/retain exact generated artifacts with immutable cryptographic
identity.

## 34.9 Production Findings

Complete normalized persistent findings suitable for technical audit and
dashboard presentation.

## 34.10 Derived readiness

Implement canonical calculation of `READY`, `NOT_READY`, and
`NOT_EVALUATED`.

## 34.11 Production Readiness Dashboard

Present the authoritative Production model without embedding duplicate
compliance logic in the UI.

------------------------------------------------------------------------

# 35. Items Already Substantially Implemented

The Stage 2 work must not accidentally redesign or duplicate
functionality that already exists.

Substantially implemented areas include:

-   automated render/inspect/compliance orchestration through
    `evaluate_production_acceptance()`;
-   PDF/X structural inspection;
-   page geometry inspection;
-   TrimBox/BleedBox evaluation;
-   ICC/output-intent inspection;
-   embedded ICC checksum evaluation;
-   font embedding inspection/evaluation;
-   transparency inspection/evaluation;
-   effective raster-image DPI inspection/evaluation;
-   detailed overprint evidence inspection;
-   stable Production Property Catalog;
-   typed Production values;
-   explicit units;
-   Production Profile loading/validation architecture.

These capabilities should be preserved and extended.

------------------------------------------------------------------------

# 36. Stage 2 Documentation Amendment Plan

Once this consolidated record is accepted, Stage 2 shall review the
authoritative documents individually.

## 36.1 FB-0900 --- Press Output Requirements

Review and amend as necessary to:

-   clarify comprehensive printer-variable requirements;
-   clarify printer marks semantics;
-   clarify overprint and white-overprint requirements;
-   align requirements with current implemented image-DPI capability;
-   clarify external preflight and human approval;
-   reinforce exact-artifact press-readiness expectations.

## 36.2 FB-10000 --- Production Subsystem Architecture

Amend to define:

-   Production Profile Completeness Principle;
-   Catalog-Owned Classification Principle;
-   exact-artifact identity;
-   technical acceptance versus complete readiness;
-   Production Artifact lifecycle;
-   Production Finding normalization;
-   external preflight lifecycle;
-   human approval lifecycle;
-   derived Production Readiness;
-   dashboard architectural boundary.

## 36.3 FB-10100 --- Production Compliance Design

Amend to define:

-   normalized evaluation states;
-   evaluator ownership;
-   Theme/Production compatibility checks;
-   overprint policy evaluation;
-   white-overprint policy;
-   TAC evaluation strategy when selected;
-   preflight-result integration;
-   readiness derivation;
-   current implementation status where older text is stale.

## 36.4 FB-1000 --- Physical Database Schema

Only after the domain model is approved, determine required schema
changes for:

-   immutable Production Artifact identity;
-   normalized Production Findings;
-   external preflight records;
-   human approval records;
-   artifact-bound relationships.

Do not introduce an independently editable readiness truth unless a
later requirement demonstrates that one is necessary.

## 36.5 FB-1100 --- SQLite DDL

Implement the approved FB-1000 changes only after the physical schema
has been agreed.

## 36.6 Design Decision Traceability

Stage 2 shall maintain traceability between the consolidated design decisions recorded in FB-10300 and their implementation in the authoritative Family Book specifications.

Each decision in the Section 38 Design Decisions Register shall be reviewed and assigned to the appropriate authoritative document or documents.

For each decision, Stage 2 shall establish:

- The authoritative document responsible for defining the requirement or architectural rule.
- The section or sections requiring amendment.
- Whether the existing specification already satisfies the decision.
- Whether an amendment is required.
- Whether the amendment has been completed and reviewed.

A decision shall not be considered incorporated merely because it appears in FB-10300.

Stage 2 shall be considered complete only when every applicable design decision has been incorporated into, or explicitly confirmed as already satisfied by, the authoritative specifications.

This traceability process shall prevent omissions, contradictory definitions, and unnecessary duplication between documents.

------------------------------------------------------------------------

# 37. Implementation Sequencing Principle

Documentation and implementation should proceed in this order:

``` text
Stage 1
Consolidated Production Readiness Design Record
        |
        v
Stage 2
Amend authoritative requirements / architecture / compliance docs
        |
        v
Approve domain model
        |
        v
Amend physical schema
        |
        v
Amend SQLite DDL
        |
        v
Implement remaining Production capabilities
        |
        v
Permanent verification
        |
        v
Production Readiness Dashboard
```

The dashboard should not be implemented first because it must expose
authoritative Production state rather than create a parallel compliance
model.

------------------------------------------------------------------------

# 38. Design Decisions Register

The following decisions are considered agreed for purposes of Stage 2
review.

**DR-01 --- Press-ready objective**\
Family Book shall target a PDF/X-4 Production Artifact suitable for
direct submission to the selected printing press with no or minimal
prepress observations.

**DR-02 --- PDF/X-4 is necessary but not sufficient**\
Press readiness includes printer-specific Production requirements in
addition to PDF/X conformance.

**DR-03 --- Comprehensive Production Profile**\
All supported printer-variable requirements shall be expressible through
the Production Profile.

**DR-04 --- Catalog-owned semantics**\
Stable Production Property Codes and the Production Property Catalog own
classification, type, units, constraints, and meaning.

**DR-05 --- Intrinsic rules remain intrinsic**\
Universal PDF/Production safety rules shall not become optional
printer-profile switches.

DR-06 — Controlled extensibility
New legitimate printer-variable requirements shall be introduced through controlled Production Property Catalog extensions. Recognition of a property does not establish compliance capability. An applicable property without an authoritative evaluation mechanism shall remain NOT_EVALUATED and shall prevent the affected artifact from being declared READY.

**DR-07 --- Evidence must come from the appropriate evaluator**\
Requirements may be evaluated through PDF inspection, source validation,
external preflight, or human review according to their nature.

**DR-08 --- Missing evidence is not PASS**\
Incomplete evaluation must remain explicitly `NOT_EVALUATED`.

DR-09 — Exact artifact identity and preservation
All Production findings, external preflight results, approvals, and readiness decisions shall refer to one exact, immutable Production Artifact identified by its SHA-256 checksum. The corresponding PDF bytes shall be preserved, retrievable, and verifiable. Modification of the PDF contents shall require a new Production Artifact identity.

**DR-10 --- Regeneration creates a new artifact identity**\
Approval and evidence from an older artifact do not automatically apply
to regenerated PDF bytes.

**DR-11 --- Preserve artifact history**\
Previous Production Artifacts and their evidence remain auditable.

**DR-12 --- Technical acceptance is not complete readiness**\
`ProductionAcceptanceResult` retains its automated technical-acceptance
meaning.

DR-13 — Findings, provenance, and authorization
Production Findings shall represent traceable observations and evaluations associated with an exact Production Artifact. Findings shall preserve sufficient evidence and evaluation provenance. External preflight executions and human approval decisions shall be represented as distinct lifecycle records. Historical records shall remain auditable.

DR-14 — Derived readiness and status precedence
Production Readiness shall be derived from authoritative evidence associated with the exact Production Artifact. A known blocking failure results in NOT_READY; otherwise, incomplete required evidence results in NOT_EVALUATED; otherwise, satisfaction of all applicable requirements results in READY. Readiness shall not be maintained as an independently editable authoritative database value.

**DR-15 --- External preflight supplements internal inspection**\
Printer-specific or independent preflight does not replace Family Book's
own deterministic Production checks.

**DR-16 --- Human approval is visual/authoritative, not technical
duplication**\
Measurable technical facts remain automated wherever reliable.

**DR-17 --- Dashboard contains no compliance intelligence**\
The Production Readiness Dashboard presents Production subsystem state
and evidence; it does not independently determine compliance.

**DR-18 --- Overprint policy must be printer-oriented**\
PDF graphics-state implementation details remain internal.

**DR-19 --- White overprint requires explicit consideration**\
The catalog shall be reviewed for an explicit `WHITE_OVERPRINT_POLICY`
or equivalent controlled representation.

**DR-20 --- Current Family Book line-width compliance is
source-oriented**\
For internally generated graphics, Theme-to-Production compatibility is
preferred over unnecessary PDF reverse inspection.

**DR-21 --- TAC requires authoritative final-output evidence**\
Maximum total ink coverage shall not be declared compliant based on
simplistic source-color arithmetic.

**DR-22 --- Tool selection follows requirements**\
Additional inspection/preflight tools are introduced only when a defined
Production requirement justifies them.

------------------------------------------------------------------------

# 39. Stage 1 Completion Criterion

Stage 1 is complete when this document has been reviewed and accepted as
an accurate consolidated record of the Production-readiness decisions.

No authoritative Family Book specification is considered amended merely
by accepting this document.

After acceptance, Stage 2 shall proceed **one document at a time**,
using this record as the checklist against which amendments are made and
verified.

------------------------------------------------------------------------

# 40. Conclusion

The Production subsystem does not require fundamental redesign.

Its existing architecture already contains the essential foundations:

-   Production Profiles;
-   controlled property catalog;
-   rendering;
-   PDF artifact inspection;
-   automated compliance checking;
-   Production Artifacts;
-   Production Findings.

The remaining work is to **complete the lifecycle**.

That completion consists principally of:

1.  finishing evaluation of the remaining printer requirements;
2.  strengthening overprint semantics, including white overprint;
3.  providing reliable TAC evaluation;
4.  implementing Theme/Production line-width compatibility;
5.  completing printer-specific preflight integration;
6.  binding evidence to immutable Production Artifacts;
7.  implementing human approval;
8.  deriving authoritative Production Readiness; and
9.  exposing that state through a permanent Production Readiness
    Dashboard.

The resulting objective is straightforward:

> **For any generated Family Book Production Artifact, the system shall
> be able to state clearly, with evidence, whether that exact PDF is
> ready to be submitted to the selected printing press and, if it is not
> ready, exactly what remains unresolved.**
