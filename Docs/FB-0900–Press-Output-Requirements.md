# 0900 – Press Output Requirements

## Purpose

This document defines the requirements that a generated family-book publication shall satisfy before it may be classified as press-ready.

These requirements apply to the final production PDF and are independent of the specific rendering engine used to create it.

The Press Output Requirements define:

- Required PDF production standard.
- Page geometry and page boxes.
- Bleed requirements.
- Color management.
- ICC output intent.
- Font requirements.
- Image requirements.
- Vector and transparency requirements.
- Production metadata.
- Preflight requirements.
- Press-ready acceptance criteria.

---

# Chapter 1 – Press-Ready Output Architecture and Scope

## PO-001 Press-Ready Output

A publication shall be classified as press-ready only after it has:

1. Been successfully generated.
2. Passed Renderer validation.
3. Been generated using the required production profile.
4. Passed the applicable Press Output validation.
5. Passed final preflight without unresolved production-critical errors.

The existence of a PDF file alone shall not constitute press-ready output.

---

## PO-002 Output Classes

The application shall distinguish between at least the following output classes:

### Preview PDF

Intended for:

- Reviewing genealogy.
- Reviewing chart layout.
- Reviewing typography.
- Reviewing Theme configuration.
- General on-screen inspection.

A Preview PDF is not required to satisfy professional printing requirements.

### Production PDF

Generated using the configured production settings and intended for final validation.

A Production PDF shall satisfy the applicable technical production requirements but shall not yet be considered approved until required preflight has succeeded.

### Press-Ready PDF

A Production PDF that has successfully completed all required Press Output validation and preflight.

Only this output class shall be considered approved for delivery to a printing press.

---

## PO-003 Version 1 Production Standard

The Version 1 press-ready publication shall use:

    PDF/X-4

PDF/X-4 shall be the default production PDF standard unless a future approved production requirement specifies another standard.

The production pipeline shall explicitly request PDF/X-4 generation rather than assuming that an ordinary PDF is equivalent.

---

## PO-004 Renderer Independence

Press Output requirements shall describe the required characteristics of the final PDF rather than the internal behaviour of a particular renderer.

Any compliant rendering system may produce the press-ready publication provided that the resulting PDF satisfies this specification.

Prince is the selected Version 1 rendering implementation but shall not define the Press Output requirements.

---

## PO-005 Production Configuration

Press-specific configuration shall remain separate from:

- Genealogy data.
- Theme configuration.
- Publication content.
- Chart-generation rules.

Production configuration may include:

- PDF production profile.
- ICC output profile.
- Bleed requirements.
- Printer-specific requirements.
- Image-production requirements.
- Additional preflight requirements.

---

## PO-006 Printer Requirements

Where the selected printing press provides production specifications, those specifications shall take precedence over generic application defaults where they are compatible with the supported production workflow.

Printer requirements may specify:

- Required PDF standard.
- ICC profile.
- Bleed.
- Image resolution.
- Color-space requirements.
- Page-box requirements.
- Total ink limits.
- Additional preflight conditions.

Such requirements shall be represented as Production Configuration rather than Theme properties.

---

## PO-007 Production Profile

A production configuration should identify the printing requirements applicable to a particular production job.

Conceptually:

    Production Profile

        PDF Standard
            PDF/X-4

        ICC Output Intent
            <printer-approved ICC profile>

        Bleed
            <required value>

        Image Requirements
            <required resolution and color rules>

        Preflight Requirements
            <required checks>

The exact physical storage of a Production Profile is an implementation decision.

---

## PO-008 Theme and Production Separation

The Theme defines the intended visual appearance of the publication.

The Production Profile defines how that design is prepared for a particular printing environment.

For example:

    Theme
        Person Box background = warm beige

does not imply:

    CMYK = C:0 M:8 Y:15 K:0

for every printing environment.

The final press representation may depend on the selected ICC output profile and printing conditions.

---

## PO-009 ICC Output Intent

A press-ready PDF/X-4 publication shall contain the output intent required by its Production Profile.

The ICC profile shall correspond to the intended printing conditions where such information has been supplied by the printer.

The ICC profile shall not be permanently embedded in the Theme definition.

---

## PO-010 Development ICC Profiles

Generic or development ICC profiles may be used for:

- Pipeline testing.
- Development.
- Renderer verification.
- Automated test generation.

A development profile shall not automatically be considered appropriate for final commercial printing.

The final Production Profile shall use the printer-approved output intent where one is provided.

---

## PO-011 Proven Development Pipeline

The Version 1 production approach has been technically demonstrated using Prince to generate a PDF/X-4 document with an ICC output intent.

The successful development test demonstrated:

- PDF/X-4 generation.
- Output-intent acceptance.
- Arabic text rendering.
- Embedded fonts.
- Valid PDF generation.
- Recognition of the resulting document as PDF/X-4 by independent PDF inspection/preflight tooling.

This demonstration establishes technical feasibility but does not define the final printer-specific Production Profile.

---

## PO-012 Source Publication Integrity

Production processing shall not alter the authoritative publication structure merely to satisfy press-output requirements.

Press processing shall not:

- Remove Persons.
- Alter genealogy.
- Change Publication IDs.
- Change chart relationships.
- Reorder charts.
- Change chart layout without regeneration.
- Remove required publication content.

If a production requirement cannot be satisfied, generation shall fail rather than silently altering the publication.

---

## PO-013 Production Reproducibility

The application should retain sufficient information to identify how an approved production PDF was generated.

This should include, where applicable:

- Project identity.
- Publication generation identifier.
- Effective Theme and version.
- Renderer and version.
- Production Profile.
- PDF standard.
- ICC output intent.
- Generation date and time.
- Validation result.
- Preflight result.

This information supports reproduction and production auditing.

---

## PO-014 Press Output Validation

Press Output validation shall evaluate the generated Production PDF against this specification and the selected Production Profile.

Validation shall include the applicable requirements for:

- PDF standard.
- Page geometry.
- Page boxes.
- Bleed.
- Fonts.
- Color management.
- Output intent.
- Images.
- Transparency.
- Vector content.
- Metadata.
- Other printer requirements.

---

## PO-015 Preflight

A Production PDF shall undergo preflight before being approved as press-ready.

Preflight may include:

- Automated application validation.
- Independent professional PDF preflight.
- Printer-provided preflight where applicable.

Production-critical preflight errors shall prevent approval.

---

## PO-016 Independent Preflight

The workflow should support validation using an independent professional preflight implementation.

For example, the generated PDF may be inspected using Adobe Acrobat Pro Preflight or another suitable professional prepress tool.

Independent preflight provides additional assurance that the output is not merely accepted by the same software that generated it.

---

## PO-017 Preflight Profile

The preflight process shall use a profile appropriate to:

- PDF/X-4.
- The selected printing conditions.
- The printer's requirements where supplied.

Passing an unrelated or less restrictive preflight profile shall not be considered equivalent.

---

## PO-018 Preflight Result

The preflight result shall distinguish at minimum:

    PASS
    PASS WITH WARNINGS
    FAIL

A Production PDF containing unresolved production-critical errors shall receive:

    FAIL

and shall not be classified as press-ready.

---

## PO-019 Press-Ready Approval

A PDF may be marked:

    PRESS-READY

only when all mandatory requirements have passed.

The application shall not label a PDF press-ready merely because:

- Prince generated it successfully.
- It visually appears correct.
- It opens in Acrobat.
- It identifies itself as PDF/X-4.
- No obvious problem is visible on screen.

Press-ready status is an acceptance result, not simply a file format.

---

## PO-020 Production Failure

Where Press Output validation or preflight fails:

- The PDF shall not receive press-ready approval.
- The failure shall be reported.
- The cause shall be corrected.
- The publication shall be regenerated where required.
- A previously approved production PDF shall remain unaffected.

The application shall not silently weaken production requirements to obtain a passing result.

---

## PO-021 Printer Acceptance

Final acceptance by the printing press remains an external production step.

A PDF passing this specification provides a technically validated press-ready file but does not override additional contractual or operational requirements imposed by the selected printer.

Where the printer identifies an additional legitimate production requirement, the Production Profile may be updated and the publication regenerated.

---

## Production Responsibility Boundary

    FAMILY BOOK APPLICATION

    Genealogy
        │
        ▼
    Chart Generation
        │
        ▼
    Publication Model
        │
        + Effective Theme
        │
        ▼
    Renderer
        │
        ▼
    Production PDF
        │
        ▼
    Press Output Validation
        │
        ▼
    Professional Preflight
        │
        ▼
    PRESS-READY PDF
        │
        ▼
    Printing Press

---

## Output Status Model

    PREVIEW
       │
       ▼
    Production Generation
       │
       ▼
    PRODUCTION PDF
       │
       ▼
    Press Validation
       │
       ▼
    Preflight
       │
       ├── FAIL ─────► Correct and Regenerate
       │
       ▼
      PASS
       │
       ▼
    PRESS-READY

---

## Design Principle

A renderer produces the PDF.

The Press Output process determines whether that PDF is suitable for professional printing.

PDF/X-4 is the Version 1 production standard, but PDF/X-4 identification alone does not constitute press-ready approval.

A publication becomes press-ready only after its technical production requirements have been validated against the intended printing conditions.

# Chapter 2 – Page Boxes, Trim and Bleed

## PO-022 Purpose

The Production PDF shall define page geometry using the PDF page boxes required for professional print production.

The Press Output process shall distinguish between:

- The finished physical page size.
- The printable page area.
- The bleed area.
- The total PDF page extent.

Page-box configuration shall be derived from the Publication Model, Effective Theme, and Production Profile as appropriate.

---

## PO-023 Finished Page Size

**Classification: PUBLICATION / THEME**

The finished physical dimensions of a publication page shall be defined by the page size selected for that page.

Examples may include:

- A4.
- A3.
- Other explicitly supported physical page sizes.

The finished page size represents the dimensions of the page after trimming.

For example:

    A4 Portrait
    Finished size: 210 mm × 297 mm

The Production Profile shall not silently change the intended finished page size.

---

## PO-024 TrimBox

**Classification: REQUIRED PRODUCTION GEOMETRY**

The PDF `TrimBox` shall represent the intended finished dimensions of the physical page after trimming.

For an A4 portrait page:

    TrimBox = 210 mm × 297 mm

For an A4 landscape page:

    TrimBox = 297 mm × 210 mm

The `TrimBox` shall correspond to the page geometry defined by the publication.

---

## PO-025 Bleed

**Classification: PRODUCTION CONFIGURATION**

The Production Profile may define a required bleed distance.

Bleed shall be expressed in physical units, normally millimetres.

For example:

    Bleed = 3 mm

The actual required bleed shall be determined by the printing requirements.

The application shall not assume that one bleed value is appropriate for every printer or production process.

---

## PO-026 BleedBox

**Classification: REQUIRED WHERE BLEED IS USED**

Where bleed is required, the PDF shall define a `BleedBox`.

The `BleedBox` shall extend beyond the `TrimBox` by the configured bleed distance on the applicable edges.

For example, an A4 portrait page with 3 mm bleed on all sides has:

    TrimBox:
        210 mm × 297 mm

    BleedBox:
        216 mm × 303 mm

because:

    Width  = 210 + 3 + 3 = 216 mm
    Height = 297 + 3 + 3 = 303 mm

---

## PO-027 MediaBox

**Classification: REQUIRED PDF GEOMETRY**

Every PDF page shall contain a `MediaBox`.

The `MediaBox` defines the physical extent of the PDF page.

Where bleed is present, the `MediaBox` shall be sufficiently large to contain the required `BleedBox`.

The exact relationship between `MediaBox` and `BleedBox` may depend on the production workflow.

The `MediaBox` shall never be smaller than the `TrimBox` or required `BleedBox`.

---

## PO-028 CropBox

**Classification: OPTIONAL / PRODUCTION-DEPENDENT**

A PDF may contain a `CropBox`.

The `CropBox` primarily affects the region displayed or printed by PDF consumers.

The presence and value of the `CropBox` shall not contradict the authoritative production geometry defined by:

- `TrimBox`.
- `BleedBox`.
- `MediaBox`.

The Production Profile may impose additional CropBox requirements where necessary.

---

## PO-029 ArtBox

**Classification: NOT REQUIRED BY DEFAULT**

The application shall not require an `ArtBox` unless the selected production workflow explicitly requires one.

If present, the `ArtBox` shall not conflict with the required production page geometry.

---

## PO-030 Page Box Containment

**Classification: SYSTEM-VALIDATED**

PDF page boxes shall maintain valid containment relationships.

Where all applicable boxes are present, the expected relationship is conceptually:

    MediaBox
        └── BleedBox
              └── TrimBox

No required inner page box shall extend outside the page box that contains it.

---

## PO-031 Trim and Theme Page Size

**Classification: SYSTEM-FIXED**

The page size defined by the publication shall correspond to the `TrimBox`, not automatically to the total PDF `MediaBox`.

Therefore, where the Theme defines:

    A4 = 210 mm × 297 mm

this means the finished trimmed publication page is A4.

If bleed is subsequently added for production, the physical PDF page may be larger than A4 while the finished publication remains A4.

---

## PO-032 Usable Chart Area

**Classification: SYSTEM-FIXED**

Chart layout shall be calculated relative to the finished page geometry and its defined margins and reserved areas.

Bleed shall not increase the usable chart area.

The chart-generation engine shall not place ordinary chart content into the bleed area merely because additional physical PDF space exists there.

---

## PO-033 Content Extending Into Bleed

**Classification: PRODUCTION RULE**

Visual elements intended to reach the finished page edge shall extend beyond the `TrimBox` into the bleed area where bleed is required.

Examples may include:

- Full-page background colors.
- Background artwork.
- Edge-to-edge decorative elements.
- Full-bleed images.

Such elements shall extend sufficiently to cover the required bleed.

---

## PO-034 Ordinary Content and Bleed

**Classification: SYSTEM-FIXED**

Ordinary publication content shall not extend into the bleed merely to gain additional layout space.

This includes:

- Person Boxes.
- Person names.
- Publication IDs.
- Dates.
- Relationship lines.
- Chart titles.
- Page numbers.

These elements shall remain within their permitted finished-page areas.

---

## PO-035 Safe Area

**Classification: THEME / PUBLICATION GEOMETRY**

Important publication content shall remain inside the margins and reserved areas defined by the page geometry.

Bleed shall not be treated as a substitute for adequate content margins.

The application may additionally support printer-defined safety requirements through the Production Profile.

---

## PO-036 Binding Allowance

**Classification: THEME / PUBLICATION GEOMETRY**

Where the publication requires additional inner-page space for binding, that allowance shall be reflected in the publication page geometry.

Binding allowance affects the usable content area but does not change the finished `TrimBox` dimensions.

For facing pages, the inner margin may therefore differ between:

