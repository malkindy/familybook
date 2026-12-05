# FB-10100 — Production Compliance Design

**Status:** Draft — Stage 2 Documentation Alignment (Ten Approved Amendments)

**Historical research branch:** `fb-10000-production-compliance`

**Related Architecture:**

- FB-10300 — Production Readiness Consolidated Design Record (current readiness authority)
- FB-10000 — Production Subsystem Architecture
- FB-9000 — Publisher Subsystem Architecture
- FB-9100 — Publisher Implementation Plan
- FB-1000 — Physical Database Schema
- FB-1100 — SQLite DDL Implementation Standard

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to refine the Production Subsystem
architecture for press-ready PDF production, initially targeting
PDF/X-4.

This document records compliance findings, architectural decisions, and
open questions established during FB-10000 Production Compliance
research.

It does not replace FB-10000 — Production Subsystem Architecture.

FB-10000 remains the governing subsystem architecture. This document
defines the detailed compliance model required to implement its
validation, preflight, findings, approval, and controlled-artifact
responsibilities.

---

## 1.2 Decision Vocabulary

The following labels are used throughout this document.

**DECIDED**

An architectural or implementation-direction decision accepted for
Family Book.

**FINDING**

A technical conclusion established during Production Compliance
research.

**OPEN**

A question that requires further investigation before implementation.

No OPEN item shall be silently treated as an approved requirement.

---

# 2. Compliance Model

## 2.1 Three Distinct Levels

**DECIDED**

Family Book shall distinguish three levels of Production compliance.

### Level 1 — PDF/X-4 Conformance

Determines whether the generated PDF satisfies the applicable PDF/X-4
document-standard requirements.

Prince is the primary PDF producer and shall be used to generate the
PDF/X-4 candidate artifact.

### Level 2 — Production Profile Preflight

Determines whether the generated artifact satisfies the technical
requirements of the selected Family Book Production Profile.

These requirements may include physical page dimensions, bleed, image
resolution, printing condition, minimum line width, and other
printer-specific constraints.

A requirement being part of a Production Profile does not imply that it
is itself a PDF/X-4 requirement.

### Level 3 — Production Approval

Determines whether a registered controlled Production Artifact has the
required technical evidence, conditional professional preflight results,
and human approval (where required) to qualify as READY. Registration
of immutable PDF bytes precedes these evaluations; approval does not
create or alter the artifact.

Where human approval is required, technical success alone shall not
constitute production approval.

Conceptually (ordinary/temporary renders are not automatically registered):

    Production Profile + Theme
              |
              v
       Publisher / Prince
              |
              v
        Candidate PDF/X-4
              |
              v
    Controlled Artifact Registration
      (immutable PDF + SHA-256)
              |
              v
       PDF Artifact Inspection
              |
              v
    Production Compliance Evaluation
              |
              v
    External Professional Preflight
          (when required)
              |
              v
      Human Visual Approval
          (when required)
              |
              v
    Derived Production Readiness
      READY / NOT_READY / NOT_EVALUATED

The controlled artifact is identified before inspection; the applicable
findings, external preflight runs, and approvals refer to that immutable
identity. A change in PDF bytes requires a new artifact identity and
fresh applicable evidence. Artifact supersession is separate from readiness.
---

# 3. Tooling Principle

## 3.1 Prince as Primary Producer

**DECIDED**

Prince shall remain the primary PDF/X-4 producer for Family Book.

Family Book shall use Prince capabilities wherever Prince can reliably
generate, enforce, or report a Production requirement.

Additional preflight tooling shall not be introduced merely because a
property exists in the Production Property Catalog.

---

## 3.2 Commercial Dependencies

**DECIDED**

The core Family Book Production Compliance workflow shall have no
mandatory commercial preflight dependency beyond the already selected
rendering technology.

Commercial preflight products may be used optionally for independent
professional verification, comparison, printer workflows, or acceptance
testing.

Family Book shall not require a proprietary preflight-profile format in
order to determine its own Production compliance state.

---

## 3.3 Additional Open-Source Tooling

**DECIDED**

No additional open-source PDF inspection tool shall be adopted until a
specific compliance requirement is shown not to be reliably handled by
Prince or by Family Book using information already available before
rendering.

**UPDATED DECISION — INSPECTION TOOLING**

Family Book has adopted a `pikepdf`-based PDF Artifact Inspector for
observed final-PDF evidence. Prince remains the generator; the Inspector
reports observations; the Production Compliance Evaluator compares those
observations with catalog-governed requirements. Additional tools are
considered only for demonstrated gaps, not as a prerequisite to begin
inspection. See §11.6–§11.7 for the original technical research and
FB-10300 for the consolidated readiness boundary.

---

# 4. Production Requirement Categories

**STAGE 2 CLARIFICATION — CLASSIFICATION VS. EVALUATION**

The Production Property Catalog owns stable requirement classification,
meaning, type, unit, and constraints. The responsible evaluator is selected
separately according to the evidence needed: authoritative source/Theme
validation, generation evidence, final-PDF inspection, or conditional
external preflight. All intrinsic requirement evaluations use normalized
`PASS`, `FAIL`, and `NOT_EVALUATED` outcomes. The categories below are
explanatory and do not establish a competing catalog taxonomy.

**FINDING**

The current Production Property Catalog contains requirements belonging
to several different semantic categories.

The catalog may remain technically flat; these categories describe
responsibility and validation semantics and do not currently require a
database redesign.

## 4.1 Document Standard

Examples:

- `PDF_STANDARD`
- `FONT_EMBEDDING_POLICY`
- output-intent requirements associated with PDF/X

These concern document-standard conformance.

## 4.2 Physical Production

Examples:

- `FINISHED_WIDTH`
- `FINISHED_HEIGHT`
- `MIXED_ORIENTATION_ALLOWED`
- `BLEED_TOP`
- `BLEED_RIGHT`
- `BLEED_BOTTOM`
- `BLEED_LEFT`
- `PRINTER_MARKS`

These concern physical output and page-production requirements.

## 4.3 Printing Condition and Quality

Examples:

- `ICC_PROFILE_REFERENCE`
- `ICC_PROFILE_CHECKSUM`
- `MAXIMUM_TOTAL_INK_COVERAGE`
- `MINIMUM_IMAGE_DPI`
- `MINIMUM_LINE_WIDTH`
- `TRANSPARENCY_POLICY`
- `OVERPRINT_POLICY`

These concern the intended printing condition or production quality and
are not automatically PDF/X-4 requirements.

## 4.4 Production Workflow

Examples:

- `PREFLIGHT_PROFILE_REFERENCE`
- `HUMAN_APPROVAL_REQUIRED`
- Production Findings
- approval state
- controlled artifact retention

These govern the Family Book Production workflow rather than PDF syntax
or rendering geometry.

---

# 5. Current Production Property Classification

## 5.1 PDF_STANDARD

**DECIDED — KEEP**

`PDF_STANDARD` identifies the required output standard.

The initial target is PDF/X-4.

Prince shall be responsible for generating the requested PDF profile
where supported.

PDF generation success and final Production approval remain distinct
states.

---

## 5.2 FINISHED_WIDTH and FINISHED_HEIGHT

**DECIDED — KEEP**

These define the required finished physical dimensions of the
publication.

Family Book supplies and validates these requirements as part of the
selected Production Profile.

They are physical-production requirements and shall not be confused with
general PDF/X-4 conformance.

---

## 5.3 MIXED_ORIENTATION_ALLOWED

**DECIDED — KEEP**

This is a Family Book publication/production rule.

Family Book shall determine whether the publication's pages satisfy the
selected profile's orientation policy.

---

## 5.4 BLEED_TOP, BLEED_RIGHT, BLEED_BOTTOM, BLEED_LEFT

**STAGE 2 STATUS:** Final-PDF page-box and bleed-representation inspection
is implemented. Distinguish measured PDF box geometry from proof that
bleed artwork actually extends to the required boundary; incomplete
coverage must remain `NOT_EVALUATED`, not presumed compliant.

**DECIDED — KEEP**

These define the required physical bleed.

Family Book shall supply the selected bleed requirements to the
generation process and shall ultimately verify that the resulting
production artifact satisfies them.

The exact final-artifact inspection mechanism remains to be determined.

**DECIDED**

Finished page dimensions and bleed shall be explicitly derived from the
selected Production Profile and supplied to Prince.

Family Book shall not rely on Prince default bleed or trim dimensions
when authoritative dimensions are available from the Production
Profile.

**DECIDED**

Physical page geometry shall also be validated against the finished PDF.

Production shall verify the resulting PDF page boxes against the
selected Production Profile rather than assuming that successful
generation proves that the requested geometry was written correctly.

The relevant final-artifact geometry includes, where applicable:

- `MediaBox`;
- `TrimBox`;
- `BleedBox`.

**DECIDED**

For Production Profile geometry validation, `TrimBox` represents the
finished physical page.

The width and height of `TrimBox` shall therefore be compared with
`FINISHED_WIDTH` and `FINISHED_HEIGHT`.

Where bleed is required, `BleedBox` shall represent the required bleed
extent around `TrimBox`.

The required bleed on each edge shall be evaluated as the physical
distance between the corresponding `TrimBox` and `BleedBox` edges.

`MediaBox` shall be inspected as part of page-box structural validation,
but shall not be used as a substitute for `TrimBox` when validating the
finished physical dimensions.

**Page-box structural relationships**

**DECIDED**

Page-box structural validity shall be evaluated separately from the
printer-specific bleed dimensions defined by the Production Profile.

For every page:

- `MediaBox` shall contain `TrimBox`.
- If `BleedBox` is present, `MediaBox` shall contain `BleedBox`.
- If `BleedBox` is present, `BleedBox` shall contain `TrimBox`.

The stable structural requirement code for these checks shall be:

`PDF_PAGE_BOX_RELATIONSHIPS`

The absence of `BleedBox` shall not, by itself, fail
`PDF_PAGE_BOX_RELATIONSHIPS`.

The separate `BLEED_TOP`, `BLEED_RIGHT`, `BLEED_BOTTOM`, and
`BLEED_LEFT` Production Profile requirements determine whether a
`BleedBox` is required and whether its actual bleed dimensions satisfy
the selected Production Profile.

This distinction ensures that page-box structural validity and
printer-specific bleed requirements remain separate compliance
concerns.

**Geometry comparison tolerance**

PDF page boxes are expressed in points while Production Profile dimensions
are expressed in millimetres.

Production compliance shall convert PDF point dimensions to millimetres
using:

`1 inch = 72 points = 25.4 mm`

Geometry comparisons shall allow a tolerance of `0.01 mm` to accommodate
normal numeric representation and PDF serialization rounding.

A difference greater than `0.01 mm` shall fail the corresponding geometry
requirement.

Prince remains responsible for generating the required page geometry.

Family Book Production remains responsible for verifying the resulting
artifact against the selected Production Profile.

**OPEN**

Determine the smallest vendor-neutral final-PDF inspection mechanism
required to read and validate the resulting PDF page boxes.

---

## 5.5 PRINTER_MARKS

**DECIDED — KEEP**

Printer marks are an output-generation requirement.

Prince capabilities shall be used where they satisfy the selected
Production Profile.

Printer marks are not universally required merely because the document
uses PDF/X-4.

### FB-M04-06A — Printer Marks Evidence and Compliance Contract (Proposed)

**STATUS: PROPOSED — subject to explicit design approval.**

#### Scope and supported configurations

`PRINTER_MARKS` remains a printer-variable Production Profile requirement,
not a PDF/X-4 requirement. V1 shall only claim support for configurations
that the installed Prince renderer can demonstrably generate **and** an
independent finished-PDF inspector can verify. A configuration is not
supported merely because a renderer option exists.

The requirement vocabulary shall distinguish `NONE`, `CROP_MARKS`,
`REGISTRATION_MARKS`, `COLOR_BARS`, and explicitly defined combinations.
These are requirement concepts, **not** an assertion that all are supported
by Prince or by the current Family Book inspector. Printer-specific or
unverified combinations remain unsupported until separately qualified.

#### Separation of responsibilities

1. The Production Profile specifies the required or prohibited marks and
   any applicable geometry, placement, or appearance constraints.
2. The Publisher/renderer translates only supported requirements into
   generation instructions, recording the configuration used.
3. The final-PDF inspector independently observes actual marks, their
   relevant placement, and their page coverage. Renderer settings and
   successful PDF generation alone are **not** inspection evidence.
4. The Production Compliance Checker compares the artifact-bound evidence
   with the Profile and produces a distinct `PRINTER_MARKS` finding.

#### Evidence contract

Evidence shall identify the exact final PDF by SHA-256 and record the
inspection method/version, applicable pages, required and observed mark
classes, placement/geometry findings, unsupported cases, and completeness
of inspection. A page-level or operation-level uncertainty shall not be
silently treated as absence of a mark. Where marks must be outside trim,
page-box geometry and the inspection region must be explicitly defined.

#### Evaluation rules

- `PASS`: exact-artifact binding, supported configuration, complete
  inspection of all applicable pages and regions, and conclusive
  satisfaction of all required and prohibited mark constraints.
- `FAIL`: exact-artifact binding and independently conclusive evidence of
  a required mark absent or incorrectly configured, or a prohibited mark
  present. A conclusive violation may establish `FAIL` even if unrelated
  coverage remains incomplete; an absence finding requires sufficient
  coverage of the relevant region/page to establish absence.
- `NOT_EVALUATED`: missing or mismatched artifact identity, unsupported
  configuration, uncertain mark classification or placement, incomplete
  relevant coverage, or otherwise inconclusive evidence.

`PASS` alone may satisfy the printer-marks approval condition. Both
`FAIL` and `NOT_EVALUATED` shall block approval when the requirement is
applicable. A `NONE` requirement is evaluated by proving absence of
prohibited marks across the applicable artifact, not by assuming that no
marks were requested.

#### Acceptance and implementation boundary

Before production integration, permanent verifiers shall exercise all
three statuses, artifact mismatches, mixed-page PDFs, prohibited marks,
missing required marks, unsupported configurations, and incomplete
coverage. Initial implementation shall not claim full mark detection or
Prince feature support until these capabilities are independently proven.

---

---

## 5.6 ICC_PROFILE_REFERENCE

**DECIDED — KEEP**

The ICC profile identifies the intended printing condition/output intent
used by the production workflow.

Family Book shall control which ICC resource is selected and supply it
to the PDF generation process as required.

---

## 5.7 ICC_PROFILE_CHECKSUM

**DECIDED — KEEP**

The checksum provides controlled-resource identity.

Family Book can use it to verify that the exact approved ICC profile
resource is being used rather than relying only on a file name or
external label.

### ICC profile identity and checksum verification

**DECIDED**

`ICC_PROFILE_REFERENCE` shall identify the controlled ICC profile
resource selected by the Production Profile.

`ICC_PROFILE_CHECKSUM` shall contain the SHA-256 checksum of the
controlled source ICC profile.

Before rendering, Production shall verify that the controlled ICC
resource resolves successfully and that its SHA-256 checksum matches
`ICC_PROFILE_CHECKSUM`.

The verified ICC resource shall be supplied to Prince as the PDF
Output Intent profile.

After rendering, final-artifact inspection shall extract the embedded
ICC profile from the PDF Output Intent and calculate the SHA-256
checksum of the embedded ICC bytes.

Production compliance shall require the embedded ICC checksum to match
`ICC_PROFILE_CHECKSUM`.

Therefore the required identity chain is:

`ICC_PROFILE_REFERENCE`
→ controlled ICC resource
→ source SHA-256 verification
→ Prince Output Intent
→ embedded ICC extraction
→ embedded SHA-256 verification
→ `ICC_PROFILE_CHECKSUM`

A mismatch at either the controlled source resource or the final
embedded Output Intent shall fail the ICC profile identity requirement
and block Production approval.

This contract is based on the verified Prince PDF/X-4 behaviour that
the ICC profile supplied through `--pdf-output-intent` is embedded
byte-for-byte in `/DestOutputProfile`. The verification probe produced
an embedded profile with the same size and SHA-256 checksum as the
source ICC profile.

The probe ICC profile is test evidence only and is not an approved
Family Book Production ICC resource.

---

## 5.8 MAXIMUM_TOTAL_INK_COVERAGE

**STAGE 2 STATUS — OPEN IMPLEMENTATION GAP:** The limit is a
printer/printing-condition requirement. Compliance needs authoritative
evidence of the final output; ICC selection or a declared limit alone
does not establish measured total ink coverage. Do not claim that
independent final-output TAC measurement is implemented.

---

### M04-05A — Maximum Total Ink Coverage Evidence and Evaluation Contract (Proposed)

**STATUS: PROPOSED — FOR DESIGN REVIEW; NO IMPLEMENTATION OR CATALOG CHANGE.**

**Purpose.** Evaluate the existing `MAXIMUM_TOTAL_INK_COVERAGE` Production
Profile requirement against authoritative evidence for the exact final PDF.
The declared limit, chosen ICC profile, PDF source colors, and individual
CMYK operands are not themselves measurements of the finished output.

**Measurement definition and provenance.** Before implementation, the
selected measurement/preflight method shall document the applicable output
condition, color conversion and compositing semantics, treatment of spot
colors and other unsupported colorants, rasterization or sampling strategy,
measurement resolution, numerical precision, and whether its result is an
actual bound on maximum TAC or only a sampled estimate. A sampled maximum
shall not be represented as an exhaustive maximum without a justified
coverage guarantee. No particular external tool is approved by this design.

**Evidence record.** The normalized TAC evidence shall retain:

1. Exact evaluated PDF SHA-256 and the source/tool, version, configuration,
   output condition and evidence creation time.
2. Maximum permitted TAC from the resolved Production Profile, expressed as
   a percentage, and the observed maximum TAC with units and precision.
3. Worst observed page and location where available; page numbering shall
   unambiguously refer to the evaluated PDF.
4. Scope and completeness of pages, colorants, painting content, transparency
   and image handling; unsupported operations or interpretation limitations.
5. Evidence integrity and reproducibility metadata sufficient to associate
   the measurement with the exact PDF and applicable production condition.

**Decision semantics.** A conclusive, artifact-bound measurement above the
permitted limit shall produce blocking `FAIL`, even if other regions remain
unmeasured, provided the measurement itself is authoritative and its
uncertainty cannot account for the exceedance. `PASS` requires matching
artifact identity, matching production condition, sufficiently complete
coverage, and a defensible maximum not exceeding the limit after accounting
for measurement uncertainty. Otherwise report blocking `NOT_EVALUATED`.
Missing or mismatched artifact identity cannot establish either `PASS` or
`FAIL`. No evidence may be silently interpreted as zero ink coverage.