- Left-hand pages.
- Right-hand pages.

---

## PO-037 Bleed and Binding

**Classification: SYSTEM-FIXED**

Bleed and binding allowance represent different concepts.

    Bleed
        extends artwork beyond the finished page edge.

    Binding allowance
        reduces or shifts the usable content area inside the finished page.

The application shall not use one as a substitute for the other.

---

## PO-038 Mixed Page Sizes

**Classification: PUBLICATION MODEL**

Where the publication permits different finished page sizes, each PDF page shall contain page boxes corresponding to its assigned physical dimensions.

The Production Profile shall not assume that all pages necessarily have identical dimensions unless the publication specification requires them to.

---

## PO-039 Mixed Orientation

**Classification: PUBLICATION MODEL**

Portrait and landscape pages shall preserve their assigned finished physical dimensions.

For example:

    A4 Portrait
        TrimBox = 210 mm × 297 mm

    A4 Landscape
        TrimBox = 297 mm × 210 mm

Bleed shall be applied relative to the orientation of each physical page.

---

## PO-040 Bleed Per Edge

**Classification: PRODUCTION CONFIGURATION**

The Production Profile should permit bleed requirements to be represented per page edge where necessary.

Conceptually:

    top:    3 mm
    right:  3 mm
    bottom: 3 mm
    left:   3 mm

A simplified single bleed value may be used where the same value applies to all edges.

---

## PO-041 No-Bleed Production

**Classification: PRODUCTION CONFIGURATION**

A Production Profile may specify that no bleed is required.

This may be appropriate where:

- No artwork reaches the trimmed page edge.
- The printing process does not require bleed.
- The printer explicitly specifies a no-bleed workflow.

The absence of bleed shall therefore not automatically constitute a production error.

---

## PO-042 Crop Marks

**Classification: PRINTER / PRODUCTION CONFIGURATION**

Crop marks shall not be added automatically merely because a PDF contains bleed.

Whether crop marks are required shall be determined by the selected printer or Production Profile.

Where the printer requests a PDF/X-4 file without printer marks, the application shall not introduce them.

---

## PO-043 Other Printer Marks

**Classification: PRINTER / PRODUCTION CONFIGURATION**

Other production marks shall not be generated unless explicitly required.

These may include:

- Registration marks.
- Color bars.
- Page information marks.
- Other press marks.

Printer marks are production controls and shall not be Theme elements.

---

## PO-044 Page-Box Validation

**Classification: SYSTEM-VALIDATED**

Production validation shall verify, where applicable:

- `MediaBox` presence.
- `TrimBox` presence.
- `BleedBox` presence where bleed is required.
- Correct physical dimensions.
- Correct page orientation.
- Valid page-box containment.
- Correct configured bleed distance.
- Consistency with the Publication Model.
- Consistency with the Production Profile.

---

## PO-045 Bleed Content Validation

**Classification: PRODUCTION-VALIDATED**

Where an element is intended to print to the trimmed edge, production validation should verify where practical that the element extends sufficiently into the required bleed area.

A background intended to reach the page edge shall not terminate exactly at the `TrimBox` where bleed is required.

---

## PO-046 Page Geometry Failure

**Classification: PRODUCTION-CRITICAL**

The following shall be considered production-critical errors where applicable:

- Incorrect finished page dimensions.
- Missing required `TrimBox`.
- Missing required `BleedBox`.
- Insufficient configured bleed.
- Invalid page-box relationships.
- Page orientation inconsistent with the Publication Model.
- Content using bleed as ordinary chart space.

A PDF containing an unresolved production-critical page-geometry error shall not be classified as press-ready.

---

## Page Geometry Responsibility Summary

| Property | Responsibility |
|---|---|
| Finished page size | PUBLICATION / THEME |
| Portrait or landscape selection | PUBLICATION MODEL |
| Content margins | THEME |
| Binding allowance | THEME / PUBLICATION GEOMETRY |
| TrimBox | PRESS OUTPUT |
| Bleed amount | PRODUCTION PROFILE |
| BleedBox | PRESS OUTPUT |
| MediaBox | PRESS OUTPUT |
| CropBox | PRODUCTION / PDF IMPLEMENTATION |
| Crop marks | PRINTER / PRODUCTION PROFILE |
| Registration marks | PRINTER / PRODUCTION PROFILE |
| ICC output intent | PRODUCTION PROFILE |
| Chart use of bleed area | PROHIBITED |

---

## Example – A4 with 3 mm Bleed

A portrait A4 publication page with 3 mm bleed on all four edges would conceptually be:

    ┌────────────────────────────────────┐
    │              MediaBox              │
    │  ┌──────────────────────────────┐  │
    │  │           BleedBox           │  │
    │  │  ┌────────────────────────┐  │  │
    │  │  │                        │  │  │
    │  │  │        TrimBox         │  │  │
    │  │  │     210 × 297 mm       │  │  │
    │  │  │                        │  │  │
    │  │  └────────────────────────┘  │  │
    │  │                              │  │
    │  │      3 mm bleed around       │  │
    │  └──────────────────────────────┘  │
    └────────────────────────────────────┘

The finished book page remains:

    210 × 297 mm

while the bleed extent becomes:

    216 × 303 mm

when 3 mm bleed is provided on every edge.

---

## Design Principle

The Theme defines the finished publication page.

The `TrimBox` represents that finished page.

The Production Profile determines whether additional bleed is required.

Bleed provides tolerance for trimming; it does not provide additional chart-layout space.

Page boxes shall explicitly describe these physical production boundaries in the final PDF.


# Chapter 3 – Color Management and ICC Output Intent

## PO-047 Purpose

**Classification: PRODUCTION COMPLIANCE**

The Production PDF shall preserve color information suitable for the intended printing conditions. Color-management requirements shall govern source color, ICC output intent, color conversion, ink limitations, and verification of the final controlled PDF. Compliance shall be determined from authoritative evidence, not from intended configuration alone.

---

## PO-048 Color Management Responsibility

**Classification: PRODUCTION RESPONSIBILITY**

The Production Profile shall define legitimate printer-variable color requirements. The Publisher and renderer shall apply the configured requirements when generating the PDF. PDF Artifact Inspection shall collect observable evidence, and Production Compliance Evaluation shall determine compliance. Production Readiness shall remain a separate derived determination.

---

## PO-049 Color Representation

**Classification: PRODUCTION COMPLIANCE**

The final PDF shall use color representations permitted by the selected PDF production standard and applicable Production Profile. Device-dependent and ICC-based colors shall be handled consistently with the configured output conditions. The presence of a color-space declaration shall not alone establish that the resulting color is suitable for printing.

---

## PO-050 ICC Output Intent

**Classification: REQUIRED**

A PDF/X-4 Production PDF shall contain the required ICC output intent identifying its intended printing condition. The output intent shall correspond to the controlled ICC profile selected for the production workflow. Its presence and actual embedded content shall be verified against the controlled artifact.

---

## PO-051 ICC Profile Identity Verification

**Classification: REQUIRED**

The embedded output-intent ICC profile shall be identified and compared with the profile required by the Production Profile. Verification shall use the actual embedded ICC profile bytes and the configured profile identity and SHA-256 checksum. Matching names or descriptive metadata alone shall not constitute proof of identity.

---

## PO-052 ICC Profile Resource Integrity

**Classification: RESOURCE INTEGRITY**

ICC resources used for production shall be controlled and verified before use. The Production Subsystem shall establish the identity and integrity of the selected resource and shall verify that the intended resource was embedded in the resulting PDF. A missing, unreadable, or mismatched mandatory ICC resource shall prevent compliance.

---

## PO-053 Color Conversion

**Classification: PRODUCTION COMPLIANCE**

Where color conversion is required, it shall use the configured source color interpretation and intended output printing condition. Conversion shall be controlled and reproducible, and shall not silently substitute an unrelated ICC profile or conversion policy. Compliance shall be assessed against the resulting PDF rather than presumed from the conversion request.

---

## PO-054 Embedded Source Color Profiles

**Classification: RESOURCE COMPLIANCE**

Embedded source ICC profiles shall be recognized and handled according to the applicable color-management policy. Source profiles shall not be silently ignored where their interpretation affects required output fidelity. Where the applicable policy requires profile preservation, conversion, or rejection, the resulting treatment shall be verifiable.

---

## PO-055 Unprofiled Color Resources

**Classification: PRODUCTION COMPLIANCE**

Color resources lacking an explicit source profile shall be handled according to a defined, controlled policy. The system shall not silently assume a source color space where that assumption is prohibited or would defeat a mandatory printing requirement. Unresolvable source-color interpretation shall be reported rather than treated as compliant.

---

## PO-056 Color Space Compliance

**Classification: REQUIRED**

The controlled Production PDF shall be evaluated for permitted and prohibited color spaces under the applicable PDF/X-4 rules and Production Profile. Evaluation shall examine the actual PDF content and relevant resources. An unexpected or prohibited color space shall be reported as a compliance finding.

---

## PO-057 Total Ink Coverage

**Classification: PRINTER-SPECIFIC COMPLIANCE**

Where the printing conditions specify a maximum total ink coverage, the final color-managed PDF shall satisfy that limit. Compliance shall be established using authoritative inspection or external preflight capable of evaluating the effective output separations. Source CSS color values or nominal conversion settings shall not substitute for final-artifact evidence.

The presence of a valid ICC output intent, successful color conversion, or a configured total ink coverage limit shall not independently establish compliance. Compliance shall require authoritative evidence that the applicable limit is satisfied in the final controlled Production PDF under the intended output conditions.

---

## PO-058 Black Color Production

**Classification: PRINTER-SPECIFIC COMPLIANCE**

Applicable black-production rules shall be defined by the Production Profile and enforced for the controlled PDF. Evaluation shall distinguish black text, fine graphical elements, and other objects where their production requirements differ. Black appearance alone shall not establish the required separation behavior.

---

## PO-059 Spot Color Production

**Classification: CONDITIONAL COMPLIANCE**

Spot colors shall be used only when permitted by the applicable production requirements. Where spot colors are required, their identities and intended separation behavior shall be preserved and verified. Unexpected spot colorants or prohibited separations shall be reported; the absence of a spot-color requirement shall not imply that spot colors must be present.

---

## PO-060 Color Consistency

**Classification: PRODUCTION COMPLIANCE**

Equivalent production elements intended to reproduce consistently shall be generated under the same applicable color-management rules. The Production Subsystem shall avoid uncontrolled profile substitution or inconsistent conversion policies between pages or resources. Required consistency shall be evaluated using authoritative evidence where technically assessable.

---

## PO-061 Color Fidelity and Reproduction Limitations

**Classification: PRODUCTION QUALITY**

The Production Subsystem shall distinguish technical color compliance from subjective visual color fidelity. ICC-based conversion and PDF/X-4 compliance shall not be represented as guarantees of identical appearance across screens, proofs, paper stocks, or presses. Where visual color acceptance is required, it shall be recorded as a separate human authorization.

---

## PO-062 Color Management of Transparency

**Classification: REQUIRED**

Transparency involving colored objects shall be processed consistently with the selected PDF/X-4 standard and applicable output conditions. Transparency color spaces and blending behavior shall not invalidate mandatory color requirements. Where final compositing behavior cannot be established internally, appropriate authoritative preflight evidence shall be required.

---

## PO-063 Color Management of Overprint

**Classification: REQUIRED**

Overprint behavior shall be evaluated under the applicable Production Profile policy and PDF/X-4 requirements. The Production Subsystem shall distinguish ordinary painting from explicit overprint, including potentially unsafe white overprint where applicable. The presence of overprint operators alone shall not establish compliance with printer-specific rules.

---

## PO-064 Color Management Validation Evidence

**Classification: COMPLIANCE EVIDENCE**

Every mandatory color-management conclusion shall be supported by evidence associated with the exact controlled Production PDF and its SHA-256 checksum. Evidence shall identify the requirement evaluated, observed condition, validation mechanism, and result. Missing authoritative evidence shall yield NOT_EVALUATED rather than an assumed PASS.

---

## PO-065 Color Management Failure

**Classification: PRODUCTION COMPLIANCE**

A confirmed violation of a mandatory color-management requirement shall be recorded as a blocking compliance failure and contribute to NOT_READY. A missing evaluation or inconclusive measurement shall remain NOT_EVALUATED unless an independent blocking failure is established. Corrective changes shall produce a new controlled artifact.

---

## PO-066 Color Management Reproducibility

**Classification: PRODUCTION CONTROL**

The Production Subsystem shall retain sufficient controlled configuration and resource identity to explain and reproduce the color-management conditions used for a Production PDF. This includes the effective Production Profile and relevant ICC resources. Reproduction shall create a new artifact record; it shall not overwrite the original controlled PDF.

---

## PO-067 Color Management Preflight

**Classification: CONDITIONAL VALIDATION**

External professional color-management preflight shall be performed when required by the applicable Production Profile, printer requirements, or an otherwise mandatory condition that cannot be authoritatively evaluated internally. Its execution status, technical findings, and evidence shall remain distinct. External preflight shall not independently confer Production Readiness.

---

## PO-068 Color Management Human Approval

**Classification: CONDITIONAL AUTHORIZATION**

Where the production requirements call for visual color approval, an authorized person or role shall record a decision for the exact controlled PDF. The decision shall identify the approver, date and time, and any relevant remarks. Human approval shall not override a confirmed mandatory technical failure or replace missing compliance evidence.

---

## PO-069 Color Management Acceptance Boundary

**Classification: SYSTEM-FIXED**

Color-management compliance shall be one component of the overall Production Readiness determination. Passing color checks shall not establish that fonts, page geometry, content, or other production requirements have passed. Final readiness shall be derived only by the Production Readiness Evaluator from all applicable evidence and authorizations.

---

## PO-070 Color Management Reporting

**Classification: PRODUCTION RECORD**

The Production Subsystem shall make applicable color-management requirements, observations, findings, and unresolved conditions available for production reporting. Reports shall distinguish configuration, measured or inspected evidence, compliance outcome, and required authorization. Reporting shall not independently change the authoritative findings.

---

## PO-071 Color Management Configuration Completeness

**Classification: PRODUCTION CONFIGURATION**

All printer-variable color requirements necessary for the selected printing workflow shall be represented by controlled Production Profile properties or referenced controlled resources. Missing mandatory configuration shall be identified before readiness can be established. Catalog recognition or successful profile loading shall not be treated as proof of PDF compliance.

---

## PO-072 Color Management Validation Responsibility

**Classification: ARCHITECTURAL REQUIREMENT**

The PDF Artifact Inspector shall collect observable color-related evidence from the controlled PDF. The Production Compliance Evaluator shall assess applicable color-management rules against authoritative evidence, including external preflight where required. The Production Readiness Evaluator alone shall derive the final readiness result. No layer shall silently assume responsibility for another.

---