**Independence and integration.** The TAC finding shall be separate from
ICC profile identity, PDF standard, and other compliance findings. The
checker shall consume normalized evidence rather than assume that pikepdf
can compute final-output TAC. Evidence captured for a candidate PDF must
not be reused for a different registered final PDF without an exact SHA-256
match. The Production Property Catalog is unchanged.

**Acceptance obligations.** Permanent tests shall cover below-limit,
above-limit, exact-boundary and uncertainty cases; incomplete coverage;
unsupported colorants/operations; absent evidence; mismatched PDF identity;
wrong production condition; and a conclusive exceedance alongside unrelated
incomplete observations. A real-PDF verification shall explicitly report
what the selected measurement technology can and cannot establish.

**Open design decision.** Select and verify an authoritative final-output
measurement or professional preflight method before implementing automatic
TAC `PASS` for production artifacts. Until then, report `NOT_EVALUATED`.

---

### M04-05A — Maximum Total Ink Coverage Evidence and Evaluation Contract (Proposed)

**STATUS: PROPOSED — FOR DESIGN REVIEW; NO IMPLEMENTATION OR CATALOG CHANGE.**

**Purpose.** Evaluate the existing `MAXIMUM_TOTAL_INK_COVERAGE` Production
Profile requirement against authoritative evidence for the exact final PDF.
The declared limit, chosen ICC profile, PDF source colors, and individual
CMYK operands are not themselves measurements of the finished output.

**Measurement definition and provenance.** Before implementation, the
selected measurement/preflight method shall document the applicable output
condition, color conversion and compositing semantics, treatment of spot
colors and other unsupported colorants, rasterization or sampling strategy,
measurement resolution, numerical precision, and whether its result is an
actual bound on maximum TAC or only a sampled estimate. A sampled maximum
shall not be represented as an exhaustive maximum without a justified
coverage guarantee. No particular external tool is approved by this design.

**Evidence record.** The normalized TAC evidence shall retain:

1. Exact evaluated PDF SHA-256 and the source/tool, version, configuration,
   output condition and evidence creation time.
2. Maximum permitted TAC from the resolved Production Profile, expressed as
   a percentage, and the observed maximum TAC with units and precision.
3. Worst observed page and location where available; page numbering shall
   unambiguously refer to the evaluated PDF.
4. Scope and completeness of pages, colorants, painting content, transparency
   and image handling; unsupported operations or interpretation limitations.
5. Evidence integrity and reproducibility metadata sufficient to associate
   the measurement with the exact PDF and applicable production condition.

**Decision semantics.** A conclusive, artifact-bound measurement above the
permitted limit shall produce blocking `FAIL`, even if other regions remain
unmeasured, provided the measurement itself is authoritative and its
uncertainty cannot account for the exceedance. `PASS` requires matching
artifact identity, matching production condition, sufficiently complete
coverage, and a defensible maximum not exceeding the limit after accounting
for measurement uncertainty. Otherwise report blocking `NOT_EVALUATED`.
Missing or mismatched artifact identity cannot establish either `PASS` or
`FAIL`. No evidence may be silently interpreted as zero ink coverage.

**Independence and integration.** The TAC finding shall be separate from
ICC profile identity, PDF standard, and other compliance findings. The
checker shall consume normalized evidence rather than assume that pikepdf
can compute final-output TAC. Evidence captured for a candidate PDF must
not be reused for a different registered final PDF without an exact SHA-256
match. The Production Property Catalog is unchanged.

**Acceptance obligations.** Permanent tests shall cover below-limit,
above-limit, exact-boundary and uncertainty cases; incomplete coverage;
unsupported colorants/operations; absent evidence; mismatched PDF identity;
wrong production condition; and a conclusive exceedance alongside unrelated
incomplete observations. A real-PDF verification shall explicitly report
what the selected measurement technology can and cannot establish.

**Open design decision.** Select and verify an authoritative final-output
measurement or professional preflight method before implementing automatic
TAC `PASS` for production artifacts. Until then, report `NOT_EVALUATED`.

---

### M04-05B4B — Rendered TAC Measurement Authority and Coverage Contract

**STATUS: DESIGN REFINEMENT — REQUIRES REVIEW AND APPROVAL.**

**Scope.** This contract qualifies candidate rendered-output TAC evidence
for the existing M04-05A evaluator. It does not certify Ghostscript,
`tiffsep`, or any raster output as an authoritative press preflight engine.
The controlled B4A sample establishes separation polarity and arithmetic
only; it does not establish production accuracy or completeness.

**1. Exact artifact and provenance.** Measurement shall bind to the SHA-256
of the exact final PDF bytes supplied to the renderer. The record shall
include the rendering tool and version, complete invocation/configuration,
all relevant ICC/profile identifiers and hashes, output condition,
measurement time, page count, and hashes or an integrity manifest for
intermediate separation outputs. The PDF used to compute the hash and the
PDF rendered must be demonstrably the same bytes; a changed artifact
invalidates the evidence.

**2. Color-management authority.** A documented printing condition shall
specify the target CMYK characterization, rendering intent, black-point
handling where applicable, device-link or ICC conversions, and treatment
of embedded profiles, output intents, and untagged colors. Any default or
implicit Ghostscript color conversion is unqualified until verified.
The method must be validated against independently established reference
results for the intended printing condition. An output-intent profile
alone does not prove equivalent conversion behavior.

**3. Colorant and compositing coverage.** The method shall explicitly
account for process CMYK, spot/Separation and DeviceN colorants,
transparency groups, overprint, blend modes, masks, patterns, gradients,
images, and nested content. Unsupported or ambiguously mapped colorants
shall be recorded; silently dropping spot plates or converting them to
CMYK without an approved printing rule is prohibited. The definition of
TAC (process CMYK alone or additional press colorants) must match the
printer's requirement. Rendering success is not proof of semantic
coverage.

**4. Spatial and document coverage.** The record shall identify every
expected PDF page and every successfully measured page, rendering
resolution, pixel interpretation and precision, crop/page-box selection,
worst observed page and position, and all skipped or failed regions.
A finite-resolution raster maximum is a *sampled maximum*, not an
exhaustive bound on the continuous page. No `coverage_complete=True`
claim may be based solely on all pages producing TIFFs. Qualification
requires a justified spatial error bound or independently validated
sampling method adequate for the applicable TAC limit.

**5. Decision authority and uncertainty.** The existing M04-05A rules
remain unchanged. A `PASS` requires a qualified measurement method,
matching artifact and output condition, complete applicable coverage,
and an upper uncertainty bound within the configured TAC limit. A
`FAIL` may use an independently conclusive lower-bound exceedance from
an authoritative, artifact-bound observation even if unrelated coverage
is incomplete. Otherwise the result is blocking `NOT_EVALUATED`.
Tool presence, test-patch agreement, and successful rasterization are
insufficient to mark evidence authoritative.

**Implementation and acceptance gate.** B4B is a design/qualification
boundary, not authorization to set authoritative or complete evidence
flags in production. Before any measurement adapter can produce TAC
`PASS` or `FAIL`, permanent tests shall cover output-profile mismatch,
spot colors, transparency/overprint, image color conversion, page
omissions, sampling limits, uncertainty, artifact mutation, and a
reproducible reference comparison. Where this cannot be demonstrated,
retain the measured sample as diagnostic information and return
`NOT_EVALUATED`. A professional preflight service remains an acceptable
alternative if Ghostscript cannot meet these gates.

---

## 5.9 MINIMUM_IMAGE_DPI

**STAGE 2 STATUS:** Effective image-DPI inspection of final PDF placements
is implemented. The earlier investigation below is retained as research
history; requirement evaluation must still report missing or
unsupported evidence explicitly.

**DECIDED — KEEP**

This is a printer/production-quality requirement, not a PDF/X-4
conformance requirement.

The meaningful measure is effective image resolution at the final
physical placement size, not merely resolution metadata stored in the
source image.

Example:

    source image width = 3000 pixels
    placed width       = 10 inches
    effective DPI      = 300

If the same image is placed at 15 inches:

    effective DPI      = 200

**FINDING**

Prince can control image-resolution interpretation and image placement,
but current research has not identified a documented Prince preflight
facility that reports or rejects every raster image based on a minimum
effective-DPI threshold.

**OPEN**

Determine how Family Book shall reliably evaluate effective image DPI
when the Production Profile defines `MINIMUM_IMAGE_DPI`.

No external dependency shall be selected until the remaining compliance
properties have also been reviewed.

**DECIDED**

The forthcoming Theme Image Assets implementation shall preserve enough
authoritative information for Production to evaluate effective image
resolution.

For raster image assets this shall include, directly or derivably:

- source asset identity;
- source pixel width;
- source pixel height;
- final physical placement width;
- final physical placement height.

Where Family Book possesses this information before rendering,
Production shall calculate effective image DPI from the authoritative
source and placement information rather than rediscovering it from the
finished PDF.

**FINDING**

The current publication implementation does not yet actively place
raster image assets. Theme properties already anticipate image assets,
but the image-placement implementation is planned after the current
Production Compliance work.

**DEFERRED**

Implementation of the effective-DPI validator is deferred until the
Theme Image Assets implementation provides actual raster-image
placement.

The Production compliance contract is defined now so that the future
Theme Image Assets implementation preserves the information required by
Production.

---

## 5.10 MINIMUM_LINE_WIDTH

**STAGE 2 STATUS:** Validate Family Book-controlled stroke widths using
authoritative Theme/Layout geometry. Externally introduced PDF strokes
may require separate evidence; raster imagery cannot be assessed as
vector stroke width merely from source metadata.