## PO-073 Color Management Findings and Audit Trail

**Classification: PRODUCTION COMPLIANCE / AUDITABILITY**

The Production Subsystem shall preserve an auditable record of color-management evaluations performed against each controlled Production PDF.

Each applicable finding shall identify, where relevant, the exact artifact, requirement or profile property, expected and observed conditions, compliance status, supporting evidence, evaluator or process, evaluation date and time, and affected page or location.

Internal inspection and external preflight findings shall retain their respective provenance. Repeated evaluations shall preserve sufficient history to distinguish earlier findings from current authoritative evidence; historical findings shall not be silently overwritten.

Findings shall be associated with the exact artifact identity, including SHA-256. Regenerated or modified PDFs shall require their own evaluations. Technical compliance findings shall remain distinct from human approvals, and the Production Readiness Evaluator shall not conceal the underlying audit history.

---

## PO-074 Color Management and Artifact Integrity

**Classification: PRODUCTION ARTIFACT / INTEGRITY CONTROL**

Color-management compliance shall be established against the exact controlled Production PDF intended for delivery.

The PDF shall be registered with immutable bytes and a SHA-256 checksum before evaluation. Color-management inspections, findings, and preflight results shall reference that identity. Integrity shall be verifiable before evaluation, approval, or delivery.

Color correction, conversion, or other modification after registration shall create a new controlled artifact requiring its own evaluations; findings and approvals shall not automatically transfer. Registration alone shall not imply compliance. An artifact whose integrity cannot be verified shall not be classified as READY. Historical artifacts and evidence shall be preserved under applicable retention requirements.

---

## PO-075 Color Management and Production Readiness

**Classification: PRODUCTION READINESS / ACCEPTANCE**

The Production Readiness Evaluator shall include all applicable color-management requirements in the derived readiness determination for the exact controlled Production PDF.

An established blocking compliance failure, rejection, or applicable approval revocation shall contribute to NOT_READY. Where no blocking failure exists but required evidence or authorization is incomplete, the result shall be NOT_EVALUATED. Legitimately NOT_REQUIRED or NOT_APPLICABLE conditions shall not prevent readiness.

Color-management acceptance shall not override other production failures or incomplete requirements. The absence of reported failures shall not be interpreted as proof of compliance. READY shall be derived only when all applicable mandatory requirements have passed and required authorizations are valid; it shall not be an independently editable flag.

---

## PO-076 Color Management Completion Criteria

**Classification: PRODUCTION COMPLIANCE / COMPLETION**

Color-management validation shall be complete only when every applicable mandatory requirement has been evaluated using authoritative evidence. This includes, where applicable, PDF/X-4 output intent and embedded ICC identity, color spaces, total ink coverage, black and spot colors, transparency and overprint, required external preflight, and supporting findings.

Every requirement shall have an explicit status. Justified NOT_REQUIRED or NOT_APPLICABLE conditions shall not prevent completion. A mandatory NOT_EVALUATED condition shall prevent completion. Completion does not imply success: a completed evaluation may contain FAIL findings.

Human visual approval shall remain a separate authorization. Color-management completion shall not independently authorize press delivery; final readiness belongs to the Production Readiness Evaluator.

**Chapter 3 Design Principle:** Color management shall be governed by intended printing conditions, controlled Production Profile requirements, and authoritative evidence. A valid PDF/X-4 output intent is necessary but does not alone establish press readiness.

---

# Chapter 4 – Fonts and Text Production Requirements

## PO-077 Purpose

The Production PDF shall preserve publication text accurately and shall contain all font resources required for reliable professional printing.

Font and text production requirements shall ensure that the final PDF:

- Does not depend on fonts installed at the printing press.
- Preserves Arabic text correctly.
- Preserves mixed Arabic and Latin content correctly.
- Prevents unintended font substitution.
- Maintains searchable and selectable text where practical.
- Complies with the selected PDF/X-4 production workflow.

---

## PO-078 Font Selection Responsibility

**Classification: THEME**

The Theme shall determine the fonts used for publication content.

This may include fonts for:

- Person names.
- Birth and death dates.
- Publication IDs.
- Chart titles.
- Headers and footers.
- Page numbers.
- Individual Index.
- Front matter.
- Back matter.

The Press Output process shall not independently redesign the publication by selecting different fonts.

---

## PO-079 Font Availability

**Classification: SYSTEM-VALIDATED**

Every font required by the Effective Theme shall be available to the rendering system before production rendering begins.

A missing required font shall cause production validation to fail.

The renderer shall not silently substitute another font.

---

## PO-080 Font Embedding

**Classification: REQUIRED**

All fonts used by the Production PDF shall be embedded in the PDF as required by the PDF/X-4 production workflow.

The Production PDF shall not depend on the receiving computer or printing press having the publication fonts installed.

A required font that is not embedded shall constitute a production-critical error.

---

## PO-081 Font Subsetting

**Classification: PERMITTED**

Fonts may be embedded as subsets where supported and appropriate.

For example, a PDF may contain a font identified conceptually as:

    ABCDEF+PublicationFont

where the prefix identifies an embedded subset.

Font subsetting shall be permitted provided that:

- All required glyphs are present.
- Text renders correctly.
- Arabic shaping is preserved.
- Text extraction remains correct where applicable.
- The selected PDF standard permits the result.

A subsetted embedded font shall not be considered inferior merely because the complete font file is not embedded.

---

## PO-082 Font Embedding Permission

**Classification: PRODUCTION REQUIREMENT**

Fonts selected for production use shall permit the embedding required for the intended publication workflow.

The project shall not rely on a font whose licensing or technical embedding restrictions prevent creation of a compliant Production PDF.

Font suitability therefore includes both:

- Visual suitability.
- Production embedding suitability.

---

## PO-083 No Font Substitution

**Classification: PROHIBITED**

Production rendering shall not silently substitute fonts.

If the requested font cannot be used, the production operation shall fail or report a production-critical validation error.

The following is not acceptable:

    Requested font
          ↓
       Missing
          ↓
    Silent fallback
          ↓
    Different font in PDF

The problem shall instead be corrected before press-ready approval.

---

## PO-084 Font Identity Validation

**Classification: PRODUCTION-VALIDATED**

Production validation shall compare fonts present in the PDF against the fonts expected from the Effective Theme.

Unexpected fonts shall be investigated.

An unexpected font may indicate:

- Font substitution.
- Missing font configuration.
- Renderer fallback.
- Unsupported glyphs.
- Unintended content.

Unexpected font presence shall not be ignored automatically.

---

## PO-085 Arabic Glyph Coverage

**Classification: REQUIRED**

Fonts used for Arabic publication content shall contain the glyphs and shaping support required by the publication.

Production rendering shall correctly support:

- Arabic letters.
- Required Arabic diacritics where present.
- Arabic punctuation.
- Arabic numerals where used.
- Mixed Arabic and Latin content.

Missing glyphs shall constitute a production failure.

---

## PO-086 Arabic Shaping

**Classification: REQUIRED**

Arabic text shall retain correct contextual shaping in the Production PDF.

Production validation shall reject obvious conditions such as:

- Disconnected Arabic letters where connection is required.
- Incorrect glyph forms.
- Missing characters.
- Corrupted character ordering.

The final visual output shall correspond to correctly shaped Arabic text.

---

## PO-087 Right-to-Left Text

**Classification: REQUIRED**

Arabic publication text shall preserve correct right-to-left presentation.

This requirement applies to:

- Person names.
- Titles.
- Headers.
- Footers.
- Index entries.
- Front matter.
- Back matter.
- Other Arabic publication text.

---

## PO-088 Bidirectional Text

**Classification: REQUIRED**

Mixed-direction content shall retain its intended logical and visual ordering.

Examples include combinations such as:

    أحمد بن سالم
    P-001274
    1325 هـ
    1907 م

Publication IDs, dates, numbers, and Latin text shall not become corrupted by surrounding RTL content.

---

## PO-089 Publication ID Preservation

**Classification: REQUIRED**

Publication IDs shall retain their exact intended character sequence.

For example:

    P-001274

shall remain identifiable as:

    P-001274

and shall not be reversed or otherwise reordered because it appears within an Arabic Person Box or index entry.

---

## PO-090 Text as Text

**Classification: REQUIRED WHERE PRACTICAL**

Publication text shall remain encoded as text in the final PDF rather than being converted to raster images.

This applies particularly to:

- Person names.
- Dates.
- Publication IDs.
- Chart titles.
- Page numbers.
- Index entries.
- Front and back matter.

This preserves:

- Print quality.
- Searchability.
- Text selection.
- Unicode information.
- Efficient PDF construction.

---

## PO-091 Glyph Outlining

**Classification: NOT PERMITTED BY DEFAULT**

Fonts shall not normally be converted into graphical outlines merely to avoid embedding the required font.

Outlining text would remove or reduce important textual properties such as:

- Searchability.
- Text extraction.
- Unicode information.
- Accessibility.

If a future exceptional production requirement requires outlined text, it shall be explicitly approved rather than becoming the normal production workflow.

---

## PO-092 Rasterized Text

**Classification: PROHIBITED FOR NORMAL PUBLICATION TEXT**

Normal publication text shall not be rasterized.

The production pipeline shall not convert Person Boxes or complete chart pages into images merely to preserve their visual appearance.

Text shall remain rendered using embedded font resources.

---

## PO-093 Searchability

**Classification: REQUIRED WHERE PRACTICAL**

Textual publication content should remain searchable in the final PDF.

Searching for a Person name or Publication ID should locate the corresponding textual content where supported by the PDF viewer.

Searchability is particularly valuable for electronically distributed copies of the family book.

---

## PO-094 Text Selection

**Classification: REQUIRED WHERE PRACTICAL**

Textual publication content should remain selectable and copyable from the final PDF.

Text selection shall preserve the underlying character information as accurately as practical.

Correct visual appearance alone shall not be considered sufficient where the text layer has been unnecessarily destroyed.

---

## PO-095 Unicode Integrity

**Classification: PRODUCTION-VALIDATED**

The PDF shall preserve the Unicode identity of publication text where supported by the selected font and rendering technology.

This is especially important for Arabic.

The production workflow shall avoid transformations that preserve only glyph appearance while unnecessarily losing textual meaning.

---

## PO-096 ToUnicode Mapping

**Classification: REQUIRED WHERE APPLICABLE**

Embedded fonts should contain appropriate character mapping information where required to preserve reliable:

- Text extraction.
- Search.
- Copy and paste.
- Unicode interpretation.

Where PDF font representation requires a `ToUnicode` mapping for correct extraction, the production workflow should provide it.

---

## PO-097 Font Size Preservation

**Classification: SYSTEM-FIXED**

The Press Output process shall not reduce font sizes merely to satisfy production requirements.

Font sizes shall correspond to the approved Effective Theme and completed Publication Model.

If text does not fit, the problem shall be corrected in the publication/layout stage rather than through press-output scaling.

---

## PO-098 Minimum Font Size

**Classification: THEME / SYSTEM-ENFORCED**

Minimum font-size requirements defined by the Theme shall remain in force during production.

The Press Output process shall not violate those minimums.

A production transformation that causes text to fall below an approved minimum shall be considered invalid.

---

## PO-099 Font Scaling

**Classification: PROHIBITED**

The Production PDF shall not solve page-fit problems by applying arbitrary scaling to publication text.

In particular, the Press Output process shall not:

- Horizontally compress text.
- Vertically compress text.
- Uniformly scale chart pages below approved dimensions.
- Reduce fonts independently of the Theme.

---

## PO-100 Font Color Production

**Classification: PRODUCTION-PROFILE DEPENDENT**

Text colors shall originate from the Effective Theme.

Their final production representation shall comply with the selected color-management workflow.

Where the printer specifies requirements for small black text, those requirements shall be handled through the Production Profile.

---

## PO-101 Fine Text Reproduction

**Classification: PRODUCTION-VALIDATED**

Typography used for small publication elements shall remain suitable for reliable printed reproduction.

This applies particularly to:

- Publication IDs.
- Dates.
- Page numbers.
- Index page references.

Production validation should identify conditions that could make required text unreliable or unreadable in print.

---

## PO-102 Font Consistency

**Classification: SYSTEM-VALIDATED**

Equivalent publication elements shall use the expected fonts consistently throughout the Production PDF.

Unexpected font changes between pages or charts shall be investigated before press-ready approval.

---

## PO-103 Font Preflight

**Classification: REQUIRED**

Final preflight shall inspect the fonts contained in the Production PDF.

Preflight shall verify, as applicable:

- Fonts are embedded.
- Required fonts are present.
- No prohibited unembedded fonts exist.
- Font types are compatible with the production standard.
- Unexpected substitutions have not occurred.
- Font-related PDF/X-4 errors are absent.

---

## PO-104 Acrobat Preflight

**Classification: ACCEPTED INDEPENDENT VALIDATION**

Adobe Acrobat Pro Preflight may be used as an independent professional check of font-related production requirements.

The appropriate PDF/X-4 or printer-specific Preflight profile should be used.

A successful Acrobat Preflight result provides independent confirmation of the final PDF but does not replace the application's own production validation.

---

## PO-105 Font Inspection

**Classification: DEVELOPMENT / DIAGNOSTIC**

Development and diagnostic workflows may use independent PDF inspection utilities to inspect embedded fonts.

Such inspection may report information including:

- Font name.
- Font type.
- Encoding.
- Embedding.
- Subsetting.
- Unicode mapping.

These tools are useful for automated validation and diagnosis but do not define the production requirements themselves.

---

## PO-106 Font Production Failure

**Classification: PRODUCTION-CRITICAL**

The following shall constitute production-critical font/text errors where applicable:

- Required font not embedded.
- Required font unavailable during rendering.
- Silent font substitution.
- Missing Arabic glyphs.
- Corrupted Arabic shaping.
- Corrupted Publication IDs.
- Required text missing.
- Text unexpectedly rasterized.
- Text unexpectedly converted to outlines.
- Font incompatible with the required PDF production standard.

A PDF containing an unresolved production-critical font or text error shall not be classified as press-ready.

---

## Font and Text Responsibility Summary

| Property / Decision | Responsibility |
|---|---|
| Font family | THEME |
| Font size | THEME |
| Font weight | THEME |
| Minimum font size | THEME / SYSTEM |
| Arabic shaping | RENDERER |
| RTL processing | RENDERER |
| Font availability | DEPLOYMENT / APPLICATION |
| Font embedding | RENDERER / PRESS OUTPUT |
| Font substitution prevention | RENDERER / VALIDATION |
| Font embedding permission | FONT SELECTION / PRODUCTION |
| Searchable text | RENDERER / PRESS OUTPUT |
| Text extraction integrity | RENDERER / VALIDATION |
| Printer-specific black treatment | PRODUCTION PROFILE |
| Font preflight | PRESS OUTPUT |

---

## Production Text Architecture

    Theme
      │
      │ Font family, size, weight
      ▼
    Effective Theme
      │
      ▼
    Renderer
      │
      │ Arabic shaping
      │ RTL/Bidi processing
      │ Font embedding
      ▼
    PDF/X-4
      │
      ▼
    Font/Text Validation
      │
      ▼
    Professional Preflight
      │
      ▼
    PRESS-READY

---

## Design Principle

The Theme chooses the typography.

The renderer faithfully typesets that typography.

The Press Output process ensures that the resulting text and fonts are self-contained, technically valid, and suitable for professional printing.

The printing press shall not need access to the original font files in order to reproduce the approved publication.

# Chapter 5 – Images, Vector Graphics and Resolution

## PO-107 Purpose

The Production PDF shall preserve images and graphical elements at a quality suitable for professional printing.

The production workflow shall distinguish between:

- Raster images.
- Vector graphics.
- Text.
- Chart graphics.

Family-chart content shall remain vector and textual wherever practical rather than being converted into raster images.

---

## PO-108 Raster Images

**Classification: PRODUCTION-VALIDATED**

Raster images may be used where required by the publication.

Examples may include:

- Photographs.
- Scanned historical material.
- Cover artwork.
- Decorative images.
- Logos containing raster content.

Raster images shall have sufficient effective resolution for their final printed size.

---

## PO-109 Effective Resolution

**Classification: PRODUCTION-VALIDATED**

Image resolution shall be evaluated at the physical size at which the image is placed in the publication.

The relevant measurement is therefore effective resolution rather than merely the resolution stored in the original image file.

For example, enlarging an image during publication layout reduces its effective resolution.

Production validation shall evaluate the final placed resolution where practical.

---

## PO-110 Continuous-Tone Image Resolution

**Classification: PRODUCTION PROFILE**

The Production Profile shall define the minimum effective resolution required for continuous-tone raster images where such images are used.

A common professional-print target may be approximately:

    300 ppi

at final printed size.

However, the exact requirement shall follow the printing press or Production Profile rather than being permanently hard-coded as a universal requirement.

---

## PO-111 Line-Art Resolution

**Classification: PRODUCTION PROFILE**

Pure raster line art may require substantially higher effective resolution than continuous-tone photographs.

Where raster line art is used, the Production Profile shall define the required minimum resolution.

Where practical, line art should instead be preserved as vector graphics.

---

## PO-112 Resolution Thresholds

**Classification: PRODUCTION PROFILE**

The Production Profile may distinguish between:

- Recommended image resolution.
- Minimum acceptable image resolution.
- Production-critical low resolution.

For example, a profile may conceptually define:

    Recommended:       300 ppi or greater
    Warning threshold: below 300 ppi
    Failure threshold: below printer-defined minimum

The actual values shall be determined by the applicable printing requirements.

---

## PO-113 No Artificial Resolution Improvement

**Classification: SYSTEM-FIXED**

The application shall not classify an image as suitable for printing merely because its pixel dimensions have been artificially increased.

Upsampling a low-resolution source does not restore missing image detail.

Production validation should therefore consider the quality and effective resolution of the actual source content.

---

## PO-114 Image Scaling

**Classification: PUBLICATION / RENDERER**

Images may be scaled to fit approved publication areas.

Scaling shall preserve the intended aspect ratio unless deliberate cropping or another transformation is explicitly configured.

Scaling shall not result in effective resolution below the applicable Production Profile requirement.

---

## PO-115 Image Aspect Ratio

**Classification: SYSTEM-FIXED**

Images shall not be unintentionally distorted.

The renderer shall not independently stretch or compress an image horizontally or vertically merely to make it fit an allocated area.

---

## PO-116 Image Cropping

**Classification: PUBLICATION CONFIGURATION**

Where supported, images may be intentionally cropped.

Cropping shall be a publication/design decision rather than an accidental consequence of rendering.

The original image resource should remain unchanged.

---

## PO-117 Image Color Management

**Classification: PRODUCTION-VALIDATED**

Raster images shall participate in the color-management workflow defined by Chapter 3.

Images may contain appropriate:

- RGB.
- CMYK.
- Grayscale.
- ICC-based color information.

Permitted color spaces shall follow the selected PDF/X-4 and Production Profile requirements.

---

## PO-118 Embedded Image Profiles

**Classification: PRODUCTION-PROFILE DEPENDENT**

Images may contain embedded ICC profiles where appropriate.

The production workflow shall handle image profiles consistently with the selected output intent and color-management strategy.

Missing or conflicting profiles shall be evaluated according to the Production Profile.

---

## PO-119 Image Compression

**Classification: PRODUCTION PROCESS**

Raster images may use appropriate compression within the Production PDF.

Compression shall not visibly degrade publication images below the quality required for professional printing.

Permitted compression methods shall comply with the selected PDF production standard.

---

## PO-120 Excessive Image Compression

**Classification: PROHIBITED**

The production pipeline shall not use excessive lossy compression merely to reduce PDF file size.

File-size reduction shall not take precedence over required print quality.

---

## PO-121 Original Image Preservation

**Classification: SYSTEM-FIXED**

Where practical, source publication images shall be retained independently of generated rendering artifacts.

The generated PDF shall not become the only authoritative storage location for publication image resources.

---

## PO-122 Vector Graphics

**Classification: PREFERRED FOR GEOMETRIC CONTENT**

Geometric publication graphics should remain vector graphics wherever practical.

This particularly applies to:

- Relationship lines.
- Person Box borders.
- Connector structures.
- Simple decorative shapes.
- Other generated chart geometry.

Vector graphics provide resolution-independent reproduction and shall not require raster-resolution validation.

---

## PO-123 Family Chart Graphics

**Classification: REQUIRED VECTOR/TEXT WORKFLOW**

Family charts shall normally be represented in the Production PDF using:

- Embedded text.
- Vector Person Box geometry.
- Vector relationship lines.
- Vector graphical elements.

The chart shall not normally be rendered as one raster image.

---

## PO-124 Relationship Lines

**Classification: VECTOR REQUIRED**

Generated relationship lines shall remain vector graphics in the Production PDF.

They shall not be converted into raster images merely for renderer convenience.

This preserves:

- Sharp line reproduction.
- Consistent line weight.
- Resolution independence.
- Efficient scaling.

---

## PO-125 Person Box Geometry

**Classification: VECTOR REQUIRED**

Person Box boundaries, backgrounds, and other generated geometric elements shall normally remain vector content.

Rasterizing Person Boxes together with their text shall not be part of the normal production workflow.

---

## PO-126 SVG Source

**Classification: RENDERER IMPLEMENTATION**

Where SVG is used by the Renderer Adapter to represent chart graphics, the resulting PDF shall preserve suitable graphical elements as vector content where supported.

SVG is an intermediate rendering technology and does not itself become a production requirement.

A future renderer may use another vector representation.

---

## PO-127 Text Within SVG

**Classification: RENDERER IMPLEMENTATION**

Where text is represented within SVG, the production workflow shall preserve the applicable font and text requirements defined in Chapter 4.

Use of SVG shall not justify:

- Rasterizing text.
- Converting text unnecessarily to outlines.
- Losing Unicode information.

Where practical, Person Box text should remain ordinary textual publication content.

---

## PO-128 Full-Page Rasterization

**Classification: PROHIBITED**

The production pipeline shall not convert complete publication pages into raster images as a normal method of generating the final PDF.

Full-page rasterization would unnecessarily degrade:

- Text quality.
- Vector quality.
- Searchability.
- File efficiency.
- Resolution independence.

---

## PO-129 Chart Rasterization

**Classification: PROHIBITED**

The production pipeline shall not rasterize complete family charts merely to preserve layout.

Chart layout shall be represented using the vector/text rendering architecture defined by the Renderer Interface.

---

## PO-130 Vector Line Quality

**Classification: PRODUCTION-VALIDATED**

Vector lines shall retain sufficient physical thickness for reliable printing.

Line thickness shall correspond to the Effective Theme and shall not be reduced by production scaling.

Printer-specific minimum line-weight requirements may be defined by the Production Profile.

---

## PO-131 Hairlines

**Classification: PRODUCTION-VALIDATED**

Unintended hairline-width graphical elements shall be identified during preflight where practical.

Relationship lines and Person Box borders shall use explicit physical line widths rather than depending on device-dependent hairline rendering.

---

## PO-132 Transparency in Graphics

**Classification: PDF/X-4 PERMITTED**

Vector and raster graphical elements may contain live transparency where compatible with PDF/X-4 and the Production Profile.

Transparency shall not automatically be flattened merely because the publication is intended for professional printing.

Detailed transparency requirements are defined separately.

---

## PO-133 Image Bleed

**Classification: PRODUCTION-VALIDATED**

Where an image is intended to reach the finished page edge and bleed is required, the image shall extend beyond the `TrimBox` into the required bleed area.

Image resolution shall remain sufficient at the final enlarged bleed size.

---

## PO-134 Missing Images

**Classification: PRODUCTION-CRITICAL**

A required image that cannot be loaded or rendered shall cause production generation or validation to fail.

The renderer shall not silently:

- Omit the image.
- Replace it with an empty area.
- Substitute an unrelated image.

---

## PO-135 Broken Image Resources

**Classification: SYSTEM-VALIDATED**

Before production rendering, the application should verify that required image resources:

- Exist.
- Are readable.
- Use supported formats.
- Can be accessed by the Renderer Adapter.

Problems should be detected before final rendering where practical.

---

## PO-136 Image Format

**Classification: IMPLEMENTATION / PRODUCTION REQUIREMENT**

Source images may use supported formats appropriate to their content.

The exact source-file format is less important than the characteristics of the resulting Production PDF.

The production workflow shall preserve:

- Required resolution.
- Color information.
- Transparency where applicable.
- Required visual quality.

---

## PO-137 Unsupported Image Format

**Classification: SYSTEM-FIXED**

If a required image format cannot be reliably processed by the selected Renderer Adapter, the application shall report the problem.

The system shall not silently degrade or omit the image.

---

## PO-138 Image Metadata

**Classification: NOT AUTHORITATIVE**

Image-file metadata such as a nominal DPI value shall not by itself determine print suitability.

Production validation shall consider the actual pixel dimensions and final placed physical dimensions.

For example, changing only an image's metadata from:

    72 dpi

to:

    300 dpi

without changing its pixel dimensions does not create additional image detail.

---

## PO-139 Effective Resolution Calculation

**Classification: SYSTEM-CALCULATED WHERE APPLICABLE**

Where raster images are used, effective resolution may be calculated from:

    image pixel dimensions
            ÷
    final physical dimensions

For example, an image 3000 pixels wide printed at 10 inches wide has an effective horizontal resolution of:

    3000 ÷ 10 = 300 ppi

This calculated effective resolution shall be compared against the applicable Production Profile requirements.

---

## PO-140 Vector Resolution

**Classification: NOT APPLICABLE**

Vector graphics shall not be assigned an artificial DPI requirement.

Vector geometry is resolution-independent.

Therefore, requirements such as:

    minimum 300 ppi

apply to raster images, not to:

- Relationship lines.
- Person Box borders.
- SVG paths preserved as vectors.
- Other vector geometry.

---

## PO-141 Image Preflight

**Classification: REQUIRED WHERE IMAGES EXIST**

Final production preflight shall evaluate applicable raster-image requirements.

Checks may include:

- Effective resolution.
- Permitted color spaces.
- ICC profile handling.
- Compression.
- Missing images.
- Transparency.
- Bleed.
- Printer-specific image requirements.

---

## PO-142 Vector Preflight

**Classification: REQUIRED**

Final production preflight shall evaluate applicable vector requirements.

Checks may include:

- Unintended rasterization.
- Hairlines.
- Prohibited color spaces.
- Transparency issues.
- Objects outside required page boundaries.
- Printer-specific vector requirements.

---

## PO-143 No-Image Publication

**Classification: VALID**

A family-book publication containing no raster images is valid.

The absence of raster images shall not constitute a production deficiency.

In such a publication, raster-image resolution requirements are simply not applicable.

Generated family charts shall remain subject to their vector and text requirements.

---

## PO-144 Image and Graphics Production Failure

**Classification: PRODUCTION-CRITICAL**

The following shall constitute production-critical errors where applicable:

- Missing required image.
- Raster image below the printer-defined minimum effective resolution.
- Unintended full-page rasterization.
- Unintended family-chart rasterization.
- Required vector relationship lines rasterized.
- Unsupported or corrupted required image.
- Image color configuration incompatible with the Production Profile.
- Required bleed image failing to extend sufficiently into the bleed area.

A PDF containing an unresolved production-critical image or graphics error shall not be classified as press-ready.

---

## Image and Graphics Responsibility Summary

| Property / Decision | Responsibility |
|---|---|
| Whether an image is included | PUBLICATION CONTENT |
| Image placement | PUBLICATION MODEL |
| Image visual treatment | THEME |
| Source image | PROJECT / PUBLICATION CONTENT |
| Effective resolution | SYSTEM-CALCULATED |
| Minimum acceptable resolution | PRODUCTION PROFILE |
| Image color requirements | PRODUCTION PROFILE |
| Image compression | RENDERER / PRESS OUTPUT |
| Relationship-line geometry | CHART GENERATOR |
| Relationship-line appearance | THEME |
| Relationship-line vector rendering | RENDERER / PRESS OUTPUT |
| Person Box vector geometry | RENDERER |
| Image preflight | PRESS OUTPUT |
| Chart rasterization | PROHIBITED |

---

## Production Graphics Architecture

    Publication Model
          │
          ├── Text
          │
          ├── Person Box geometry
          │
          ├── Relationship geometry
          │
          └── Optional images
                  │
                  ▼
              Renderer
                  │
          ┌───────┴────────┐
          │                │
          ▼                ▼
       Vector/Text       Raster Images
          │                │
          └───────┬────────┘
                  ▼
               PDF/X-4
                  │
                  ▼
               Preflight
                  │
                  ▼
             PRESS-READY

---

## Design Principle

Use raster images for content that is inherently raster, such as photographs.

Use vector graphics for generated geometric content.

Keep publication text as text.

A family chart is structured publication content, not a screenshot, and shall therefore remain composed of text and vector graphics throughout the normal production workflow.

# Chapter 6 – Transparency, Overprint and Fine Print Graphics

## PO-145 Purpose

The Production PDF shall preserve transparency, overprint behaviour, and fine graphical elements in a manner compatible with PDF/X-4 and the selected Production Profile.

Production processing shall not unnecessarily modify valid graphical content merely to conform to legacy printing workflows.

---

## PO-146 Live Transparency

**Classification: PDF/X-4 PERMITTED**

Live transparency may be retained in the Production PDF where it is valid under PDF/X-4 and accepted by the selected Production Profile.