**DECIDED — KEEP**

This is a printer-specific production-quality requirement, not a
PDF/X-4 conformance rule.

Very thin strokes may be technically valid in PDF/X-4 while being
unreliable on a particular press or substrate.

Family Book already owns the geometry of important generated strokes,
especially family-tree relationship lines.

**FINDING**

Where Family Book owns the source geometry, minimum line width should be
validated from the authoritative Theme/Layout information where
possible rather than rediscovered from the generated PDF.

**OPEN**

Determine whether final-artifact inspection is also required for
strokes introduced through externally supplied graphics, SVG, images,
borders, or other content not fully represented by Family Book's own
line geometry.

**DECIDED**

Stroke geometry generated and controlled by Family Book shall be
validated from its authoritative Theme, Layout, Publisher, or other
source geometry before PDF generation wherever practical.

Production shall not rediscover a Family Book-controlled line width
from the finished PDF when the authoritative width is already known
before rendering.

**DECIDED**

`MINIMUM_LINE_WIDTH` applies to vector stroke geometry.

It shall not be applied to lines or visual features contained within a
raster image. Raster image production quality is governed separately
through image-resolution and related image requirements.

**FINDING**

Future Theme Image Assets may introduce externally supplied artwork.

If such assets support SVG or other vector content, they may contain
stroke geometry that is not generated directly by Family Book.

**OPEN**

When external vector assets are implemented, determine whether their
internal stroke widths shall be validated when the asset is installed,
when it is used in a publication, or through inspection of the final
PDF.

No final-PDF inspection tool shall be selected solely for this purpose
until the supported Theme Image Asset formats and their authoritative
information are defined.

### M04-03A — Family Book-Controlled Stroke Validation Contract

**Scope.** This contract governs vector strokes whose final geometry is
controlled by Family Book, initially relationship lines. It does not
assert coverage of externally supplied vector assets, printer marks,
or raster-image features. The unresolved external-vector inspection
question above remains open.

**Requirement.** The selected Production Profile supplies
`MINIMUM_LINE_WIDTH` as a decimal threshold in points (`pt`). A
missing or invalid threshold cannot establish a compliant result.
The checker must not silently modify Theme or Layout stroke widths to
satisfy the threshold.

**Evidence and artifact identity.** The producing Layout/Publisher
boundary must provide measured stroke widths in points and an explicit
coverage statement identifying which Family Book-generated stroke
classes were measured. Evidence must be captured for the exact
registered Production Artifact, or tied to its immutable generation
snapshot; re-reading mutable current Theme settings is insufficient.
The evidence record must retain the source/provenance, units, coverage,
and the registered artifact identity so later reevaluation remains
reproducible.

**Decision rules.** Where the requirement applies:

- `FAIL` when trustworthy evidence establishes that any covered
  Family Book-controlled vector stroke is thinner than the threshold.
  Include the offending width and its source in the finding.
- `PASS` only when valid, complete evidence for all applicable
  Family Book-controlled vector strokes establishes that none is below
  the threshold. An explicit, verified absence of applicable strokes
  may be reported as not applicable, without implying that external
  vector content was checked.
- `NOT_EVALUATED` when the requirement, artifact association, units,
  coverage, or measurements are missing, invalid, or insufficient to
  establish either outcome. Do not infer a pass from an empty or
  partial measurement list.

**Boundary.** A result limited to Family Book-controlled strokes must
be labeled with that scope. It must not be presented as full final-PDF
line-width compliance while external vector content remains
unexamined. The application service and compliance checker must use
recorded evidence rather than recalculate from the current Theme.

**Implementation sequence.** First verify the provenance and
completeness contract at the Layout/Publisher boundary; then implement
checker evaluation and permanent regression tests for pass, fail,
missing evidence, partial coverage, invalid units, and changed Theme
settings after artifact generation. Do not add a PDF inspection
dependency solely to evaluate Family Book-owned stroke geometry.

---

## 5.11 TRANSPARENCY_POLICY

**STAGE 2 STATUS:** Preserve the V1 controlled policy and final-PDF
inspection semantics defined below. Inspection observations and policy
comparison are distinct operations; PDF/X-4 does not itself prohibit
live transparency.

**DECIDED --- KEEP**

PDF/X-4 permits live transparency.

Family Book shall therefore not treat transparency as inherently
non-compliant merely because the target is PDF/X-4.

A Production Profile may impose a stricter printer-specific transparency
policy where required.

### Controlled Values

Version 1 defines the following controlled values:

    ALLOW_LIVE
    PROHIBIT

`ALLOW_LIVE` means that live transparency is permitted in the final
Production artifact. It does not require transparency to be present.

`PROHIBIT` means that the final Production artifact shall contain no
live transparency. Detection of live transparency under this policy is
a blocking Production compliance failure.

Family Book shall not define `FLATTEN` as a transparency policy.
Transparency flattening is a transformation of publication content,
not merely a compliance decision, and may introduce rasterization,
color changes, visual artifacts, or loss of device independence.

Family Book shall not automatically flatten, remove, or otherwise
rewrite live transparency as a general-purpose preflight correction.

### Final-Artifact Inspection

**DECIDED**

A `PROHIBIT` policy requires final-artifact inspection because the
authoritative question is whether live transparency exists in the
generated PDF.

Controlled experiments with Prince 16.2 PDF/X-4 output demonstrated
that live transparency may be represented using PDF transparency
constructs including:

- non-stroking alpha through `/ca` values below `1`;
- soft masks through `/SMask`;
- transparency groups through `/Group` with `/S /Transparency`.

PDF transparency may occur inside nested Form XObjects or other nested
resource structures. Inspection shall therefore not be limited to the
top-level page resource dictionary.

The Version 1 artifact inspector shall recognize, where encountered:

- `/ca` values below `1`;
- `/CA` values below `1`;
- `/SMask` values other than `/None`;
- transparency groups identified by `/Group /S /Transparency`;
- non-normal blend modes identified through `/BM`.

The inclusion of `/CA` and `/BM` in the inspection contract does not
assert that the current Family Book HTML/CSS rendering path necessarily
generates those constructs. They are recognized because they are
standard PDF transparency state that may occur in a final artifact,
including content introduced through supported external resources.

Inspection shall recursively traverse relevant resource and Form
XObject structures where transparency state may occur.

### Compliance Semantics

When `TRANSPARENCY_POLICY = ALLOW_LIVE`, detected live transparency
shall not by itself produce a Production compliance failure.

When `TRANSPARENCY_POLICY = PROHIBIT`:

- no detected live transparency produces `PASS`;
- detected live transparency produces `FAIL`;
- absence of sufficient inspection evidence produces `NOT_EVALUATED`.

A `FAIL` or mandatory `NOT_EVALUATED` under `PROHIBIT` blocks Production
approval.

Family Book shall not infer that successful PDF/X-4 generation proves
the absence of live transparency.

### Research Evidence

Prince 16.2 successfully generated PDF/X-4 containing live transparency.

A controlled CSS alpha probe produced an ExtGState containing:

    /ca = 0.5000

A controlled SVG mask probe produced:

    /SMask

and a nested Form XObject containing:

    /Group
        /S /Transparency

A CSS `mix-blend-mode` probe was not usable because Prince 16.2 reported
that property as unsupported. No conclusion about Prince-generated
blend modes is therefore drawn from that probe.

---

## 5.12 OVERPRINT_POLICY

**STAGE 2 STATUS:** Final-PDF graphics-state overprint inspection has
been demonstrated and incorporated into inspection research. The
compliance evaluator must apply the selected printer policy, including
explicit treatment of white overprint; incomplete policy evidence is
not an automatic PASS. Historical OPEN statements below are superseded
where they ask whether inspection is feasible.

**DECIDED — KEEP, SEMANTICS TO BE REFINED**

Overprint determines whether an object's ink prints over underlying ink
rather than knocking it out.

Overprint behavior can be important for press registration and for the
appearance of text and graphics.

It is not a universal PDF/X-4 requirement.

**OPEN**

Define the controlled values of `OVERPRINT_POLICY`, determine what
Prince can explicitly generate, and determine whether final-artifact
inspection is required to detect unexpected overprint behavior.

**DECIDED**

Family Book shall not enable or impose global overprint behavior merely
to satisfy PDF/X-4.

PDF/X-4 permits overprint behavior but does not require Family Book to
apply overprint globally.

Overprint shall be explicit and controlled only where required by the
selected printing condition, printer requirement, or Production Profile.

**DECIDED**

`OVERPRINT_POLICY` is therefore a printer-specific or
production-specific requirement rather than a general PDF/X-4
conformance requirement.

Normal Family Book content shall not acquire overprint behavior
implicitly as a side effect of production rendering.

**FINDING**

Overprint affects the interaction between objects and printing
separations and can materially change the printed result.

Consequently, accidental or unexpected overprint is a legitimate
Production preflight concern.

**OPEN**

Define the controlled vocabulary for `OVERPRINT_POLICY` after the
supported Family Book color model, spot-color behavior, and relevant
production elements are established.

**OPEN**

Determine whether final-artifact preflight must inspect PDF graphics
states for unexpected or prohibited overprint behavior.

No final-PDF inspection implementation shall be selected until this
requirement is considered together with the other final-artifact
inspection requirements.

### M04-02A — Controlled Overprint Policy Contract

**M04-02A DECISION — POLICY CONTRACT; IMPLEMENTATION PENDING**