The production workflow shall not require transparency to be flattened merely because the publication is intended for professional printing.

---

## PO-147 Transparency Flattening

**Classification: NOT REQUIRED BY DEFAULT**

Transparency flattening shall not be part of the normal Version 1 PDF/X-4 workflow.

Flattening may be performed only where explicitly required by:

- The selected printing press.
- A different approved production standard.
- A specific production workflow.

If flattening is required, the resulting PDF shall be regenerated or processed through an approved production workflow and subsequently preflighted again.

---

## PO-148 Transparency and Text

**Classification: PRODUCTION-VALIDATED**

Transparency shall not cause required publication text to become:

- Rasterized.
- Unreadable.
- Incorrectly composited.
- Visually inconsistent.
- Unsearchable where preservation as text is expected.

Normal publication text should remain text even where transparent graphical elements are present elsewhere on the page.

---

## PO-149 Transparency and Vector Graphics

**Classification: PRODUCTION-VALIDATED**

Transparency shall not unnecessarily rasterize vector chart elements.

The following should remain vector where intended:

- Person Box geometry.
- Relationship lines.
- Borders.
- Connector structures.
- Other generated geometric elements.

---

## PO-150 Transparent Theme Elements

**Classification: THEME**

Where supported by the Theme Specification, decorative elements may use transparency.

The Theme determines the intended visual transparency.

The Press Output process determines whether that transparency is technically valid for the selected production workflow.

---

## PO-151 Essential Information

**Classification: SYSTEM-FIXED**

Transparency shall not be required in order to understand essential genealogical information.

Essential content shall remain clearly readable and structurally understandable without depending on subtle transparency effects.

---

## PO-152 Overprint

**Classification: PRODUCTION-VALIDATED**

Objects using overprint shall be evaluated according to the selected Production Profile and printer requirements.

Overprint shall not be introduced accidentally by the production pipeline.

Where overprint is intentionally used, its purpose shall be compatible with the intended printing process.

---

## PO-153 Black Text Overprint

**Classification: PRODUCTION-PROFILE DEPENDENT**

The Production Profile may specify whether appropriate small black text should overprint underlying colors.

Any such behaviour shall follow the requirements of the selected printing press or approved production workflow.

The Theme shall not independently determine press-specific overprint behaviour.

---

## PO-154 White Overprint

**Classification: PRODUCTION-CRITICAL**

White or near-white publication objects shall not unintentionally be configured to overprint where doing so could cause them to disappear or reproduce incorrectly.

Preflight shall identify inappropriate white-overprint conditions where applicable.

---

## PO-155 Overprint Preview

**Classification: PRODUCTION REVIEW**

Where overprint is present, production review should use a PDF viewer or professional preflight tool capable of accurately previewing overprint behaviour.

Ordinary screen appearance without overprint simulation shall not be relied upon as the sole verification method.

---

## PO-156 Fine Lines

**Classification: PRODUCTION-VALIDATED**

Fine graphical lines shall have explicit physical line widths suitable for reliable printing.

This applies particularly to:

- Relationship lines.
- Person Box borders.
- Header/footer separators.
- Decorative rules.

The Theme defines their intended line widths.

The Production Profile may establish a printer-specific minimum printable line width.

---

## PO-157 Hairlines

**Classification: PROHIBITED FOR REQUIRED GRAPHICS**

Required publication graphics shall not rely on device-dependent hairline widths.

Relationship lines and other essential graphical elements shall use explicit line-width values.

An unintended hairline detected in required chart geometry shall be treated as a production validation issue.

---

## PO-158 Minimum Line Width

**Classification: PRODUCTION PROFILE**

The Production Profile may define minimum line widths according to:

- Printing process.
- Ink/color composition.
- Paper.
- Printer capability.

Different minimums may be required for:

- Solid black lines.
- Colored lines.
- Reversed lines.
- Other production conditions.

A universal minimum line width shall not be hard-coded into the Theme specification.

---

## PO-159 Theme Line Width

**Classification: THEME / SYSTEM-VALIDATED**

The Theme shall define explicit line widths for applicable graphical elements.

Before production approval, those widths shall be checked against any minimum requirements imposed by the Production Profile.

If:

    Theme line width < Production minimum

the production configuration shall be considered incompatible with that Theme until the design or Production Profile is corrected.

The Press Output process shall not silently increase the line width.

---

## PO-160 Small Graphical Details

**Classification: PRODUCTION-VALIDATED**

Small graphical details shall remain sufficiently large and distinct for reliable printed reproduction.

Decorative details that cannot reproduce reliably under the selected printing conditions should generate a warning or failure according to their importance.

Essential genealogy information shall not depend on such fine details.

---

## PO-161 Knockout and Overprint Behaviour

**Classification: PRODUCTION-VALIDATED**

Where objects interact through knockout or overprint behaviour, the resulting appearance shall remain consistent with the approved publication design.

The production workflow shall not silently change intentional object interactions unless required by an explicitly approved production transformation.

---

## PO-162 Transparency Color Space

**Classification: PRODUCTION-VALIDATED**

Transparent objects and transparency groups shall use color information compatible with:

- PDF/X-4.
- The configured output intent.
- The selected Production Profile.

Transparency shall participate correctly in the production color-management workflow.

---

## PO-163 Blend Modes

**Classification: PERMITTED WHERE SUPPORTED**

PDF/X-4-compatible transparency blend modes may be used where required by approved publication styling.

Blend modes shall not be used for essential genealogy information where their reproduction could become ambiguous.

Printer-specific restrictions shall be represented through the Production Profile.

---

## PO-164 Transparency Preflight

**Classification: REQUIRED WHERE APPLICABLE**

Final production preflight shall evaluate applicable transparency requirements.

Checks may include:

- Invalid transparency.
- Unexpected transparency flattening.
- Transparency causing rasterization.
- Unsupported blend modes.
- Transparency color-space problems.
- Printer-specific transparency restrictions.

---

## PO-165 Overprint Preflight

**Classification: REQUIRED WHERE APPLICABLE**

Final production preflight shall evaluate applicable overprint conditions.

Checks should include where relevant:

- Unexpected overprint.
- White objects set to overprint.
- Inappropriate overprint settings.
- Printer-specific overprint requirements.

---

## PO-166 Fine Graphics Preflight

**Classification: REQUIRED**

Final production preflight shall evaluate fine graphical elements against applicable production requirements.

Checks may include:

- Hairlines.
- Lines below printer-defined minimum width.
- Unreliable fine graphical details.
- Thin reversed elements.
- Other printer-specific restrictions.

---

## PO-167 Production Transformation

**Classification: CONTROLLED**

If the printer requires a transformation that changes:

- Transparency.
- Overprint.
- Color handling.
- Fine graphical representation.

the transformation shall occur through a controlled production process.

The resulting PDF shall be considered a new production artifact and shall undergo the required validation and preflight again.

---

## PO-168 No Silent Production Repair

**Classification: PROHIBITED**

The Press Output process shall not silently repair production problems by modifying publication appearance.

For example, it shall not automatically:

- Increase line widths.
- Remove transparency.
- Change colors.
- Flatten pages.
- Change overprint settings.

without an explicitly defined production rule.

Where the Theme and Production Profile are incompatible, the condition shall be reported.

---

## PO-169 Transparency and Fine Graphics Failure

**Classification: PRODUCTION-CRITICAL**

The following shall constitute production-critical errors where applicable:

- Invalid transparency under the selected production standard.
- Unintended rasterization of essential chart content.
- Required relationship lines below the permitted production minimum.
- Essential graphics represented as device-dependent hairlines.
- White objects unintentionally configured to overprint.
- Overprint behaviour that causes required content to disappear.
- Production transformations that invalidate PDF/X-4 compliance.

A PDF containing an unresolved production-critical transparency, overprint, or fine-graphics error shall not be classified as press-ready.

---

## Transparency and Fine Graphics Responsibility Summary

| Property / Decision | Responsibility |
|---|---|
| Visual transparency | THEME |
| Transparency rendering | RENDERER |
| PDF/X-4 transparency validity | PRESS OUTPUT |
| Transparency flattening | NOT REQUIRED BY DEFAULT |
| Overprint requirement | PRODUCTION PROFILE |
| Overprint behaviour | RENDERER / PRESS OUTPUT |
| Relationship-line width | THEME |
| Minimum printable line width | PRODUCTION PROFILE |
| Hairline detection | PRESS PREFLIGHT |
| Automatic line-width correction | PROHIBITED |
| Transparency preflight | PRESS OUTPUT |
| Overprint preflight | PRESS OUTPUT |

---

## PDF/X-4 Graphics Principle

    Theme
      │
      ├── Colors
      ├── Line widths
      └── Transparency
              │
              ▼
           Renderer
              │
              ▼
           PDF/X-4
              │
              ├── Live transparency permitted
              ├── Vector graphics preserved
              └── Embedded text preserved
                       │
                       ▼
                    Preflight
                       │
                       ▼
                  PRESS-READY

---

## Design Principle

PDF/X-4 shall be treated as a modern print-production format.

Valid live transparency and vector content should be preserved rather than unnecessarily converted into legacy flattened or rasterized representations.

The Production Profile determines whether the selected printing environment imposes additional restrictions.

Essential genealogy content shall always remain clear, printable, and structurally intact.

# Chapter 7 – Preflight and Press-Ready Acceptance

## PO-170 Purpose

Every Production PDF shall undergo defined validation and preflight before it may be classified as press-ready.

The preflight process shall determine whether the generated PDF satisfies:

- The requirements of this Press Output Specification.
- The selected PDF production standard.
- The selected Production Profile.
- Applicable printer-specific requirements.

Press-ready status shall be an explicit validation result.

---

## PO-171 Validation Architecture

**Classification: SYSTEM-FIXED**

Production acceptance shall separate generation, artifact registration, inspection, compliance evaluation, conditional external preflight, conditional human authorization, and derived readiness.

```text
Publication + Theme + Production Profile
  → Publisher / Renderer
  → Candidate Production PDF
  → Controlled Artifact Registration (immutable PDF, SHA-256)
  → PDF Artifact Inspection
  → Production Compliance Evaluation
  → External Professional Preflight (when required)
  → Human Visual Approval (when required)
  → Production Readiness Evaluator
  → READY / NOT_READY / NOT_EVALUATED
```

Renderer Validation shall establish successful generation; Artifact Registration shall establish immutable identity; PDF Artifact Inspection shall obtain observable evidence; Production Compliance Evaluation shall determine applicable technical compliance. External preflight shall provide additional authoritative evidence when required. Human authorization shall remain separate from technical findings.

The Production Readiness Evaluator alone shall derive the final readiness result. No layer shall independently confer READY. All artifact-dependent evaluations shall refer to the exact controlled PDF.

---

## PO-172 Renderer Validation

**Classification: RENDERER INTERFACE**

Renderer validation shall confirm that the renderer successfully produced the publication requested by the application.

This includes checks defined by the Renderer Interface such as:

- Output PDF exists.
- Expected pages exist.
- Page dimensions are correct.
- Required publication content is present.
- Required fonts are present.
- Rendering completed without critical errors.

Passing Renderer validation does not by itself establish press readiness.

---

## PO-173 Application Press Validation

**Classification: APPLICATION FUNCTION**

The application shall perform automated checks against the Production Profile where technically practical.

These checks should include applicable requirements for:

- PDF production profile.
- Output intent.
- Page dimensions.
- Page boxes.
- Bleed.
- Fonts.
- Images.
- Color configuration.
- Fine graphical elements.
- Required production metadata.

The objective is to identify production problems before external professional preflight.

---

## PO-174 Professional Preflight

**Classification: CONDITIONAL PRODUCTION REQUIREMENT**

The Production Subsystem shall support independent professional PDF preflight when required by the Production Profile, printer requirements, or another mandatory production rule.

Preflight shall be capable of evaluating applicable PDF/X-4, fonts, ICC/color, images, geometry, bleed, transparency, overprint, and printer-specific conditions.

Technical compliance remains mandatory regardless of whether external preflight is required. Where authoritative internal evaluation is sufficient and no rule requires independent validation, external preflight shall not be mandatory.

Required preflight shall evaluate the exact controlled PDF and retain execution status, findings, evidence, and SHA-256 artifact association separately. Missing or inconclusive required evidence shall prevent READY; confirmed blocking failure shall contribute to NOT_READY.

Where external preflight is legitimately not required, its absence shall not prevent readiness. Passing preflight shall not independently establish readiness or replace required human authorization.

---

## PO-175 Independent Preflight

**Classification: PREFERRED**

Final preflight should be performed using tooling independent of the renderer that created the PDF.

For the Version 1 workflow, Adobe Acrobat Pro Preflight is an accepted independent professional preflight implementation.

Other professional preflight systems may be used provided that they can adequately validate the required production conditions.

---

## PO-176 Preflight Tool Independence

**Classification: ARCHITECTURAL REQUIREMENT**

This specification shall define what must be validated rather than permanently requiring one particular preflight product.

Adobe Acrobat Pro Preflight is an accepted Version 1 validation tool but shall not become part of the logical publication architecture.

A future equivalent professional preflight system may replace it.

---

## PO-177 Preflight Profile

**Classification: PRODUCTION CONFIGURATION**

The preflight process shall use a profile appropriate to the requested production output.

For Version 1, this shall include validation appropriate to:

    PDF/X-4

Additional printer-specific checks shall be applied where required by the Production Profile.

---

## PO-178 PDF/X-4 Verification

**Classification: REQUIRED PRODUCTION COMPLIANCE**

Every controlled PDF intended as PDF/X-4 shall be evaluated against the applicable PDF/X-4 requirements before it may be READY.

Verification shall examine the actual PDF's applicable structure, metadata, fonts, color, transparency, and output intent. PDF/X identification metadata, renderer success, or an embedded ICC profile alone shall not prove compliance.

Authoritative evidence may come from PDF Artifact Inspection, Production Compliance Evaluation, and external professional preflight where required. Each mandatory requirement shall have a supported compliance result. A confirmed failure contributes to NOT_READY; missing or inconclusive mandatory evidence remains NOT_EVALUATED unless a separate blocking failure exists.

All findings shall reference the exact controlled artifact and SHA-256. PDF/X-4 compliance alone shall not establish overall Production Readiness.

---

## PO-179 Production Profile Verification

**Classification: REQUIRED PRODUCTION COMPLIANCE**

Every controlled Production PDF shall be evaluated against the applicable mandatory requirements of its selected Production Profile.

Verification shall cover applicable production standard, ICC/color requirements, page dimensions and boxes, bleed, fonts, images, color spaces, total ink coverage, black production, transparency, overprint, fine graphics, and printer-specific restrictions.

Applicable requirements shall be determined from the controlled Production Property Catalog and Production Profile. Evidence may come from internal inspection, compliance evaluation, or external preflight where required.

A recognized or successfully loaded profile property is not evidence of PDF compliance. PASS requires authoritative evidence. Missing or inconclusive mandatory evidence remains NOT_EVALUATED; a confirmed mandatory failure contributes to NOT_READY.

All findings shall reference the exact controlled PDF and SHA-256. Profile verification alone shall not establish overall Production Readiness.

---

## PO-180 Printer-Specific Preflight

**Classification: CONDITIONAL**

Where the selected printing press supplies a preflight profile or documented technical requirements, those requirements shall be incorporated into final production validation where supported.

A generic PDF/X-4 preflight shall not override legitimate additional printer requirements.

---

## PO-181 Preflight Severity

**Classification: SYSTEM-FIXED**

Preflight findings shall be classified according to severity.

At minimum:

    INFORMATION
    WARNING
    ERROR

An `ERROR` represents a condition that prevents press-ready approval.

A `WARNING` represents a condition requiring review but which may not necessarily prevent approval.

`INFORMATION` records relevant production information without indicating a defect.

---

## PO-182 Production-Critical Error

**Classification: SYSTEM-FIXED**

A production-critical error is any condition that makes the PDF non-compliant with a mandatory production requirement.

Examples may include:

- Invalid PDF/X-4 output.
- Missing required output intent.
- Incorrect finished page dimensions.
- Missing required bleed.
- Unembedded required fonts.
- Missing publication content.
- Missing required images.
- Images below mandatory minimum resolution.
- Invalid page-box geometry.
- Printer-prohibited color configuration.
- Essential graphics below mandatory printable limits.

Any unresolved production-critical error shall prevent press-ready approval.

---

## PO-183 Warning

**Classification: REVIEW REQUIRED**

Warnings shall be recorded and presented for review.

A warning may identify a condition that:

- Is unusual but technically valid.
- Approaches a production threshold.
- Requires human judgment.
- Is permitted by PDF/X-4 but discouraged by the printer.

A warning shall not automatically be treated as either PASS or FAIL without considering the applicable production rule.

---

## PO-184 Informational Finding

**Classification: NON-BLOCKING**

Informational findings may document characteristics such as:

- PDF version.
- Number of pages.
- Fonts used.
- Color spaces present.
- Output intent identity.
- Image resolutions.
- Page dimensions.

Informational findings shall not prevent press-ready approval.

---

## PO-185 Preflight Result States

**Classification: SYSTEM-FIXED**

The Production Subsystem shall maintain external preflight execution status, technical compliance result, warning authorization, and derived Production Readiness as separate concepts.

Execution status shall distinguish not performed, in progress, completed, unable to complete, and not required. Successful execution shall not imply technical compliance.

For a completed evaluation with sufficient evidence, the preflight compliance result shall be:

- `PASS`: applicable mandatory checks passed without unresolved warnings requiring review.
- `PASS_WITH_WARNINGS`: applicable mandatory checks passed and noncritical warnings were documented and accepted where required.
- `FAIL`: one or more applicable mandatory checks failed.

Insufficient or inconclusive mandatory evidence shall yield `NOT_EVALUATED`; preflight legitimately not required shall be recorded as `NOT_REQUIRED`, not as a successful run.

Human warning acceptance shall be a separate dated authorization associated with the findings and authorized person or role. It shall not convert a mandatory technical failure to PASS.

Execution records, findings, reports, and authorizations shall reference the exact controlled PDF and SHA-256. Preflight results shall feed the Production Readiness Evaluator but shall not independently confer READY.

---

## PO-186 Warning Approval

**Classification: CONTROLLED PRODUCTION DECISION**

Where a Production PDF passes with warnings, warnings requiring human review shall be explicitly accepted before the PDF receives final press-ready approval.

The acceptance should identify:

- Warning.
- Reason for acceptance.
- Person or role approving it.
- Date/time of approval.

This prevents warnings from being silently ignored.

---

## PO-187 Automatic Press-Ready Approval

**Classification: SYSTEM-FIXED / DERIVED PRODUCTION READINESS**

The Production Readiness Evaluator shall automatically derive readiness for each exact controlled Production PDF from authoritative compliance evidence and applicable human authorizations.

READY requires all applicable mandatory technical requirements to pass, verified artifact integrity, satisfactory PDF/X-4 and Production Profile compliance, successful external preflight where required, valid human approval where required, and resolution of warnings requiring authorization.

The evaluator shall return `NOT_READY` for an established blocking failure, rejection, or applicable approval revocation; `NOT_EVALUATED` where no blocking failure exists but mandatory evidence or authorization remains incomplete; and `READY` only when all applicable conditions are satisfied.

Legitimately not-required preflight or human approval shall not block readiness. READY shall not be independently assigned or manually overridden. Changes in evidence, approval validity, or artifact integrity shall require reevaluation. Readiness shall not substitute for genealogy/content approval.

---

## PO-188 Press-Ready Status

**Classification: SYSTEM-MANAGED / DERIVED PRODUCTION READINESS**

Production Readiness shall be determined for each exact controlled PDF identified by SHA-256, not generically for a Project, Publication, Theme, or Production Profile.

The system shall distinguish artifact identity, lifecycle status, technical findings, human authorizations, and derived readiness.

Readiness outcomes shall be `READY` (all applicable mandatory requirements passed and authorizations valid), `NOT_READY` (blocking failure, rejection, or applicable revocation), or `NOT_EVALUATED` (no blocking failure but incomplete mandatory evidence or authorization).

Readiness shall not be an independently editable flag. A cached result is permissible only if traceable to authoritative evidence and recomputable.

Projects may contain READY, NOT_READY, NOT_EVALUATED, superseded, and preview artifacts. SUPERSEDED is a lifecycle designation distinct from historical readiness. The application shall identify the current production master and preserve earlier artifacts' findings and approvals.

---

## PO-189 Immutable Approved Artifact

**Classification: SYSTEM-FIXED / ARTIFACT INTEGRITY**

Every registered controlled Production PDF shall be immutable from registration, including during inspection, compliance evaluation, required external preflight, human approval, readiness evaluation, delivery, and archival.

The registered PDF bytes and SHA-256 checksum shall be preserved. No production operation shall modify the artifact in place.

Any change to genealogy, publication content, Theme, layout, Production Profile, renderer configuration, PDF content or structure, or color characteristics shall produce a newly registered controlled artifact with its own checksum and applicable inspections, evaluations, preflight, and authorizations.

Earlier findings and approvals shall not automatically transfer. Historical artifacts and records shall remain distinguishable. An artifact whose integrity cannot be verified shall not be READY.

Immutability shall apply equally to READY, NOT_READY, and NOT_EVALUATED artifacts.

---

## PO-190 Approval Invalidated by Change

**Classification: SYSTEM-FIXED / ARTIFACT CHANGE CONTROL**

Compliance findings, preflight results, human authorizations, and derived readiness shall apply only to the exact controlled PDF and SHA-256 against which they were established.

Registered PDFs shall not be modified in place. Changes to PDF bytes, including metadata, fonts, images, colors, content, or production configuration, shall require a new controlled artifact and its own applicable inspection, compliance evaluation, preflight, authorization, and readiness determination.

Evidence and approvals shall not automatically transfer to the new artifact. A checksum mismatch shall be recorded as an integrity failure and prevent READY.

Historical evidence and approvals of an unchanged earlier artifact shall be preserved. Designating it SUPERSEDED shall change its lifecycle designation, not rewrite its historical technical findings or readiness. Each artifact shall be evaluated independently.

---

## PO-191 File Integrity

**Classification: SYSTEM-FIXED / ARTIFACT INTEGRITY**

The Production Subsystem shall calculate and retain a SHA-256 checksum from the actual PDF bytes for every controlled Production PDF at registration.

The registered checksum shall identify the exact immutable artifact and be associated with inspection findings, compliance evaluations, external preflight, human authorizations, and production records.

Integrity verification shall recalculate SHA-256 from the actual PDF bytes and compare it with the registered checksum before final readiness and delivery. Filename, path, job identifier, or metadata shall not substitute for this comparison.

A mismatch shall be recorded as an integrity failure and prevent READY. Missing mandatory verification shall prevent READY unless a separate blocking failure already establishes NOT_READY.

The registered checksum shall not be silently updated to accommodate modified bytes. Different bytes require a new controlled artifact. Historical checksums and records shall be preserved. SHA-256 verification establishes identity and integrity, not technical compliance.

---

## PO-192 Press-Ready Record

**Classification: SYSTEM-MANAGED**

The Production Subsystem shall retain a production record for every controlled Production PDF, regardless of its eventual readiness result. The record shall be established at artifact registration, before compliance evaluation.

It shall identify the exact PDF and SHA-256 checksum and retain or reference, where applicable: production job and Project identifiers; output filename and generation time; renderer name/version; effective Theme and Production Profile identifiers/versions; PDF standard and ICC output intent; application inspection and compliance findings; required external preflight; required human approvals and warning authorizations; and derived Production Readiness.

Failed, incomplete, approved, and superseded artifacts shall retain their historical production records. Readiness shall be derived from authoritative evidence, not maintained as an independently editable approval field.

---

## PO-193 Preflight Report

**Classification: PRODUCTION RECORD**

Where the professional preflight system can produce a report, the report should be retained with the production record.

The report may be:

- Machine-readable.
- Human-readable.
- PDF.
- XML.
- Another supported format.

The report shall be associated with the exact PDF that was preflighted.

---

## PO-194 External Preflight Workflow

**Classification: VERSION 1 PERMITTED**

Where required external professional preflight cannot be fully automated, Version 1 may use a controlled manual workflow.

The workflow shall submit the exact controlled Production PDF, associate the preflight report and findings with its SHA-256, record execution status separately from compliance findings, and make authoritative evidence available to the Production Readiness Evaluator.

External preflight shall be performed where required by applicable production requirements. Its completion or success shall not independently confer readiness.

The evaluator shall derive READY, NOT_READY, or NOT_EVALUATED from all applicable compliance evidence and required authorizations. External preflight tooling shall remain independent of the rendering architecture.

---

## PO-195 Future Automated Preflight

**Classification: FUTURE-CAPABLE ARCHITECTURE**

The architecture shall permit future integration with an automated professional preflight system.

Such integration may allow:

    Generate
       ↓
    Validate
       ↓
    Preflight
       ↓
    Approve

to occur as one controlled application workflow.

The logical acceptance requirements shall remain the same whether professional preflight is manual or automated.

---

## PO-196 Printer Preflight

**Classification: EXTERNAL VALIDATION**

A printing press may perform its own preflight after receiving the approved PDF.

Printer preflight may identify requirements specific to:

- Printing equipment.
- Paper stock.
- Finishing.
- Binding.
- Imposition.
- Internal production workflow.

A legitimate printer rejection shall cause the production requirements to be reviewed and, where necessary, the publication regenerated.

---

## PO-197 Printer Modification

**Classification: CONTROLLED**

The approved press-ready master PDF should not be silently modified by the printer without notification where the modification affects publication content or production characteristics.

If the printer requires a substantive change, the preferred workflow is:

    Printer reports requirement
              ↓
    Production Profile updated
              ↓
    Application regenerates PDF
              ↓
    Validation
              ↓
    Preflight
              ↓
    New approved PDF

---

## PO-198 Imposition

**Classification: OUTSIDE APPLICATION SCOPE BY DEFAULT**

Press imposition shall normally remain the responsibility of the printing press.

The Family Book application shall produce publication pages in logical reading order.

It shall not normally rearrange pages into:

- Printer spreads.
- Signatures.
- Plates.
- Press sheets.

unless a future explicit production requirement introduces such functionality.

---

## PO-199 Production Master

**Classification: SYSTEM-MANAGED**

The approved press-ready PDF shall be treated as the production master for that generation.

Copies supplied to:

- Printer.
- Archive.
- Project administrator.

should be derived from the identical approved artifact rather than independently regenerated without need.

---

## PO-200 Delivery Verification

**Classification: REQUIRED PRODUCTION CONTROL**

Before delivery, the Production Subsystem or controlled workflow shall verify that the selected PDF is identical to the controlled production master currently classified as READY.

Verification shall compare SHA-256 calculated from the actual delivery bytes with the registered checksum.

Delivery shall not proceed if checksums differ, the selected artifact is not READY, or mandatory integrity verification cannot be completed.

The delivery record shall identify the exact controlled artifact and SHA-256. Delivery integrity verification shall not replace technical compliance or readiness evaluation.

---

## PO-201 Failed Production Artifact

**Classification: SYSTEM-MANAGED**

A failed Production PDF may be retained for diagnostic purposes.

It shall be clearly identified as:

    NOT PRESS-READY

A failed artifact shall not be placed in a location or workflow where it could easily be mistaken for the approved production master.

---

## PO-202 Superseded Press-Ready Artifact

**Classification: SYSTEM-MANAGED**

When a newer press-ready PDF supersedes an earlier approved version, the earlier artifact may remain archived.

Its status shall indicate that it is:

    SUPERSEDED

rather than deleting its historical approval record.

---

## PO-203 Acceptance Checklist

**Classification: REQUIRED**

Before a controlled Production PDF may be classified as READY, the Production Readiness Evaluator shall confirm:

1. Renderer validation passed.
2. The controlled PDF exists and its SHA-256 integrity is verified.
3. Required PDF/X-4 compliance passed.
4. Correct finished page dimensions were verified.
5. Required page boxes were verified.
6. Required bleed was verified.
7. Required ICC output intent was verified.
8. Required fonts were embedded.
9. Font substitution was not detected.
10. Arabic text integrity was verified.
11. Required images passed applicable resolution checks.
12. Required vector content was preserved.
13. Applicable transparency requirements passed.
14. Applicable overprint requirements passed.
15. Fine graphical requirements passed.
16. Printer-specific requirements passed where applicable.
17. No unresolved production-critical errors remain.
18. Warnings requiring authorization were reviewed and accepted.
19. External professional preflight passed where required.
20. Required human visual approval was granted where applicable.

Every applicable mandatory condition shall have authoritative evidence associated with the exact artifact. Legitimately NOT_REQUIRED or NOT_APPLICABLE conditions shall not prevent readiness.

A blocking failure yields NOT_READY. Where no blocking failure exists but required evidence or authorization remains incomplete, readiness is NOT_EVALUATED. This checklist shall not operate as an independent approval mechanism.

---

## PO-204 Final Acceptance Rule

**Classification: SYSTEM-FIXED**

The Production Readiness Evaluator shall derive the final result for each exact controlled Production PDF from authoritative compliance evidence and required authorizations, applying this precedence:

- `NOT_READY` where a mandatory compliance or integrity failure, required human rejection, or applicable approval revocation is established.
- `NOT_EVALUATED` where no blocking failure exists but required technical evidence, external preflight, human authorization, or integrity verification remains incomplete.
- `READY` only where all applicable mandatory requirements have passed, artifact integrity is verified, required preflight has passed, required authorizations are valid, and no blocking or unresolved mandatory condition remains.