`OVERPRINT_POLICY` remains an `OVERPRINT`-group `ENUM` in the Production
Property Catalog. Its controlled vocabulary is:

| Value | Required interpretation |
| --- | --- |
| `PROHIBIT` | No effective overprinting painting operation is permitted in the retained PDF. |
| `CONTROLLED` | Overprinting is permitted only for explicitly authorized operations, with verifiable authorization evidence bound to the applicable output. |
| `REQUIRE` | Explicitly identified operations must overprint; the required operation set and corresponding evidence must be defined by the selected printing condition. |

The policy is evaluated against the **registered final PDF**, not an
unretained intermediate output or the presence of a graphics-state key
alone. An active overprint flag does not establish that an operation
actually paints, nor does it establish that the operation was authorized.

**White overprint safety rule:** An effective overprinting operation
painting white or a zero-ink color is a potentially disappearing-content
hazard. It must never be silently accepted as an ordinary permitted
operation. When conclusively detected without an applicable, explicit
and independently verifiable exception, it produces a blocking `FAIL`.
When color interpretation or effective painting behavior cannot be
established, the result is `NOT_EVALUATED`, not `PASS`. The contract does
not assume that all color spaces or white representations can be
classified using simple component equality.

**Evaluation outcomes and evidence:**

- `PROHIBIT`: `PASS` only when inspection coverage is sufficient to
  establish no effective overprinting painting operations; confirmed
  prohibited overprint is `FAIL`.
- `CONTROLLED`: `PASS` only when all effective overprint operations are
  accounted for by verifiable authorization evidence and the white
  overprint safety rule is satisfied. Missing authorization evidence
  cannot yield `PASS`.
- `REQUIRE`: `PASS` only when the required operation set is known, every
  required operation is verified to overprint, and the white overprint
  safety rule is satisfied. Without a declared required operation set,
  the checker cannot assert `PASS`.
- In any policy, incomplete or unsupported inspection evidence yields
  `NOT_EVALUATED` unless conclusive prohibited behavior already supports
  `FAIL`. Absence of an inspection result is not proof of no overprint.

**Implementation boundary:** Existing final-PDF inspection observations
may support `PROHIBIT` decisions. `CONTROLLED` and `REQUIRE` require
additional authorization/required-operation evidence that the current
inspection model alone does not provide. Until such evidence is defined
and implemented, the checker shall not manufacture a successful result
for those policies. This subsection defines semantics; it does not claim
that the checker currently enforces them.


### M04-04A — White-Overprint Evidence and Coverage Contract (Proposed)

**STATUS: APPROVED — DESIGN CONTRACT ONLY; NO CATALOG OR IMPLEMENTATION CHANGE.**

**Purpose and boundary.** This contract refines the white-overprint safety
rule in M04-02A. It concerns effective painting in the exact evaluated PDF;
PDF graphics-state flags by themselves do not prove that ink is painted.
It does not redefine `OVERPRINT_POLICY` or assert comprehensive inspection
coverage. Candidate-PDF acceptance and registered-final-PDF evaluation must
bind observations to their respective exact PDF bytes.

**Evidence requirements.** A white-overprint assessment shall identify:

1. The evaluated PDF identity (SHA-256), evidence source, and inspection
   scope, including any unsupported operators, resources, or color spaces.
2. For each supported painting operation, its effective stroking or
   nonstroking overprint state, whether it actually paints, and its
   interpreted ink/color result under the applicable color model.
3. Whether the operation is conclusively zero-ink/white, conclusively
   non-white, or indeterminate; a zero-component comparison is not a
   universal color-space interpretation.
4. Any claimed exception, independently verifiable authorization, and
   its binding to the operation and exact artifact. An exception is not
   inferred from `CONTROLLED` or `REQUIRE` alone.
5. An explicit coverage statement sufficient to distinguish "no observed
   hazard" from "all applicable operations evaluated."

**Evaluation precedence.** For the white-overprint safety assessment:

| Outcome | Required evidence |
| --- | --- |
| `FAIL` | At least one conclusively effective zero-ink/white overprinting paint operation without a valid, independently verifiable exception. This remains a blocking finding even when other operations are unsupported. |
| `PASS` | Complete applicable painting-operation and color interpretation coverage, no unexcepted white-overprint hazard, and any exceptions independently verified. |
| `NOT_EVALUATED` | Missing or mismatched artifact binding, unknown effective painting behavior, unsupported color interpretation, incomplete coverage, or unverifiable exceptions, unless a conclusive `FAIL` already applies. |

**Policy interaction.** White-overprint safety is an additional constraint
on all three `OVERPRINT_POLICY` values. `PROHIBIT` already forbids all
effective overprint; `CONTROLLED` and `REQUIRE` do not implicitly waive
white-overprint safety. A dedicated `WHITE_OVERPRINT_POLICY` property is
**not** introduced by this amendment. The Production Property Catalog and
its allowed values require a separate, explicit decision under FB-10300
§16 before any new property is implemented.

**Acceptance obligations for subsequent implementation.** Permanent
verification shall cover: conclusive hazardous white overprint; confirmed
safe overprint; incomplete painting-operator coverage; unsupported color
space; non-painting overprint state; missing/mismatched artifact identity;
exception with and without independently verifiable authorization; and
precedence of conclusive `FAIL` over other indeterminate observations.
A real-PDF probe must confirm only the operators and color models it
actually exercises, not claim general coverage from a limited sample.

**Scope limitation.** This section defines a proposed evidence contract.
It does not establish that the current PDF inspector provides complete
painting-operation coverage, nor that white-overprint compliance is
implemented or accepted.

---

## 5.13 FONT_EMBEDDING_POLICY

**DECIDED — KEEP**

Font embedding is directly relevant to controlled PDF production and
PDF/X generation.

Prince shall be responsible for embedding fonts as required by the
selected PDF/X output profile.

Family Book shall treat Prince generation/profile failures as Production
evidence rather than assuming successful embedding without evidence.

---

## 5.14 PREFLIGHT_PROFILE_REFERENCE

**STAGE 2 DECISION:** This property is an optional external professional
preflight integration reference, not the source of Family Book's
intrinsic technical requirements. External preflight is required only
when the applicable readiness rules demand it; no commercial product
or proprietary profile is universally mandatory. Earlier V1 catalog
uncertainty below is retained as historical research.

**OPEN — UNDER REVIEW**

The existing property appears capable of identifying an external
preflight profile.

Family Book shall not make a proprietary preflight profile or commercial
preflight product mandatory.

The Family Book `ProductionProfile` already defines the authoritative
technical requirements against which Family Book must evaluate its
production output.

A printer-supplied or third-party preflight profile may later be
supported as optional supplementary validation evidence.

Before implementation, determine whether
`PREFLIGHT_PROFILE_REFERENCE`:

1. remains as an optional external integration reference;
2. is redefined more generally; or
3. is unnecessary in Version 1.

**DECIDED**

The Family Book `ProductionProfile` is the authoritative specification
of the production requirements that Family Book itself shall evaluate.

`PREFLIGHT_PROFILE_REFERENCE` shall therefore not identify a mandatory
Family Book preflight engine and shall not create a dependency on a
particular commercial product.

**DECIDED**

Where a printer or production provider supplies an external preflight
profile, that profile may be retained as supplementary production
information or evidence.

Such an external profile does not replace the Family Book
`ProductionProfile`.

Family Book shall remain capable of performing its defined core
Production compliance workflow without requiring a commercial
preflight product.

**OPEN**

Determine whether `PREFLIGHT_PROFILE_REFERENCE` should remain in the
V1 Production Property Catalog as an optional reference to an external
printer-supplied preflight specification.

If no concrete V1 workflow requires such an external reference, the
property may be deferred rather than given artificial semantics.

---

## 5.15 HUMAN_APPROVAL_REQUIRED

**STAGE 2 DECISION:** Human approval, where required, is recorded for
an already registered immutable artifact after applicable technical
and external preflight checks. It contributes to derived readiness;
it does not create or change the controlled artifact.

**DECIDED — KEEP**

This is a Family Book Production workflow requirement.

It is not a PDF/X-4 requirement and is not a Prince responsibility.

A technically compliant PDF does not automatically become an approved
Production Artifact.

Where `HUMAN_APPROVAL_REQUIRED` is true, a human approval step shall be
required after technical validation/preflight and before final controlled
artifact approval.

Human review may identify semantic or visual problems that technical
preflight cannot determine, including incorrect content, undesirable
page breaks, unexpected blank pages, image cropping, genealogy/layout
problems, or other publication-quality concerns.

---

# 6. Production Finding Vocabulary

**STAGE 2 ALIGNMENT:** The V1 `PASS` / `FAIL` / `NOT_EVALUATED`
status vocabulary in §6.6 and separate severity and blocking rules
remain authoritative. Technical findings are associated with immutable
artifact identity upon controlled persistence and retained as evidence;
later evaluations must not silently overwrite historical evidence.
External professional preflight runs and human approval are distinct
lifecycle records, not intrinsic findings. The technical compliance
result is not itself `READY`: readiness additionally requires all
applicable conditional checks and approvals. The transient checker
contract described below is preserved; registration order for the
controlled workflow is governed by §2.1 and §7.

## 6.1 Purpose

Production compliance evaluation shall produce structured findings.

A Production Finding records the result of evaluating one identifiable
Production requirement.

The finding is a transient domain result when first produced by the
Production Compliance Checker.

It shall not require a persistent Production Artifact to exist at the
time the compliance evaluation is performed.