Legitimately NOT_REQUIRED or NOT_APPLICABLE preflight and human approval shall not block READY.

Readiness shall be derived for the exact SHA-256-identified artifact and shall not be manually assigned or overridden. No individual validation, preflight, or approval operation shall independently confer READY.

---

## PO-205 Press-Ready Label

**Classification: APPLICATION FUNCTION**

The application shall clearly distinguish an approved press-ready artifact from ordinary generated PDFs.

For example:

    Output Type:      Press-Ready PDF
    Standard:         PDF/X-4
    Status:           PRESS-READY
    Preflight:        PASS
    Production Profile: <profile>
    Generated:        <date/time>
    Checksum:         <SHA-256>

This information belongs to the application record and need not appear visibly on the printed publication pages.

---

## PO-206 No Visual-Only Approval

**Classification: PROHIBITED**

A PDF shall not receive press-ready approval solely because it appears visually correct on screen.

Visual review cannot reliably establish conditions such as:

- Font embedding.
- ICC output intent.
- PDF/X compliance.
- Image effective resolution.
- Page-box correctness.
- Overprint behaviour.
- Total ink coverage.
- Other prepress requirements.

Visual review may supplement but shall not replace technical preflight.

---

## PO-207 No Preflight-Only Content Approval

**Classification: SYSTEM-FIXED**

Professional preflight verifies technical production characteristics but does not prove that the genealogy or publication content is correct.

Content approval and press approval are separate concerns.

Therefore:

    Publication Approval
          +
    Press Output Approval
          =
    Publication ready for printing

A technically perfect PDF containing incorrect genealogy is not an acceptable final publication.

---

## PO-208 Production Acceptance Boundary

The final production boundary shall preserve separate publication/content approval and technical Production Readiness:

```text
Genealogy / Content
  → Publication Approval
  → Publication Model
  → Publisher + Theme + Production Profile
  → Renderer
  → Candidate Production PDF
  → Controlled Artifact Registration (immutable PDF, SHA-256)
  → PDF Artifact Inspection
  → Production Compliance Evaluation
  → External Professional Preflight (when required)
  → Human Visual Approval (when required)
  → Production Readiness Evaluator
  → READY / NOT_READY / NOT_EVALUATED
  → Printing Press (only when READY and delivery integrity verified)
```

Readiness shall be derived from authoritative compliance evidence and required authorizations. Technical readiness shall not replace genealogy or publication-content approval. No individual validation layer shall independently authorize printing.

---

## Press-Ready State Model

The Production Subsystem shall distinguish production workflow progression, derived readiness, and artifact lifecycle; these shall not be combined into one state machine.

### Production Workflow

```text
Production PDF Generated
  → Controlled Artifact Registered
  → Artifact Inspection
  → Production Compliance Evaluation
  → External Preflight (when required)
  → Human Approval (when required)
  → Production Readiness Evaluation
```

Required evaluations and approvals may remain pending, fail, or require corrective action. Their results shall be retained as authoritative evidence for the controlled artifact.

### Derived Production Readiness

- `READY`: All applicable mandatory requirements passed and required authorizations are valid.
- `NOT_READY`: A blocking failure, rejection, or applicable approval revocation exists.
- `NOT_EVALUATED`: No blocking failure exists, but mandatory evidence or authorization remains incomplete.

Readiness shall be derived, not independently editable.

### Artifact Lifecycle

Lifecycle information shall independently identify registered, current-master, delivered, superseded, and archived artifacts. SUPERSEDED shall not be treated as a technical compliance failure or erase historical findings.

### Delivery Boundary

Only a controlled PDF with current readiness READY and verified delivery integrity may proceed to the printing press. Delivery shall not modify the registered PDF or historical evidence.

---

## Acceptance Responsibility Summary

| Activity | Responsibility |
|---|---|
| Publication/content approval | USER / PUBLICATION WORKFLOW |
| Renderer validation | APPLICATION / RENDERER INTERFACE |
| Controlled artifact registration and SHA-256 integrity | PRODUCTION SUBSYSTEM |
| PDF artifact inspection | PDF ARTIFACT INSPECTOR |
| Technical production compliance | PRODUCTION COMPLIANCE EVALUATOR |
| External professional preflight, where required | PRODUCTION WORKFLOW / EXTERNAL PREFLIGHT |
| PDF/X-4 compliance evaluation | PRODUCTION COMPLIANCE EVALUATOR, USING AUTHORITATIVE EVIDENCE |
| Printer-specific compliance | PRODUCTION PROFILE / PRODUCTION COMPLIANCE EVALUATOR |
| Warning review and human visual approval, where required | AUTHORIZED USER / PRODUCTION ROLE |
| Final Production Readiness | PRODUCTION READINESS EVALUATOR |
| Delivery integrity verification | PRODUCTION SUBSYSTEM / CONTROLLED DELIVERY WORKFLOW |
| Printer's own preflight | PRINTING PRESS |
| Imposition | PRINTING PRESS BY DEFAULT |
| Modification of controlled artifact | PROHIBITED |
| Regeneration after changes | APPLICATION / PRODUCTION WORKFLOW |

No responsibility identified here shall independently confer READY except through the derived Production Readiness Evaluator result. Artifact-dependent evidence shall reference the exact controlled PDF.

---

## Design Principle

Production Readiness is a derived compliance determination, not a filename, PDF type, or independently assigned approval status.

Every controlled Production PDF shall be registered with a SHA-256 checksum and remain immutable from registration.

Technical compliance shall be established through authoritative inspection, Production Compliance Evaluation, and external professional preflight where required. Human visual approval shall remain a separate authorization where applicable.

The Production Readiness Evaluator shall derive READY, NOT_READY, or NOT_EVALUATED from applicable evidence and required authorizations.

Only a controlled Production PDF classified READY may be delivered to the printing press, after delivery integrity verification.

Any change to registered PDF bytes requires a new controlled artifact and its own applicable validation and authorization. Historical artifacts and associated evidence shall remain preserved.

# Chapter 8 – Production Profile Definition

## PO-209 Purpose

A Production Profile shall define the technical printing requirements applicable to a particular production workflow.

The Production Profile allows the same:

- Genealogy.
- Publication Model.
- Theme.
- Chart layout.

to be prepared for different printing conditions without modifying the underlying publication design.

---

## PO-210 Production Profile Entity

**Classification: APPLICATION CONFIGURATION**

The application shall support a Production Profile containing the production parameters required to generate and validate a press-ready PDF.

A Production Profile represents printing requirements rather than publication content.

Examples may include:

- Commercial printer profile.
- Development/test profile.
- Standard digital-print profile.
- Printer-specific production profile.

---

## PO-211 Production Profile Identity

**Classification: SYSTEM-MANAGED**

Each Production Profile shall have a unique internal identity.

A profile should contain at minimum:

- Profile ID.
- Profile name.
- Profile version.
- Status.
- Description where required.

Example:

    Profile ID:     PP-0003
    Name:           Muscat Printer – Family Book
    Version:        1
    Status:         Active

The exact identifier format is an implementation decision.

---

## PO-212 Profile Versioning

**Classification: SYSTEM-MANAGED**

Production Profiles used for approved production output shall be versioned.

Changing a production requirement that could affect generated output or validation shall create a new profile version rather than silently altering the historical configuration associated with an approved PDF.

This supports reproducibility of previous production jobs.

---

## PO-213 Profile Status

**Classification: SYSTEM-MANAGED**

A Production Profile shall support lifecycle status sufficient to distinguish usable and historical configurations.

At minimum:

    ACTIVE
    INACTIVE

The implementation may additionally support:

    DRAFT
    SUPERSEDED

where useful.

Only an appropriate active/approved profile shall be used for final production generation.

---

## PO-214 Printer Information

**Classification: OPTIONAL PRODUCTION METADATA**

A Production Profile may identify the printing provider for which it was created.

Information may include:

- Printer/company name.
- Profile description.
- Internal reference.
- Technical contact reference.
- Date requirements were received.

This information is operational metadata and shall not affect genealogy.

---

## PO-215 PDF Standard

**Classification: REQUIRED**

The Production Profile shall identify the required production PDF standard.

For Version 1, the normal value shall be:

    PDF/X-4

A future Production Profile may specify another supported standard only where the application and Renderer Adapter explicitly support it.

---

## PO-216 Finished Page Size

**Classification: VALIDATION REQUIREMENT**

The Production Profile may constrain permitted finished page sizes.

For example:

    A4
    A3

The actual page size remains defined by the publication.

The Production Profile validates whether that size is acceptable to the intended printing workflow.

It shall not silently resize the publication.

---

## PO-217 Mixed Page Sizes

**Classification: PRODUCTION CONFIGURATION**

The Production Profile shall indicate whether mixed finished page sizes are permitted within the same production PDF where this capability is required.

If the publication contains mixed page sizes but the selected printer does not accept them, production validation shall fail.

---

## PO-218 Mixed Orientation

**Classification: PRODUCTION CONFIGURATION**

The Production Profile shall indicate whether mixed portrait and landscape pages are accepted.

If the publication requires mixed orientation and the selected production workflow prohibits it, the incompatibility shall be reported.

The Press Output process shall not rotate or redesign charts silently.

---

## PO-219 Bleed Requirement

**Classification: PRODUCTION CONFIGURATION**

The Production Profile shall define the required bleed.

Bleed may be specified:

- Uniformly for all edges, or
- Individually per edge.

Example:

    Top:       3 mm
    Right:     3 mm
    Bottom:    3 mm
    Left:      3 mm

A value of zero shall be permitted where no bleed is required.

---

## PO-220 Printer Marks

**Classification: PRODUCTION CONFIGURATION**

The Production Profile shall define whether printer marks are required.

Possible requirements may include:

- No marks.
- Crop marks.
- Registration marks.
- Color bars.
- Other explicitly supported marks.

The default shall not assume that marks are required.

---

## PO-221 ICC Output Profile

**Classification: REQUIRED WHERE APPLICABLE**

The Production Profile shall identify the ICC output profile required for the intended printing conditions.

The configuration should identify:

- ICC profile resource.
- Profile description.
- Profile identity/checksum where practical.

The ICC profile itself shall be validated before production rendering.

---

## PO-222 ICC Source

**Classification: PRODUCTION METADATA**

The Production Profile should record the source of the selected ICC profile where practical.

Examples include:

    Printer supplied
    Printer specified
    Industry standard
    Development/test

This assists future production review.

---

## PO-223 Color-Space Requirements

**Classification: PRODUCTION CONFIGURATION**

The Production Profile may define permitted or prohibited color spaces.

Requirements may apply to:

- Raster images.
- Vector graphics.
- Text.
- Other publication elements.

The configuration shall reflect the printer's actual workflow rather than automatically requiring all content to be CMYK.

---

## PO-224 Total Ink Coverage

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

Where required by the printer, the Production Profile may define a maximum permitted total ink coverage.

If no such requirement is provided, the application shall not invent a printer-specific limit.

---

## PO-225 Black Production Rules

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

Where supplied by the printer, the Production Profile may define requirements concerning:

- Small black text.
- Black vector lines.
- Rich black.
- Overprint behaviour.

These requirements shall remain production configuration rather than Theme properties.

---

## PO-226 Raster Image Resolution

**Classification: PRODUCTION CONFIGURATION**

The Production Profile shall be capable of defining minimum effective raster-image resolution requirements.

Different requirements may be defined for:

- Continuous-tone images.
- Raster line art.
- Other supported image categories.

The profile may distinguish between:

- Recommended resolution.
- Warning threshold.
- Mandatory minimum.

---

## PO-227 Image Compression Requirements

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

Where the printer imposes image-compression restrictions, they may be represented in the Production Profile.

The application shall not unnecessarily reduce image quality merely to minimize file size.

---

## PO-228 Minimum Line Width

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

The Production Profile may define minimum printable line widths.

Different limits may be specified where required for:

- Solid black lines.
- Colored lines.
- Reversed lines.
- Other production conditions.

Theme line widths shall be validated against these requirements.

---

## PO-229 Transparency Requirements

**Classification: PRODUCTION CONFIGURATION**

The Production Profile shall indicate any printer-specific restrictions concerning transparency.

For the normal PDF/X-4 workflow:

    Live transparency permitted

shall be supported.

A printer requirement to flatten transparency shall be represented explicitly rather than assumed.

---

## PO-230 Overprint Requirements

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

Printer-specific overprint requirements may be represented in the Production Profile.

These may include rules concerning:

- Black text.
- Black lines.
- White overprint.
- Other explicitly specified production conditions.

---

## PO-231 Font Requirements

**Classification: PRODUCTION CONFIGURATION**

The Production Profile may define additional printer-specific font requirements.

The general production requirements remain:

- Required fonts embedded.
- No unintended substitution.
- Correct Arabic rendering.

Printer-specific restrictions may supplement these requirements.

---

## PO-232 Preflight Profile

**Classification: PRODUCTION CONFIGURATION**

The Production Profile shall identify the preflight requirements applicable to the production job.

This may include:

- Standard PDF/X-4 preflight.
- Printer-provided preflight profile.
- Additional application checks.
- Other approved professional preflight rules.

---

## PO-233 Human Approval Requirement

**Classification: PRODUCTION CONFIGURATION**

The Production Profile may specify whether human approval is required after technical preflight.

For example:

    Human approval required: Yes

may be appropriate for final commercial production.

A development profile may permit:

    Human approval required: No

---

## PO-234 Printer-Supplied Specification

**Classification: PRODUCTION SOURCE**

Where a printer supplies a technical specification document, the Production Profile shall represent the applicable requirements from that specification.

The original printer specification should be retained or referenced where practical for audit and future review.

---

## PO-235 Unknown Printer Requirement

**Classification: CONTROLLED**

If a printer requirement cannot be represented by the current Production Profile model, it shall not be silently ignored.

The requirement shall be reviewed to determine whether:

- Existing configuration can represent it.
- A new Production Profile property is required.
- A manual validation rule is sufficient.
- The requirement is outside application scope.

---

## PO-236 Profile Validation

**Classification: SYSTEM-FIXED**

Before a Production Profile may be used for press-ready generation, the application shall validate its required configuration.

Validation shall include where applicable:

- PDF standard supported.
- ICC profile available.
- Bleed values valid.
- Page-size constraints valid.
- Resolution requirements valid.
- Line-width requirements valid.
- Preflight requirements identifiable.

An incomplete required production configuration shall prevent final production generation.

---

## PO-237 Theme Compatibility

**Classification: SYSTEM-VALIDATED**

Before production generation, the application shall determine whether the Effective Theme is compatible with the selected Production Profile where practical.

For example:

    Theme relationship line:
        0.20 pt

    Production Profile minimum:
        0.25 pt