Persistence of findings and their association with a controlled
Production Artifact occur later in the Production workflow.


## 6.2 Production Finding

A Production Finding shall contain:

- `source`
- `requirement_code`
- `severity`
- `status`
- `message`
- `blocks_approval`


## 6.3 Finding Source

`source` identifies the class of technical evaluation that produced the
finding.

Permitted V1 values are:

- `VALIDATION`
- `PREFLIGHT`

`VALIDATION` is used for findings concerning the validity or required
technical structure of the generated artifact.

`PREFLIGHT` is used for findings produced by evaluating the artifact
against Production Profile requirements.


## 6.4 Requirement Code

`requirement_code` identifies the requirement being evaluated.

Where the finding corresponds to a Production Profile property, the
Production Profile property key shall be used directly.

Examples include:

- `PDF_STANDARD`
- `FINISHED_WIDTH`
- `FINISHED_HEIGHT`
- `BLEED_TOP`
- `ICC_PROFILE_REFERENCE`
- `FONT_EMBEDDING_POLICY`

Artifact-level requirements that do not correspond directly to a
Production Profile property shall use a stable Family Book requirement
code.

The controlled V1 artifact-validation requirement codes are:

- `PDF_ENCRYPTION`
- `PDF_EMBEDDED_FILES`
- `PDF_ACROFORM`
- `PDF_JAVASCRIPT`
- `PDF_DOCUMENT_ACTIONS`
- `PDF_COLLECTION`
- `PDF_MULTIMEDIA`
- `PDF_TRANSFER_FUNCTIONS`
- `PDF_ALTERNATE_IMAGES`
- `PDF_OUTPUT_INTENT`
- `PDF_EMBEDDED_ICC`

These codes identify structural validation requirements of the finished PDF
artifact and are independent of Production Profile property codes.

These codes identify structural validation requirements of the finished PDF
artifact and are independent of Production Profile property codes.

Annotation validation shall use a separately defined requirement once the
permitted and prohibited annotation semantics have been established.


## 6.5 Severity

`severity` expresses the significance of the finding.

Permitted V1 values are:

- `INFO`
- `WARNING`
- `ERROR`

`INFO` records evidence or a successful evaluation that does not require
corrective action.

`WARNING` records a condition requiring attention but which does not by
itself make technical compliance fail.

`ERROR` records a failed mandatory requirement.


## 6.6 Finding Status

`status` records the outcome of evaluating the requirement.

Permitted V1 values are:

- `PASS`
- `FAIL`
- `NOT_EVALUATED`

`PASS` means sufficient authoritative evidence exists and the requirement
was satisfied.

`FAIL` means sufficient authoritative evidence exists and the requirement
was not satisfied.

`NOT_EVALUATED` means the requirement could not be authoritatively
evaluated by the current Production Compliance implementation.

`NOT_EVALUATED` shall never be silently treated as `PASS`.


## 6.7 Approval Blocking

`blocks_approval` is a Boolean value indicating whether the finding
prevents the candidate artifact from proceeding to Production approval.

A failed mandatory requirement shall block approval.

A successful informational finding shall not block approval.

A `NOT_EVALUATED` finding shall block approval when the unevaluated
requirement is mandatory for the applicable Production Profile.

This field records the technical consequence of the finding. It does not
represent human approval itself.


## 6.8 Compliance Result

The Production Compliance Checker shall return a
`ProductionComplianceResult`.

The result shall contain:

- the complete ordered set of Production Findings;
- an overall technical compliance result.

The overall technical compliance result is `PASSED` only when no finding
blocks approval.

Otherwise the overall technical compliance result is `FAILED`.

Human approval status is not part of the technical compliance result.


## 6.9 Persistence Boundary

The Production Compliance Checker operates independently of Production
Artifact persistence.

A transient Production Finding therefore shall not contain a
`production_artifact_id`.

When the Production workflow records the candidate as a persistent
Production Artifact, the resulting findings may then be persisted in the
`production_finding` table and associated with that
`production_artifact_id`.

The persistent database representation may therefore contain persistence
identity and audit fields that are intentionally absent from the transient
domain finding.


## 6.10 V1 Decision

The Production Finding vocabulary is fixed for V1 as:

**Source**

- `VALIDATION`
- `PREFLIGHT`

**Severity**

- `INFO`
- `WARNING`
- `ERROR`

**Status**

- `PASS`
- `FAIL`
- `NOT_EVALUATED`

This closes the Production Finding vocabulary decision required before
implementation of the Production Compliance Checker.

---

# 7. Approval and Artifact Boundary

**DECIDED**

The controlled production workflow shall preserve these distinct steps:

    candidate PDF/X-4
        ↓
    controlled artifact registration (immutable bytes + SHA-256)
        ↓
    PDF Artifact Inspection
        ↓
    Production Compliance Evaluation
        ↓
    external professional preflight (when required)
        ↓
    human visual approval (when required)
        ↓
    derived readiness: READY / NOT_READY / NOT_EVALUATED

Rendering alone does not register an artifact. Registration alone does
not establish compliance or readiness. Approval does not create or
modify the artifact. New PDF bytes require a new SHA-256 identity and
applicable evidence; supersession remains separate from readiness.
---

# 8. Current Responsibility Model

**STAGE 2 — RESPONSIBILITY AND COVERAGE**

| Requirement or operation | Responsible component | Coverage / qualification |
|---|---|---|
| PDF/X-4 candidate generation | Prince Renderer | Generation does not independently certify PDF/X-4 |
| Finished dimensions, page boxes, bleed representation | Family Book / Prince generation; PDF Artifact Inspector; Compliance Evaluator | Final-PDF geometry inspection implemented; artwork bleed coverage is a separate question |
| Mixed orientation | Family Book source policy and compliance evaluation | Profile-specific |
| Printer marks | Prince generation; applicable evidence validation | Printer-specific, not universal PDF/X-4 |
| ICC selection and resource checksum | Family Book resource control; Prince | Inspector observes output intent and embedded ICC evidence |
| PDF structure, font embedding, transparency, overprint, effective image DPI | PDF Artifact Inspector | Observations are evaluated against the selected requirements; not all policies fully enforced |
| Minimum Family Book-controlled line width | Theme/Layout source validation | External content may require separate inspection |
| Total ink coverage | Authoritative final-output evidence + Compliance Evaluator | Evaluation mechanism remains an implementation/verification gap |
| Technical requirement comparison | Production Compliance Evaluator | Normalized `PASS` / `FAIL` / `NOT_EVALUATED` |
| External professional preflight | External validation integration | Conditional; independent from intrinsic findings |
| Human visual approval | Separate approval process | Conditional, artifact-specific |
| Production Readiness | Readiness determination | `READY` / `NOT_READY` / `NOT_EVALUATED`; never inferred from generation alone |

Property meaning and classification remain governed by the Production
Property Catalog. Implemented inspection must not be mistaken for
complete requirement enforcement.
---

# 9. Immediate Open Questions

**STAGE 2 STATUS:** These headings preserve the original research
questions. §9.1 and §9.2 are partially resolved through the final-PDF
Inspector and established generation/inspection/evaluation boundaries.
§9.3 is resolved for initial tooling through `pikepdf`; further tools
require demonstrated gaps. §9.4 has structural evidence but does not
justify independent PDF/X-4 certification. §9.5 has an established V1
finding vocabulary (§6), while lifecycle persistence and readiness
integration must be verified against FB-10300. The original research
prompts below are historical, not instructions to restart completed work.

The next Production Compliance research shall address the following
questions before implementation.

## 9.1 Final PDF Inspection

Determine which requirements genuinely require inspection of the
finished PDF rather than validation from Family Book's authoritative
source data or Prince's generation result.

Priority examples:

- effective image DPI;
- page boxes and physical dimensions;
- bleed representation;
- externally supplied thin strokes;
- overprint behavior;
- printing-condition/ink-coverage evidence.

## 9.2 Prince Capability Boundary

For each remaining Production property, determine whether Prince can:

1. enforce it during generation;
2. report sufficient evidence of it;
3. neither enforce nor report it reliably.

Only category 3 justifies investigation of additional preflight tooling.

## 9.3 Open-Source Preflight Capability

After the Prince capability boundary is complete, determine whether a
small open-source inspection layer is required.

No tool shall be adopted before the exact missing requirements are
known.

## 9.4 PDF/X-4 Conformance Evidence

Determine what evidence Family Book shall retain to support the claim
that an artifact was generated as PDF/X-4 and whether independent
post-generation conformance validation is required.

Family Book shall not claim independent PDF/X-4 certification unless the
implemented validation process actually establishes it.

## 9.5 Finding Vocabulary and Approval Rules

Define the controlled Version 1 Production Finding severities, blocking
rules, and approval transitions.

---

# 10. Decisions Explicitly Deferred

**STAGE 2 RECONCILIATION:** The historical list below records the
original research checkpoint; its blanket "not yet approved" status no
longer applies. Effective-DPI and overprint inspection mechanisms are
implemented or technically demonstrated; V1 finding vocabulary is
established in §6. External preflight is conditional rather than
universally mandatory. Additional PDF tools, commercial engines and
independent TAC calculation remain deferred absent demonstrated need.
White-overprint policy enforcement and complete TAC evidence remain
explicit verification/implementation gaps. FB-10300 governs current
readiness decisions.

The following are not yet approved implementation decisions:

- adoption of qpdf;
- adoption of MuPDF/mutool;
- adoption of ExifTool;
- adoption of veraPDF;
- adoption of any commercial preflight engine;
- mandatory external preflight profiles;
- independent Family Book total-ink-coverage calculation;
- the final effective-DPI inspection mechanism;
- the final overprint inspection mechanism;
- the final Version 1 Production Finding vocabulary.

These matters remain subject to further FB-10000 Production Compliance
research.

---

# 11. Current Checkpoint

**HISTORICAL CHECKPOINT:** The numbered checkpoint immediately below
records the state at the start of Production Compliance research and
is not the current project status. In particular, the assertion that
no compliance code existed is historical. The subsequent §11.1–§11.7
research and implementation evidence must be read alongside FB-10300,
which is authoritative for current Production Readiness architecture.

At this checkpoint:

1. FB-9300 Publisher Web Integration has been completed, merged into
   `main`, and pushed.
2. Branch `fb-10000-production-compliance` has been created from the
   completed `main`.
3. No Production Compliance implementation code has been started on the
   new branch.
4. The existing FB-10000 Production architecture and current Production
   Property Catalog have been inspected.
5. PDF/X-4 conformance, Production Profile preflight, and human approval
   have been established as separate compliance levels.
6. Prince remains the primary PDF/X-4 producer.
7. No mandatory commercial preflight dependency will be introduced.
8. Additional open-source tooling will be considered only after a
   specific unmet validation requirement is demonstrated.
9. The existing Production Property Catalog has been classified, with
   unresolved properties explicitly marked OPEN.
10. The next research phase is final-artifact inspection and the precise
    Prince capability boundary.

## 11. Final-Artifact Compliance Evidence

### 11.1 PDF/X-4 Generation Evidence

**DECIDED**

Prince is the primary PDF/X-4 producer for Family Book.

When producing a controlled PDF/X-4 candidate, Family Book shall request
the PDF/X-4 profile explicitly and shall configure Prince so that PDF
profile errors cause generation failure.

Successful Prince PDF/X-4 generation constitutes authoritative
generation evidence.

Production shall retain the relevant Prince execution result and PDF
profile diagnostics as Production evidence.

**DECIDED**

Successful Prince generation alone shall not constitute sufficient
evidence for approval of a controlled Production Artifact.

Generation evidence and final-artifact evidence are separate concerns.

The Production workflow therefore distinguishes:

    Production Profile
            ↓
    Prince PDF/X-4 generation
            ↓
    Generation Evidence
            ↓
    Candidate PDF
            ↓
    Final-Artifact Inspection
            ↓
    Production Findings
            ↓
    Production Approval

**FINDING**

Family Book shall not describe its own limited artifact inspection as a
complete independent ISO 15930-7 validator unless the implementation
actually provides comprehensive validation against that standard.

The purpose of the Family Book final-artifact inspector is to establish
explicit, auditable evidence about the finished artifact and the
Production requirements that Family Book controls.

Formal comprehensive PDF/X validation remains conceptually distinct
from Family Book artifact-evidence inspection.

### 11.2 Output Intent and ICC Evidence

**DECIDED**

`ICC_PROFILE_REFERENCE` identifies the controlled ICC resource selected
by the Production Profile.

`ICC_PROFILE_CHECKSUM` establishes the identity and integrity of that
controlled source resource before rendering.

Family Book shall verify the controlled ICC resource before supplying it
to Prince.

**DECIDED**

For PDF/X-4 complete exchange, the required Output Intent ICC profile
shall be embedded in the finished PDF.

Final-artifact inspection shall therefore establish that:

- the required Output Intent exists;
- an ICC profile is embedded where required by the selected PDF/X
  standard;
- the embedded profile corresponds to the controlled ICC resource
  selected by the Production Profile.

Merely establishing that some Output Intent exists is insufficient when
the Production Profile identifies a specific controlled printing
condition.

**FINDING**

ICC resource provenance should survive rendering.

The Production evidence chain is therefore:

    Controlled ICC Resource
            ↓
    Reference + Checksum Verification
            ↓
    Prince
            ↓
    PDF Output Intent
            ↓
    Final-Artifact Inspection
            ↓
    ICC Correspondence Evidence

**OPEN**

The exact method used to establish correspondence between the controlled
source ICC profile and the ICC profile embedded in the PDF remains to be
determined.

Family Book shall not assume that the checksum of the raw embedded PDF
stream must equal the checksum of the original ICC file until it has
been established that Prince preserves the ICC profile bytes unchanged.

The implementation may instead require comparison of extracted profile
content or authoritative ICC profile identity information.

### 11.3 Font Evidence

**DECIDED**

For a PDF/X-4 Production Profile, every font used by the finished
artifact shall be embedded in the PDF.

Font subsetting is acceptable where permitted by PDF/X, provided that
the subset contains the glyphs required by the document.

Prince is responsible for embedding or subsetting fonts during PDF
generation.

**DECIDED**

Successful Prince PDF/X-4 generation constitutes generation evidence
for font handling, but Production shall independently establish from
the finished PDF that every font used by the artifact is embedded.

The evidence chain is therefore:

    Theme / Controlled Font Resource
            ↓
    Resource Validation
            ↓
    Prince
            ↓
    Font Embedding / Subsetting
            ↓
    Candidate PDF
            ↓
    Final-Artifact Inspection
            ↓
    Font Embedding Evidence

**DECIDED**

Where Family Book controls the source font resource, the intended font
shall be validated before rendering wherever practical.

Production shall not rely exclusively on final-PDF inspection to
discover a missing, unavailable, or incorrectly selected Family Book
font.

**FINDING**

Font embedding compliance and font provenance are related but distinct
requirements.

Font embedding establishes that the finished PDF is self-contained with
respect to the fonts it uses.

Font provenance establishes that the intended Family Book font resource
was actually selected during publication rendering.

**OPEN**

Determine the amount of font identity information that shall be retained
as Production evidence.

Candidate evidence may include:

- PDF font name;
- embedded status;
- subset status;
- font type;
- correspondence with the expected controlled font resource.

Byte-for-byte checksum equality between the original font file and an
embedded PDF font program shall not be required because PDF generators
may legitimately subset or otherwise package embedded fonts.

### 11.4 PDF/X Identification and Metadata Evidence

**DECIDED**

The finished Production candidate shall be inspected for its PDF/X
identification.

Production shall establish that the PDF/X identification contained in
the artifact corresponds to the `PDF_STANDARD` required by the selected
Production Profile.

Family Book shall not infer final-artifact PDF/X identification solely
from the options supplied to Prince.

**DECIDED**

Final-artifact inspection shall establish the presence and validity of
the PDF/X trapping-status information required by the applicable PDF/X
standard.

Trapping status is metadata describing whether trapping has been
performed.

This requirement does not imply that Family Book itself shall perform
trapping.

**DECIDED**

PDF/X compliance metadata and Family Book publication metadata are
separate concerns.

The Production compliance inspector shall initially evaluate only the
metadata required to establish the defined PDF/X and Production
evidence.

Additional metadata such as publication authorship, copyright,
genealogy version, printer information, or archival description shall
not be introduced into the compliance contract unless separately
required by Family Book architecture or a Production Profile.

**FINDING**

The evidence chain is:

    Production Profile
        PDF_STANDARD
            ↓
    Prince PDF/X Generation
            ↓
    Candidate PDF
            ↓
    PDF/X Identification
    + Trapping Status
            ↓
    Final-Artifact Evidence

Generation configuration and artifact identification shall both be
retained as evidence so that Production can distinguish what was
requested from what was actually produced.

### 11.5 V1 Final-Artifact Inspection Contract

**DECIDED**

Family Book Production shall perform explicit inspection of the finished
PDF candidate.

The purpose of this inspection is to establish auditable evidence about
the artifact that was actually produced.

The V1 inspection contract is divided into PDF/X evidence and
Production Profile evidence.

#### PDF/X Evidence

The inspector shall establish, where applicable to the selected PDF/X
standard:

- PDF/X identification and declared conformance;
- required trapping-status information;
- presence of the required Output Intent;
- presence of the required embedded ICC profile;
- embedding of all fonts used by the artifact;
- absence of encryption or password protection;
- absence of prohibited external graphics dependencies;
- absence of prohibited embedded files;
- absence of prohibited form fields or JavaScript;
- absence of prohibited multimedia or 3D content;
- compliance of relevant annotations with PDF/X restrictions;
- absence of prohibited transfer functions;
- absence of prohibited alternate images;
- consistency of spot-color definitions where spot colors are used;
- validity of required page-box relationships.

**FINDING**

This list defines the minimum artifact evidence that Family Book intends
to establish in V1.

It shall not be described as exhaustive ISO PDF/X validation unless the
implemented validator is demonstrated to provide comprehensive
conformance validation against the applicable ISO standard.

#### Production Profile Evidence

Final-artifact inspection shall additionally establish those Production
Profile requirements whose authoritative truth exists in, or must be
confirmed against, the finished PDF.

These include:

- actual `MediaBox`;
- actual `TrimBox`;
- actual `BleedBox`;
- required finished dimensions;
- required bleed dimensions;
- Output Intent presence;
- correspondence of the embedded ICC profile with the controlled
  Production ICC resource;
- font embedding;
- other final-artifact requirements explicitly defined by the selected
  Production Profile.

Other Production requirements shall be validated at their earliest
authoritative point where possible.

Examples include:

- effective image resolution from source pixel dimensions and final
  physical placement;
- Family Book-controlled vector line width from Theme or Layout
  geometry;