Result:

    INCOMPATIBLE

The application shall report the conflict.

It shall not silently change the Theme.

---

## PO-238 Publication Compatibility

**Classification: SYSTEM-VALIDATED**

The Publication Model shall be validated against applicable Production Profile constraints.

Examples include:

- Unsupported page size.
- Mixed orientation prohibited by printer.
- Required bleed unavailable.
- Required image below minimum resolution.

Incompatibility shall be resolved before press-ready generation.

---

## PO-239 Development Production Profile

**Classification: REQUIRED FOR DEVELOPMENT WORKFLOW**

The project may maintain a Development Production Profile for testing the complete PDF/X-4 pipeline without representing a specific commercial printer.

For example:

    Name:
        Development PDF/X-4

    PDF Standard:
        PDF/X-4

    ICC Output Intent:
        Development/test ICC profile

    Purpose:
        Pipeline and renderer validation

Output generated using this profile shall not automatically be considered approved for commercial printing.

---

## PO-240 Printer Production Profile

**Classification: PRODUCTION**

A printer-specific Production Profile shall represent the requirements applicable to a real production job.

Where available, its configuration shall originate from the printer's documented requirements.

Example:

    Production Profile
    ──────────────────────────────────
    Name:               Printer A – Family Book
    PDF Standard:       PDF/X-4
    Finished Size:      A4
    Bleed:              3 mm
    ICC Profile:        <printer profile>
    Image Resolution:   ≥ <printer requirement>
    Minimum Line:       <printer requirement>
    Transparency:       Accepted
    Preflight:          <required profile>
    Human Approval:     Required

The values above are illustrative; actual values shall come from the selected printing provider.

---

## PO-241 Profile Selection

**Classification: USER / PRODUCTION WORKFLOW**

Before generating a final Production PDF, the appropriate Production Profile shall be selected.

The selected profile shall be recorded with the production job.

The user shall not be required to manually reconstruct all press settings for every generation.

---

## PO-242 Configuration Interface

**Classification: APPLICATION FUNCTION**

Production Profiles should be manageable through an application configuration interface.

The interface should allow authorized users to:

- Create a Production Profile.
- Edit a draft profile.
- Review profile requirements.
- Activate a profile.
- Duplicate a profile.
- Supersede a profile.
- Inspect historical versions.

Normal family-book editing shall remain separate from production-profile administration.

---

## PO-243 Advanced Configuration

**Classification: AUTHORIZED FUNCTION**

Production Profile configuration contains technical printing parameters and should therefore be treated as advanced configuration.

The application should not require ordinary genealogy/content users to understand:

- ICC profiles.
- PDF page boxes.
- Total ink coverage.
- Overprint.
- Preflight profiles.

These settings should normally be configured by an administrator or production-aware user.

---

## PO-244 Profile Reuse

**Classification: APPLICATION FUNCTION**

A Production Profile may be reused across multiple publications where the same printing requirements apply.

For example, a printer-specific profile may be reused for subsequent editions printed under the same production conditions.

The profile shall nevertheless remain versioned so that changed printer requirements can be represented safely.

---

## PO-245 Profile Duplication

**Classification: APPLICATION FUNCTION**

An existing Production Profile may be duplicated as the starting point for a new profile.

This is useful where:

- A printer changes one requirement.
- Another printer uses similar specifications.
- A development profile is adapted for production.

The new profile shall receive its own identity/version relationship as appropriate.

---

## PO-246 Historical Reproducibility

**Classification: SYSTEM-FIXED**

A Production Profile version associated with an approved press-ready PDF shall remain available for historical reference.

Future changes to the current Production Profile shall not alter the configuration record associated with previous approved PDFs.

---

## PO-247 Production Profile Minimum Data

A Production Profile intended for final production shall be capable of representing at least:

| Property | Requirement |
|---|---|
| Profile identity | REQUIRED |
| Profile version | REQUIRED |
| Profile status | REQUIRED |
| PDF standard | REQUIRED |
| Finished-page constraints | WHERE APPLICABLE |
| Mixed orientation permission | WHERE APPLICABLE |
| Bleed | REQUIRED |
| Printer marks | REQUIRED |
| ICC output intent | REQUIRED WHERE APPLICABLE |
| Color-space requirements | WHERE APPLICABLE |
| Image resolution | WHERE IMAGES EXIST |
| Minimum line width | WHERE SPECIFIED |
| Transparency requirements | WHERE SPECIFIED |
| Overprint requirements | WHERE SPECIFIED |
| Font requirements | GENERAL + PRINTER-SPECIFIC |
| Preflight requirements | REQUIRED |
| Human approval requirement | REQUIRED |
| Printer/source reference | RECOMMENDED |

---

## PO-248 Information to Request From Printer

Before creating a printer-specific Production Profile, the following information should be requested where applicable:

1. Required PDF standard.
2. Finished page size accepted.
3. Whether mixed portrait/landscape pages are accepted.
4. Required bleed.
5. Whether crop or other printer marks are required.
6. Required or recommended ICC profile.
7. Permitted color spaces.
8. Image-resolution requirements.
9. Maximum total ink coverage if specified.
10. Minimum printable line widths if specified.
11. Transparency restrictions if any.
12. Overprint requirements if any.
13. Font restrictions if any.
14. Printer-specific preflight profile if available.
15. Any additional PDF production requirements.

The printer's documented specification shall remain the authoritative source for printer-specific requirements.

---

## PO-249 Production Profile Boundary

The configuration relationship shall be:

    Publication
        │
        ├── Genealogy
        ├── Publication Model
        └── Effective Theme
                 │
                 │
                 + Production Profile
                 │
                 ▼
             Renderer
                 │
                 ▼
              PDF/X-4
                 │
                 ▼
              Preflight
                 │
                 ▼
             PRESS-READY

The Production Profile modifies production preparation and validation.

It does not modify genealogy.

---

## PO-250 Production Profile Completion

A Production Profile shall be considered ready for production use when:

1. Required configuration fields are complete.
2. Required ICC resources are available.
3. The PDF standard is supported.
4. Applicable printer requirements have been represented.
5. The profile passes configuration validation.
6. The profile has been activated or otherwise approved for production use.

---

## Production Profile Example

    Profile
    ──────────────────────────────────────────
    Name                    Printer A
    Version                 1
    Status                  ACTIVE

    PDF
    ──────────────────────────────────────────
    Standard                PDF/X-4

    Page
    ──────────────────────────────────────────
    Finished Size           A4
    Mixed Orientation       Allowed
    Bleed                   3 mm
    Printer Marks           None

    Color
    ──────────────────────────────────────────
    ICC Output Intent       <printer ICC>
    RGB                     <printer rule>
    CMYK                    <printer rule>
    Total Ink Coverage      <printer rule>

    Images
    ──────────────────────────────────────────
    Continuous Tone         <printer requirement>
    Raster Line Art         <printer requirement>

    Graphics
    ──────────────────────────────────────────
    Minimum Line Width      <printer requirement>
    Transparency            <printer requirement>
    Overprint               <printer requirement>

    Fonts
    ──────────────────────────────────────────
    Embedding               Required

    Validation
    ──────────────────────────────────────────
    Preflight               PDF/X-4 +
                            printer requirements
    Human Approval          Required

The example demonstrates structure only.

Printer-specific values shall not be invented by the application.

---

## Design Principle

The Theme answers:

    "How should the family book look?"

The Production Profile answers:

    "Under what technical conditions will this
     family book be printed?"

The renderer combines those requirements to produce the Production PDF.

Preflight verifies that the resulting PDF satisfies them.

Keeping these concerns separate allows the same family book and Theme to be produced correctly for different printers without redesigning the publication.

## PS-447 Hairline Detection

**Classification: PREFLIGHT**

Detection of device-dependent hairlines or graphical elements below
permitted production limits belongs to Press Output validation and
preflight.

Hairline findings shall not become persistent Production Profile
values except for the threshold against which they are evaluated.

---

# 8A.11 – Transparency

## PS-448 Transparency Requirement

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

The Production Profile shall be capable of representing
printer-specific transparency restrictions where supplied.

The Version 1 PDF/X-4 workflow shall not assume that valid live
transparency must be flattened.

---

## PS-449 Visual Transparency

**Classification: THEME**

The visual use and amount of transparency belong to Theme design where
permitted.

The Production Profile does not determine the artistic transparency
choice.

It may constrain whether that choice is acceptable for a particular
printing environment.

---

## PS-450 Transparency Rendering and Validation

**Classification: RENDERER / PREFLIGHT**

The renderer is responsible for correctly representing permitted
transparency in the generated PDF.

Press validation/preflight determines whether that transparency
satisfies the selected production standard and Production Profile.

---

# 8A.12 – Overprint

## PS-451 Overprint Requirements

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

Printer-specific overprint requirements may be represented by the
Production Profile.

Supported requirements may concern:

    black text
    black lines
    white overprint
    other explicitly supported production conditions

The Profile shall not invent overprint rules where the printer has not
specified them.

---

## PS-452 Overprint Behaviour

**Classification: RENDERER / PREFLIGHT**

The Production Profile defines applicable overprint requirements.

The renderer/production pipeline implements supported behaviour.

Preflight validates the resulting PDF.

Actual PDF object-level overprint state shall not be duplicated as
Production Profile database state.

---

# 8A.13 – Font Requirements

## PS-453 General Font Requirements

**Classification: SYSTEM-FIXED**

The following general Family Book production requirements shall remain
system rules:

    required fonts embedded
    no unintended substitution
    correct Arabic rendering

These requirements apply independently of whether a particular printer
adds additional restrictions.

They shall not require ordinary configurable Boolean properties such
as:

    embed_fonts = true
    allow_arabic = true

merely to make mandatory behaviour configurable.

---

## PS-454 Printer-Specific Font Requirements

**Classification: OPTIONAL PRODUCTION CONFIGURATION**

Where a printer supplies additional font restrictions, the Production
Profile shall be capable of representing supported printer-specific
requirements.

Such requirements supplement rather than weaken the general Family
Book font requirements.

---

## PS-455 Font Compliance

**Classification: RENDERER / VALIDATION / PREFLIGHT**

The renderer shall produce the required font representation.

Validation/preflight shall determine whether the resulting PDF
satisfies:

    embedding
    substitution
    Arabic rendering
    printer-specific restrictions

The list of actual fonts contained in a generated PDF belongs to
artifact inspection, not Production Profile configuration.

---

# 8A.14 – Preflight Requirements

## PS-456 Preflight Requirement

**Classification: PERSISTENT / REQUIRED**

Every final-production Production Profile shall identify the applicable
preflight requirements.

For Version 1 this shall include validation appropriate to:

    PDF/X-4

Additional printer-specific preflight requirements shall be represented
where applicable.

## PS-467 Artifact Checksum

**Classification: EXCLUDED FROM PRODUCTION PROFILE**

A checksum used to protect the integrity of an approved PDF belongs to
the generated production artifact.

It is not Production Profile configuration.

---

## PS-468 Renderer Identity

**Classification: EXCLUDED FROM PRODUCTION PROFILE**

The selected Version 1 renderer is an implementation concern.

Renderer identity/version may be recorded with a generated production
artifact for reproducibility.

It shall not define the meaning of a Production Profile.

---

# 8A.19 – Production Profile Minimum Persistent Inventory

## PS-469 Minimum Persistent Property Inventory

**Classification: PHYSICAL DESIGN**

Based directly on FB-0900, the Production Profile model shall be
capable of persistently representing:

    PROFILE
        identity
        version
        status
        name
        description

    PDF
        required PDF standard

    PAGE CONSTRAINTS
        finished-page constraints where applicable
        mixed-orientation permission where applicable

    BLEED
        required bleed

    PRINTER MARKS
        required printer-mark configuration

    COLOR PRODUCTION
        ICC output intent where applicable
        color-space restrictions where applicable
        maximum total ink coverage where specified

    IMAGES
        minimum image resolution where applicable
        supported image-production restrictions

    FINE GRAPHICS
        minimum printable line width where specified

    TRANSPARENCY
        printer-specific restrictions where specified

    OVERPRINT
        printer-specific requirements where specified

    FONTS
        printer-specific restrictions where specified

    PREFLIGHT
        required preflight configuration
        printer-specific preflight reference where applicable

    APPROVAL
        human approval required

    SOURCE
        printer/source reference
        production notes where appropriate

 # 8A.20 – Responsibility Summary

## PS-470 Responsibility Classification

**Classification: PHYSICAL DESIGN**

The production requirements shall be divided as follows:

    PRODUCTION PROFILE DATABASE
        required PDF standard
        page constraints
        mixed-orientation permission
        bleed requirement
        printer-mark requirement
        ICC output intent
        color restrictions
        total ink limit
        image thresholds
        minimum printable line width
        transparency restrictions
        overprint requirements
        printer-specific font restrictions
        preflight requirements
        human-approval requirement
        printer/source information

    THEME / PUBLICATION
        intended page geometry
        visual colors
        visual line widths
        visual transparency
        publication content

    SYSTEM-FIXED APPLICATION RULES
        PDF/X-4 Version 1 default
        required font embedding
        correct Arabic rendering
        no silent production repair
        historical reproducibility
        production-critical failure behaviour

    RENDERER / PRODUCTION PIPELINE
        PDF generation
        page-box generation
        OutputIntent embedding
        font embedding
        vector rendering
        transparency rendering
        supported overprint behaviour

    VALIDATION / PREFLIGHT
        actual PDF/X compliance
        actual page geometry
        actual bleed
        actual font state
        actual image resolution
        actual color spaces
        actual line widths
        actual transparency validity
        actual overprint validity
        production findings

    GENERATED ARTIFACT DATA
        PDF identity
        generation timestamp
        renderer/version used
        actual Production Profile Version used
        validation result
        preflight result
        approval status
        checksum

 ## PS-471 Storage Model Not Yet Selected

**Classification: OPEN PHYSICAL DESIGN DECISION**

Chapter 8A establishes what Production Profile information must be
persisted.

It does not yet determine whether the individual production
requirements shall use:

    explicit columns

    subordinate structured tables

    a controlled property model

    or an appropriate combination of these approaches.

The physical storage decision shall be made after considering:

    the relatively small number of core properties
    optional printer-specific constraints
    versioning
    validation
    profile reuse
    future controlled extension

The selected representation shall remain structured and controlled.

An unrestricted arbitrary printer key/value store shall not be used.

---

## Design Principle

FB-0900 defines:

    what the printing environment requires.

The Production Profile stores:

    the applicable reusable requirements.

The renderer produces:

    the PDF.

Validation and preflight determine:

    whether the PDF actually satisfies those requirements.

Therefore:

    requirement ≠ result

    requirement ≠ generated PDF property

    requirement ≠ Theme

Only the reusable production requirements belong in the Production
Profile database model.