- controlled resource identity before rendering.

Requirements whose reliable evaluation inherently depends on the final
rendered artifact may require additional final-PDF inspection.

Examples currently include or may include:

- total ink coverage;
- unexpected or prohibited overprint behavior;
- externally supplied vector content.

Their exact inspection mechanisms remain separately defined or open.

#### Bleed Distinction

**DECIDED**

PDF/X conformance and Family Book bleed requirements shall remain
distinct.

PDF/X may constrain the validity and relationship of page boxes without
requiring a particular printer-specific bleed dimension.

A Production Profile may independently require a specific bleed, for
example:

    BLEED_TOP: 3
    BLEED_RIGHT: 3
    BLEED_BOTTOM: 3
    BLEED_LEFT: 3

In that case Production shall establish both:

1. that the PDF page-box structure is valid; and
2. that the actual artifact contains the bleed required by the selected
   Production Profile.

#### Evidence Principle

**DECIDED**

Production shall validate each requirement at the earliest authoritative
point while retaining final-artifact verification wherever the
requirement concerns the artifact that will actually be delivered.

Family Book shall not unnecessarily rediscover information from the PDF
when it already owns authoritative source information.

Conversely, Family Book shall not treat requested renderer settings as
proof of final-artifact properties when those properties can and should
be verified from the resulting PDF.

### 11.6 Final-PDF Inspection Technology

**FINDING**

No investigated non-commercial tool shall be treated merely by its
selection as a complete formal PDF/X-4 validator.

The Family Book V1 requirement is narrower and explicit:

- inspect the finished PDF object model;
- establish the artifact evidence defined by this document;
- create auditable Production Findings;
- avoid introducing a mandatory commercial preflight dependency.

**FINDING**

`qpdf` provides strong PDF structural validation and low-level PDF
processing capabilities.

It is useful for establishing structural integrity but is not by itself
a complete print-production or PDF/X-4 preflight engine.

Family Book shall therefore not define its Production compliance
architecture around the `qpdf` command-line executable alone.

**FINDING**

MuPDF provides extensive inspection capabilities for PDF objects,
resources, fonts, images, page geometry, and related structures.

The `mutool` command-line utilities could expose much of the information
required by Production.

Using `mutool` as the primary Production inspection interface would,
however, introduce subprocess execution and parsing of command-line
output into the Python Production subsystem.

This is not preferred where an appropriate programmatic Python
interface is available.

**FINDING**

PyMuPDF provides a Python interface to MuPDF and exposes substantial
high-level document, page, font, image, annotation, and resource
inspection functionality.

It remains a possible supplementary implementation option where its
higher-level inspection capabilities provide a demonstrated advantage.

It is not currently selected as the primary V1 artifact inspector.

**FINDING**

`pikepdf`, backed by qpdf, provides direct programmatic Python access to
the PDF object model.

This is architecturally well aligned with the V1 inspection contract
because Production needs controlled access to PDF dictionaries, arrays,
streams, page objects, metadata, resources, Output Intents, ICC
profiles, fonts, annotations, embedded-file structures, encryption
state, and related artifact information.

Using a Python object-model interface also avoids making textual
command-line output an internal Production subsystem contract.

**DECIDED**

`pikepdf` is the leading implementation candidate for the Family Book
V1 final-artifact evidence inspector.

It is not yet adopted as a permanent Production dependency.

Before adoption, Family Book shall perform a focused technology-
validation probe against a real Prince-generated Family Book PDF/X-4
artifact.

The probe shall determine whether `pikepdf` can reliably expose at
least:

- `MediaBox`;
- `TrimBox`;
- `BleedBox`;
- PDF/X identification metadata;
- trapping-status information;
- Output Intent dictionaries;
- embedded ICC profile data;
- font dictionaries and embedding information;
- encryption state;
- embedded-file structures;
- annotations and other PDF structures required by the V1 inspection
  contract.

**DECIDED**

No additional PDF inspection tool shall be introduced unless a
requirement in the V1 inspection contract is demonstrated to be
unreliably or impractically obtainable through the selected primary
inspection mechanism.

Tool selection shall follow requirements.

Requirements shall not be invented to justify tools.

**OPEN**

The pikepdf technology-validation probe may demonstrate one of three
outcomes:

1. pikepdf satisfies the required V1 artifact-inspection contract and
   can be adopted as the primary inspector;
2. pikepdf satisfies the core contract but a specific additional
   capability requires a narrowly scoped supplementary tool; or
3. pikepdf cannot satisfy important parts of the contract and another
   primary approach must be evaluated.

The result shall be recorded before Production implementation begins.

### 11.7 Final-PDF Inspector Technology Validation

**STATUS — PASS**

A focused technology-validation probe was performed using:

- Prince 16.2;
- pikepdf 10.13.0.post1;
- a temporary system CMYK ICC profile;
- a deliberately generated PDF/X-4 test artifact.

The temporary ICC profile was used only for technology validation. It is
not an adopted Family Book Production ICC resource.

#### Prince PDF/X-4 Generation Probe

Prince was invoked explicitly with:

    --pdf-profile=PDF/X-4
    --pdf-output-intent=<temporary CMYK ICC profile>
    --fail-pdf-profile-error

The initial probe intentionally omitted a document title.

Prince rejected the candidate with a PDF/X-4 profile error and triggered
the configured fail-safe.

After a title was supplied, Prince successfully generated the PDF/X-4
candidate.

**FINDING**

This confirms that Prince PDF/X profile diagnostics and
`--fail-pdf-profile-error` provide meaningful generation evidence.

#### pikepdf Artifact Inspection Probe

pikepdf successfully opened and inspected the Prince-generated PDF/X-4
candidate.

The probe established programmatic access to:

- PDF version;
- PDF/X identification;
- trapping status;
- document information;
- XMP metadata presence;
- Output Intent dictionaries;
- embedded ICC profile streams;
- output-condition identification;
- `MediaBox`;
- `TrimBox`;
- `BleedBox`;
- font dictionaries;
- font embedding status;
- font-subsetting evidence;
- encryption state;
- embedded-file structures;
- AcroForm presence;
- JavaScript structures;
- document actions;
- annotations;
- collection structures.

The generated probe artifact reported:

    PDF version: 1.6
    PDF/X identification: PDF/X-4
    Trapped: False
    Output Intent count: 1
    Embedded ICC profile: present

The probe also demonstrated direct access to the bytes of the embedded
ICC profile stream.

#### Font Evidence

The probe artifact contained an embedded subset TrueType font.

pikepdf exposed:

- the PDF font resource;
- font subtype;
- subset font name;
- `FontDescriptor`;
- embedded font stream.

**FINDING**

This confirms that the V1 inspector can establish font embedding without
requiring byte-for-byte comparison with the original font resource.

#### Page-Box Evidence

pikepdf directly exposed the page dictionaries containing:

- `MediaBox`;
- `TrimBox`;
- `BleedBox`.

**FINDING**

The Production Profile page geometry can therefore be compared directly
with the page geometry actually written into the finished PDF.

#### Structural and Interactive Evidence

The probe successfully established the presence or absence of:

- encryption;
- embedded files;
- PDF collections;
- AcroForm;
- JavaScript;
- document open actions;
- additional actions;
- annotations.

This confirms that the primary inspector can evaluate the corresponding
V1 artifact-evidence requirements without parsing command-line output.

#### Technology Decision

**DECIDED**

pikepdf is adopted as the primary Family Book V1 final-PDF artifact
inspection library.

It shall provide the programmatic PDF object-model access required by
the Production compliance inspector.

pikepdf shall not be described or treated as a complete PDF/X
conformance validator.

Family Book shall use pikepdf to establish the explicit artifact
evidence defined by this design.

#### Remaining Specialized Requirements

**OPEN**

The technology-validation probe did not establish complete mechanisms
for:

- total ink coverage;
- overprint evaluation;
- effective raster-image resolution;
- inspection of future externally supplied vector artwork.

These requirements remain governed by the earlier design decisions.

Where Family Book owns authoritative source information, validation
shall occur at that authoritative point rather than being unnecessarily
reconstructed from the PDF.

A supplementary inspection technology shall be introduced only if a
specific requirement is demonstrated to be impractical or unreliable
through the primary Family Book validation path.

#### Conclusion

**DECIDED**

The final-PDF inspector technology-validation phase is complete.

The V1 core artifact-evidence contract is technically feasible using
pikepdf as the primary inspection library.

Production implementation may proceed from the requirements and
evidence contracts defined by FB-10100.

---

# 12. Next Research Step

**STAGE 2 REPLACEMENT — REMAINING WORK:** The original research plan
below is retained for traceability, not as the current next step.
Effective-DPI, page-box, ICC, font, transparency and overprint inspection
capabilities have progressed beyond initial feasibility research.
Remaining work is to close and verify requirement-specific gaps,
including authoritative final-output total ink coverage, white-overprint
policy evaluation, external-content line-width evidence where required,
conditional professional preflight integration, immutable evidence
retention, and derived readiness behavior. FB-10300 is the governing
consolidated design record. Do not describe unverified capabilities as
complete.

The next step shall be to map final-artifact requirements against
Prince's actual generation and reporting capabilities.

The investigation shall begin with the requirements most likely to need
post-generation inspection:

1. effective image DPI;
2. page boxes and bleed;
3. externally supplied line widths;
4. overprint;
5. printing-condition and total-ink-coverage evidence.

The result shall identify the smallest missing preflight capability
before any additional software dependency is selected.