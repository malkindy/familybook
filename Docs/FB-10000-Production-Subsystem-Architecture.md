# FB-10000 — Production Subsystem Architecture

**Status:** Draft — Architecture Research

**Branch:** `fb-10000-production-research`

**Related Architecture:**

- FB-9000 — Publisher Subsystem Architecture
- FB-9100 — Publisher Implementation Plan
- FB-1000 — Physical Database Schema
- FB-1100 — SQLite DDL Implementation Standard

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to define the architecture,
responsibilities, boundaries, information model, lifecycle, and
collaboration contracts of the Family Book Production Subsystem.

The Production Subsystem governs the technical production requirements
applicable to generated Family Book output.

It establishes the controlled technical environment in which a generated
publication is expected to satisfy requirements for rendering,
validation, preflight, retention, and approval where applicable.

Production is concerned with the technical suitability of generated
publication output.

It is not responsible for determining the semantic contents of the Family
Book or the geometry of the family-tree presentation.

---

## 1.2 Architectural Motivation

The need for a distinct Production Subsystem became explicit during
Publisher implementation preparation.

The persistent Publication model contains:

    publication.production_profile_id

and therefore requires the Publication to select a Production Profile.

However, the current application does not yet provide the lifecycle or
services required to:

- define Production Profiles;
- populate Production Profile Values;
- expose Production Profiles to consumers;
- manage profile selection;
- validate generated output;
- retain controlled Production Artifacts; or
- record Production Findings.

Publisher shall not absorb these responsibilities merely because it
depends upon Production configuration.

Production therefore requires a separate architectural boundary.

---

## 1.3 Version 1 Architectural Principle

The central Version 1 responsibility division is:

    Publisher
        determines what complete book is generated.

    Renderer
        technically renders the supplied publication
        representation.

    Production
        defines the technical requirements applicable
        to the rendered output and evaluates retained
        production evidence where required.

Conceptually:

    Publication
        +
    Production Profile
        │
        ▼
    Publisher
        │
        ▼
    Complete Publication Representation
        │
        ▼
    Renderer
        │
        ▼
    Rendered Output
        │
        ▼
    Production Validation / Preflight
        │
        ▼
    Controlled Production Result

Production shall not become a replacement for Publisher or Renderer.

---

# 2. Architectural Context

## 2.1 Position within Family Book

Production participates near the output end of the Family Book
generation architecture.

Conceptually:

    Database
        │
        ├── Publication
        ├── Publication Content
        ├── Production Profile
        └── Production Profile Values
                │
                ▼
              Theme
                +
              Layout
                │
                ▼
            Publisher
                │
                ▼
        Publication Representation
                │
                ▼
             Renderer
                │
                ▼
         Rendered Publication
                │
                ▼
           Production
                │
                ├── validation
                ├── preflight
                ├── retained artifact evidence
                ├── findings
                └── approval state
                    where applicable

Production does not own the responsibilities of the systems appearing
earlier in this flow.

---

## 2.2 Relationship with Publication

A persistent Publication selects one Production Profile.

Conceptually:

    publication
        │
        │ selects
        ▼
    production_profile

The selected Production Profile represents the approved technical
production requirements applicable to that Publication.

Publication shall reference the Production Profile rather than copying
Production Profile values into Publication configuration.

Production therefore owns the profile being selected.

Publication owns the relationship identifying which profile applies to
the Family Book.

The precise application workflow through which profile selection is
established shall be defined later in this architecture.

---

## 2.3 Relationship with Publisher

Publisher consumes Production information.

Publisher may require Production information in order to:

- prepare the complete publication representation;
- configure rendering where technical requirements affect renderer
  invocation;
- determine applicable production constraints;
- coordinate validation or preflight;
- and register deliberately retained output.

Publisher shall not:

- define Production Profile property semantics;
- create hidden Publisher-specific production defaults;
- duplicate Production Profile values;
- perform Production Profile lifecycle management as part of ordinary
  book assembly; or
- redefine technical production rules.

The Publisher-to-Production relationship is conceptually:

    Publisher
        │
        │ requests applicable production requirements
        ▼
    Production
        │
        │ returns approved Production Profile information
        ▼
    Publisher

After rendering:

    Publisher / generation workflow
        │
        │ supplies rendered artifact
        ▼
    Production
        │
        ├── validates
        ├── preflights where required
        └── returns controlled findings/results

The exact ownership of orchestration between Publisher and Production
shall be refined later.

---

## 2.4 Relationship with Renderer

Production and Renderer shall remain distinct.

Renderer performs technical document rendering.

For Version 1, Prince may initially provide the rendering capability.

Production defines technical requirements that may influence renderer
configuration or that the rendered output must subsequently satisfy.

Examples may include:

- required PDF standard;
- page dimensions;
- bleed;
- marks;
- color requirements;
- image requirements;
- line requirements;
- transparency requirements;
- overprint requirements;
- font requirements;
- preflight requirements; and
- approval requirements.

Production shall not itself become Prince.

Prince-specific execution belongs behind the approved renderer boundary.

Production shall express requirements in Family Book production terms,
not renderer command-line syntax.

---

## 2.5 Relationship with Theme

Theme and Production represent different forms of configuration.

Theme controls visual presentation and Layout intent.

Production controls technical output requirements.

Conceptually:

    Theme
        "How should the publication look?"

    Production
        "What technical requirements must the
         generated output satisfy?"

For example:

    Production Profile
        required bleed = 3 mm

may constrain generation.

Theme may determine how artwork or backgrounds make use of that available
bleed area.

A Production requirement shall not be duplicated as an independent Theme
property merely because it affects visual output.

Where a mandatory Production requirement conflicts with a Theme
preference, the mandatory Production requirement constrains the generated
output.

Theme and Production configuration shall remain separate.

---

## 2.5.1 Theme Asset Boundary

Theme owns presentation asset selection.

The existing Theme definition includes logical asset references for
resources such as:

    fonts
    symbols
    background images
    watermarks
    publisher logos
    family crests

These assets remain Theme concerns because they participate in visual
presentation.

Production shall not own or duplicate Theme asset selection.

The current implementation already demonstrates one working asset path:
the Family Book renderer uses the bundled Scheherazade New font resources
for Person Box content and produces PDFs with those fonts embedded.

However, the general Theme asset-resolution capability is not yet fully
implemented.

In particular, the architecture shall eventually support controlled
resolution of Theme asset references so that changing an approved Theme
asset does not require renderer-specific source-code changes.

This future Theme work may include controlled resolution of:

- font resources;
- symbols;
- background images;
- watermarks;
- publisher logos; and
- family crests.

Until that work is completed, existing renderer-specific asset handling
may remain where already verified, but it shall not be treated as the
final general asset architecture.

Production remains responsible only for applicable technical validation
of the resulting output.

For example:

    Theme
        selects the font

    Renderer
        uses and embeds the font

    Production
        validates that the generated PDF satisfies
        font-embedding requirements

Likewise, a publisher logo or family crest remains a Theme-selected
presentation asset.

Production does not become the owner of such assets merely because they
appear in the final PDF.

Production-specific external resources such as:

    ICC_PROFILE_REFERENCE
    PREFLIGHT_PROFILE_REFERENCE

remain Production concerns because they define technical production
requirements rather than publication presentation.

Theme asset implementation shall therefore be completed separately before
Publisher relies broadly on unresolved Theme image or symbol assets.

---

## 2.6 Relationship with Layout

Layout owns family-tree structure, geometry, placement, routing, and
family-tree presentation.

Production shall not:

- calculate family-tree geometry;
- reposition Person Boxes;
- alter Family Stream order;
- alter relationship routing;
- determine RTL placement; or
- create replacement Layout rules.

Production requirements may constrain the environment in which Layout
output is ultimately published.

For example, Production may constrain permitted finished page sizes and
define required bleed.

The actual finished page size remains Publication configuration.

Production validates whether that configured page size is acceptable to
the selected production workflow and shall not silently resize the
Publication.

Such requirements shall be exposed through approved subsystem contracts
rather than by embedding Production algorithms inside Layout.

The precise interaction between Production page requirements, Theme page
properties, Layout chart-area calculation, and Publisher generation shall
be investigated explicitly before implementation is frozen.

---

## 2.7 Relationship with Database

Production persistent information shall use the approved Database
Subsystem architecture.

The current persistent model includes:

    production_profile

    production_profile_value

    production_artifact

    production_finding

Production shall not execute SQL directly from Production business logic.

Persistent Production operations shall follow the established path:

    Production
        ↓
    Project / approved application boundary
        ↓
    Operations
        ↓
    Persistence

The exact Production request and result contracts shall be defined only
after the Production information lifecycle is established.

---

# 3. Existing Persistent Production Model

## 3.1 Production Profile

`production_profile` represents a reusable production environment,
provider, printer, or production standard whose technical requirements
constrain generated output.

The current physical model contains:

    production_profile_id
    name
    description
    printer_name
    created_at
    updated_at

A Production Profile represents profile identity and descriptive
information.

It shall not contain all technical requirements directly.

Those requirements belong to Production Profile Values.

---

## 3.2 Production Profile Value

`production_profile_value` stores controlled technical requirements
belonging to one Production Profile.

Conceptually:

    production_profile
            │
            │ 1:N
            ▼
    production_profile_value

The current physical model provides typed values through:

    value_boolean
    value_integer
    value_decimal
    value_text

together with:

    code
    property_group
    data_type
    unit

The current approved property groups are:

    PDF
    PAGE
    BLEED
    MARKS
    COLOR
    IMAGE
    LINE
    TRANSPARENCY
    OVERPRINT
    FONT
    PREFLIGHT
    APPROVAL

Production Profile Values represent technical production requirements.

They are not general Theme preferences.

---

## 3.3 Publication Profile Selection

The persistent Publication contains:

    production_profile_id

as a mandatory reference to:

    production_profile.production_profile_id

The selected Production Profile therefore participates directly in the
persistent configuration of the Family Book Publication.

A Production Profile that is currently selected by a Publication shall
not be deleted while that relationship exists.

Selection shall be deliberate.

Production Profile deletion shall not cascade into deletion of the
Publication.

---

## 3.4 Production Artifact

`production_artifact` represents deliberately retained evidence concerning
a controlled generated publication output.

Production Artifact shall not represent every render or generation
attempt.

Ordinary:

- previews;
- test renders;
- development experiments; or
- regenerated temporary PDFs

shall not automatically become Production Artifacts merely because a file
was produced.

Where an output is deliberately retained as controlled production
evidence, the Production Artifact may record information such as:

- Publication identity;
- artifact type;
- artifact purpose;
- controlled file reference;
- filename;
- checksum;
- file size;
- generation timestamp;
- renderer name;
- renderer version;
- generation-state evidence;
- validation result;
- preflight result; and
- approval information.

The retained artifact represents evidence concerning one exact generated
output.

---

## 3.5 Production Finding

`production_finding` represents detailed validation or preflight evidence
belonging to a retained Production Artifact.

Conceptually:

    production_artifact
            │
            │ 1:N
            ▼
    production_finding

A Production Finding shall describe a specific technical observation,
warning, failure, or other approved production-validation result.

Production Findings are associated with the exact retained artifact being
evaluated.

They shall not become general Publication configuration.

---

## 3.6 Persistent and Runtime Separation

Production shall distinguish between persistent Production configuration,
runtime production processing, and retained controlled evidence.

Conceptually:

    Persistent Configuration
    ─────────────────────────

    Production Profile
    Production Profile Values

              │
              ▼

    Runtime Production Processing
    ─────────────────────────────

    effective requirements
    renderer configuration
    validation processing
    preflight processing
    temporary findings

              │
              ▼

    Retained Evidence
    where deliberately required
    ─────────────────────────────

    Production Artifact
    Production Findings

Temporary production state shall not automatically become persistent.

The Production subsystem shall preserve this distinction throughout its
architecture.

# 4. Production Responsibilities and Non-Responsibilities

## 4.1 Responsibility Model

The Production Subsystem owns the technical production contract applied
to generated Family Book output.

Its responsibilities fall into four principal areas:

    Production Configuration
        Production Profiles
        Production Profile Values

    Production Requirement Resolution
        determination of the effective technical
        requirements applicable to a Publication

    Production Evaluation
        validation
        preflight
        findings

    Production Evidence
        retained Production Artifacts
        retained Production Findings
        approval state where applicable

Production shall perform these responsibilities without absorbing the
responsibilities of Publisher, Renderer, Theme, Layout, or the Database
Subsystem.

---

## 4.2 Production Profile Management

Production owns the lifecycle and semantics of Production Profiles.

A Production Profile represents a reusable set of technical production
requirements.

Production shall provide controlled capabilities for:

- defining a Production Profile;
- identifying a Production Profile;
- describing its intended production environment;
- obtaining existing Production Profiles;
- modifying a Production Profile where permitted;
- obtaining the values belonging to a Production Profile;
- replacing or modifying Production Profile Values through controlled
  operations;
- validating the internal consistency of a Production Profile; and
- preventing unsafe deletion where the profile remains referenced.

The precise Version 1 create, update, replacement, and deletion rules
shall be defined by the Production Profile lifecycle section of this
architecture.

Production Profile management shall not be implemented as arbitrary
direct manipulation of database rows.

---

## 4.3 Production Property Semantics

Production owns the meaning of Production Profile property codes.

The persistent database provides generic typed storage through:

    code
    property_group
    data_type
    unit

and:

    value_boolean
    value_integer
    value_decimal
    value_text

The database schema does not by itself define the complete semantic
catalog of valid production properties.

Production therefore requires an authoritative Production Property
Catalog or equivalent controlled definition mechanism.

That mechanism shall define, as appropriate:

- property code;
- property group;
- data type;
- unit;
- meaning;
- permitted values or enumeration;
- validation rules;
- requirement level;
- and any relationships between properties.

The exact implementation mechanism shall be investigated before it is
frozen.

Production property semantics shall not be inferred dynamically from
whatever rows happen to exist in a project database.

---

## 4.4 Production Profile Definition

Production owns the mechanism through which reusable Production Profiles
are defined.

A Production Profile definition may describe a production standard,
printer, provider, development environment, or another approved technical
output target.

The architecture shall determine whether Version 1 profile definitions
are supplied through:

- packaged definition files;
- application-managed profile creation;
- built-in definitions;
- imported printer/provider specifications;
- or a controlled combination of these mechanisms.

This decision has not yet been frozen.

The existing Theme definition-file mechanism may provide a useful
architectural precedent, but Production shall not copy the Theme
implementation automatically.

Production requirements and Theme presentation properties have different
semantics and lifecycles.

---

## 4.5 Standard and Default Profiles

Production owns the policy for standard or default Production Profiles.

Publisher shall not invent a default Production Profile when none has
been configured.

The Production architecture shall determine:

- which standard profiles Family Book supplies;
- whether a development profile is supplied;
- whether a generic production profile is supplied;
- whether PDF/X-4 forms part of the Version 1 standard profile policy;
- how supplied profiles are versioned;
- how projects obtain those profiles;
- and how a default or initial profile is selected.

Until this policy is explicitly defined, the absence of Production
Profile rows in an existing project shall not be resolved by arbitrary
database insertion.

---

## 4.6 Effective Production Requirements

Production owns resolution of the effective technical requirements
applicable to a selected Production Profile.

Consumers shall not need to interpret raw typed database columns
independently.

Conceptually:

    Persistent Production Profile
            +
    Production Profile Values
            +
    Production Property Semantics
            │
            ▼
    Production Requirement Resolution
            │
            ▼
    Effective Production Profile

An effective Production Profile shall present validated production
requirements in a controlled form suitable for consumption by Publisher,
Renderer coordination, and Production validation.

The exact runtime model shall be defined later.

The effective model shall not itself become persistent merely because it
has been resolved.

---

## 4.7 Publication Profile Selection

Production owns the available Production Profiles and their validity.

Publication owns which Production Profile is selected for that
Publication.

The application workflow responsible for changing that selection shall
respect both boundaries.

Conceptually:

    Production
        supplies valid profiles

    Publication Configuration
        selects one profile

    Publisher
        consumes the selected profile

Production shall not silently change a Publication's selected profile as
a side effect of rendering or validation.

Publisher shall not create a profile merely because the Publication lacks
one.

The initialization lifecycle for a newly created project or Publication
shall be defined explicitly later in this architecture.

---

## 4.8 Renderer Requirement Translation

Some Production requirements may affect how the Renderer must be invoked
or how the renderer-facing publication representation must be prepared.

Production owns the requirement.

Renderer integration owns the technical translation of that requirement
into renderer-specific behaviour.

For example:

    Production requirement
        PDF standard = PDF/X-4

may eventually require:

    Prince-specific configuration

The Production domain shall express:

    PDF standard = PDF/X-4

rather than:

    a particular Prince command-line option

or another renderer-specific instruction.

This separation permits renderer implementation to change without
changing Production Profile semantics.

---

## 4.9 Production Validation

Production owns evaluation of generated output against applicable Production requirements.

For a controlled Production PDF, validation shall distinguish **PDF Artifact Inspection**, which obtains observable evidence from the exact registered PDF, from **Production Compliance Evaluation**, which evaluates applicable requirements against authoritative evidence. Renderer validation confirms generation success but does not establish PDF compliance.

Production validation shall operate against explicit requirements defined by the Production Property Catalog, selected Production Profile, and intrinsic production safety rules, rather than hard-coded assumptions scattered through Publisher or Renderer code.

Applicable evidence may include PDF structure, output intent and embedded ICC identity, fonts, page geometry, image characteristics, transparency, overprint, and other inspectable conditions. A recognized configuration value or successful renderer operation is not proof of compliance. Missing authoritative evidence for a mandatory requirement shall remain `NOT_EVALUATED`; a confirmed blocking failure contributes to `NOT_READY`.

Inspection and compliance findings shall identify the exact controlled artifact by SHA-256. Final Production Readiness shall be derived separately by the Production Readiness Evaluator.

---

## 4.10 Preflight

Production owns the policy governing technical preflight, including whether independent professional preflight is required by the applicable Production Profile, printer requirements, or another mandatory rule.

Technical compliance remains mandatory even where external preflight is legitimately `NOT_REQUIRED`. A specialized external tool may inspect the exact controlled PDF through an adapter or controlled manual workflow. Production remains responsible for selecting applicable requirements, coordinating the workflow, preserving execution status and authoritative findings, and associating the report with the artifact SHA-256.

Preflight execution status shall remain separate from its technical compliance result. Missing or inconclusive mandatory preflight evidence shall prevent `READY`; confirmed blocking failures shall contribute to `NOT_READY`. External preflight does not become the Production Subsystem and shall not independently confer Production Readiness.

The specific tool and integration mechanism may be selected during implementation without changing these architectural boundaries.

---

## 4.11 Production Findings

Production owns the semantic representation and auditable history of production inspection, compliance evaluation, and external preflight findings.

A finding shall identify, as applicable, the exact controlled PDF and SHA-256, requirement or Production Profile property, expected and observed condition, severity, compliance status, authoritative evidence, evaluator and provenance, evaluation time, and affected page or location.

Runtime findings may exist for temporary renders without automatically becoming persistent Production Findings. Findings used to determine readiness of a registered controlled artifact shall be retained with sufficient provenance and history to distinguish earlier evaluations from current authoritative evidence. Repeated evaluation shall not silently overwrite historical findings.

Technical findings shall remain distinct from human approval or warning-acceptance records. Findings from an earlier artifact shall not automatically transfer to a regenerated or modified PDF.

---

## 4.12 Production Artifact Control

Production shall distinguish temporary or preview generated files from deliberately registered controlled Production Artifacts. Not every temporary render shall become persistent production evidence.

A candidate PDF becomes a controlled Production Artifact through explicit registration **before** its production compliance evaluation. Registration shall record the exact immutable PDF bytes and SHA-256 checksum, file size, Publication and production purpose, generation timestamp, renderer identity and version, and applicable generation-state evidence.

The registered PDF shall not be modified in place. Any changed bytes require a new controlled artifact, its own inspection and compliance findings, any required external preflight and human authorizations, and an independent derived readiness determination. Findings and approvals shall reference the exact artifact and shall not automatically transfer.

Artifact registration shall not imply compliance or approval. Lifecycle information, including current-master, delivered, superseded, and archived status, shall remain separate from technical findings and derived Production Readiness. Historical artifacts and their evidence shall be preserved under applicable retention requirements.

---

## 4.13 Approval

Production shall distinguish **technical compliance findings**, **human authorization where required**, and **derived Production Readiness**. Successful rendering, completed inspection, or passing external preflight shall not independently authorize printing.

Human visual approval and warning acceptance, where required by the applicable Production Profile or workflow, shall be recorded for the exact controlled PDF and SHA-256, identifying the authorized person or role, decision, and time. Human authorization shall not override a confirmed mandatory technical failure.

The **Production Readiness Evaluator** alone shall derive one of the following outcomes for each controlled artifact:

- `NOT_READY` when a blocking compliance or integrity failure, rejection, or applicable approval revocation is established.
- `NOT_EVALUATED` when no blocking failure exists but mandatory evidence or authorization remains incomplete.
- `READY` only when all applicable mandatory requirements have passed, artifact integrity is verified, and all required preflight and human authorizations are valid.

Legitimately `NOT_REQUIRED` or `NOT_APPLICABLE` conditions shall not block readiness. Readiness shall not be independently editable or manually overridden. Only a currently `READY` controlled artifact with verified delivery integrity may be submitted to the printing press.

Production shall not invent organizational approval policies that have not been defined by the applicable requirements or workflow.

---

## 4.14 Production Non-Responsibilities

Production does not own genealogy.

Production shall not import, modify, or interpret GEDCOM genealogy.

Production does not own family-tree Layout.

Production shall not calculate Family Streams, geometry, placement,
routing, or Person occurrence identity.

Production does not own Theme presentation.

Production shall not define typography, colors, Person Box appearance,
or publication visual styling merely because those choices eventually
appear in a PDF.

Production does not own publication semantics.

Production shall not determine:

- cover wording;
- authored text;
- section sequence;
- Table-of-Contents semantics;
- Individual Index entries;
- or publication navigation structure.

Those responsibilities belong to Publisher and its collaborating
subsystems.

Production does not own rendering technology.

Production shall not contain Prince-specific execution logic as part of
its domain model.

Production does not own persistence mechanics.

Production shall not execute SQL directly or bypass the Database
Subsystem.

---

## 4.15 Responsibility Test

A capability belongs to Production when its primary question is:

> What technical requirements apply to this publication output, does the
> generated output satisfy them, and what controlled production evidence
> must be retained?

A capability does not belong to Production merely because it occurs late
in the publication workflow.

If the primary question is:

> What should the book contain?

the responsibility belongs to Publisher.

If the primary question is:

> How should the book look?

the responsibility belongs primarily to Theme and the relevant
presentation subsystem.

If the primary question is:

> Where should family-tree content be physically placed?

the responsibility belongs to Layout.

If the primary question is:

> How is the supplied representation converted into a PDF?

the responsibility belongs to Renderer integration.

If the primary question is:

> How is persistent state physically stored?

the responsibility belongs to the Database Subsystem.

---

## 4.16 Responsibility Invariant

Production owns technical production requirements, their controlled
resolution, evaluation, and retained production evidence.

Production shall not absorb Publisher, Renderer, Theme, Layout, or
Database responsibilities in order to satisfy those requirements.

Other subsystems may consume Production requirements or provide technical
capabilities used during Production processing without acquiring
ownership of Production policy.

# 5. Production Profile Information Model and Lifecycle

## 5.1 Purpose

This section defines the information model and lifecycle governing
Production Profiles and Production Profile Values.

The Production Profile model must distinguish between:

- the definition of valid production properties;
- reusable Production Profile identity;
- the values assigned to those properties;
- persistent project state;
- resolved runtime production requirements; and
- Publication selection of a Production Profile.

These concepts shall not be collapsed into a single database structure.

---

## 5.2 Production Property Catalog

Production shall maintain an authoritative catalog of recognized
Production properties.

The catalog defines what Production properties Family Book understands.

It is distinct from the values assigned to those properties by a
particular Production Profile.

Conceptually:

    Production Property Catalog
        │
        │ defines
        ▼
    valid property codes and semantics

    Production Profile
        │
        │ assigns
        ▼
    values to those properties

For example:

    Property definition

        code        = PDF.STANDARD
        group       = PDF
        data type   = ENUM
        meaning     = required PDF standard

    Profile value

        profile     = Generic PDF/X-4
        code        = PDF.STANDARD
        value       = PDF/X-4

The first describes the production requirement itself.

The second describes the value selected by one Production Profile.

---

## 5.3 Catalog Authority

The Production Property Catalog shall be application-controlled
architecture.

Project databases shall not define new Production property semantics
merely by inserting arbitrary property codes.

The persistent columns:

    code
    property_group
    data_type
    unit

shall preserve sufficient property metadata for persistent integrity and
inspection.

They shall not become the authoritative definition of the Production
property vocabulary.

The application-controlled catalog shall determine whether a Production
property is recognized and how its value must be interpreted.

---

## 5.4 Property Definition

Each Production Property definition shall provide sufficient information
to validate and interpret a Production Profile Value.

A property definition should conceptually contain:

    code

    property_group

    data_type

    unit

    description

    permitted values
        where applicable

    validation constraints
        where applicable

Additional metadata shall be introduced only where an actual Production
requirement justifies it.

The Version 1 catalog shall remain intentionally finite and controlled.

---

## 5.5 Property Identity

The property `code` is the stable semantic identity of a Production
property.

Production property codes shall use the approved Family Book Production
vocabulary defined by the governing Production and database
specifications.

Current Version 1 examples include:

    PDF_STANDARD

    FINISHED_WIDTH

    FINISHED_HEIGHT

    MIXED_ORIENTATION_ALLOWED

    BLEED_TOP

    BLEED_RIGHT

    BLEED_BOTTOM

    BLEED_LEFT

    PRINTER_MARKS

    ICC_PROFILE_REFERENCE

    ICC_PROFILE_CHECKSUM

    MAXIMUM_TOTAL_INK_COVERAGE

    MINIMUM_IMAGE_DPI

    MINIMUM_LINE_WIDTH

    TRANSPARENCY_POLICY

    OVERPRINT_POLICY

    FONT_EMBEDDING_POLICY

    PREFLIGHT_PROFILE_REFERENCE

    HUMAN_APPROVAL_REQUIRED

The final Version 1 Production Property Catalog shall be derived from the
approved Production requirements and physical database design.

Property codes shall be:

- stable;
- system-defined;
- unique within one Production Profile;
- independent of database row identifiers;
- independent of display labels;
- independent of printer names;
- independent of profile names; and
- independent of renderer-specific command syntax.

Users shall not create arbitrary Production property codes through the
ordinary configuration interface.

Every supported code shall have known:

- meaning;
- property group;
- data type;
- unit where applicable;
- validation rules;
- generation behaviour; and
- preflight relevance.

This prevents `production_profile_value` from becoming an unrestricted
key/value store.

---

## 5.6 Property Groups

The current physical schema recognizes the following Production property
groups:

    PDF
    PAGE
    BLEED
    MARKS
    COLOR
    IMAGE
    LINE
    TRANSPARENCY
    OVERPRINT
    FONT
    PREFLIGHT
    APPROVAL

These groups provide the current persistent classification vocabulary.

The Production Property Catalog shall use this vocabulary unless an
approved schema change explicitly revises it.

A property group classifies a Production requirement.

It does not determine the property's value.

---

## 5.7 Typed Values

Production Profile Values use the existing typed-value model:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM

A persisted Production Profile Value shall contain exactly one populated
typed value column.

Conceptually:

    BOOLEAN
        ↓
    value_boolean

    INTEGER
        ↓
    value_integer

    DECIMAL
        ↓
    value_decimal

    TEXT / ENUM
        ↓
    value_text

The Production subsystem shall validate that the stored value agrees with
the data type defined by the Production Property Catalog.

Consumers shall not independently guess the effective type by inspecting
which database column happens to be populated.

---

## 5.8 Units

Where a Production property represents a physical or measurable quantity,
its unit shall be explicit.

For example, physical page or bleed dimensions may use an approved
physical unit.

A Production Profile shall not rely on undocumented implicit units.

The catalog defines the expected unit for the property.

A profile value shall conform to that definition.

Unit conversion, if required in Version 1, shall occur through controlled
Production behaviour rather than through arbitrary consumer assumptions.

---

## 5.9 Enumeration Values

Properties with data type `ENUM` shall have a controlled vocabulary.

For example, if the final Production Property Catalog defines:

    PDF.STANDARD

as an enumeration, the permitted values shall be explicitly defined by
the catalog.

A Production Profile shall not introduce a new enumeration value merely
by storing arbitrary text.

Renderer-specific spellings shall not determine the Production
enumeration vocabulary.

Translation to renderer-specific values belongs at the renderer
integration boundary.

---

## 5.10 Catalog and Persistence Invariant

The Production Property Catalog defines the recognized Production
property vocabulary.

Production Profile Values persist selections within that vocabulary.

Persistence shall not become the authority for Production property
semantics.

A Production Profile Value is valid only when:

- its property code is recognized;
- its property group agrees with the catalog;
- its data type agrees with the catalog;
- its unit agrees with the catalog where applicable; and
- its value satisfies the property's defined constraints.

This invariant shall be enforced through the Production subsystem before
a Production Profile is considered valid for publication use.

## 5.11 Production Profile Definition Model

A Production Profile Definition describes a reusable technical production
configuration from which a persistent Production Profile may be
established.

The definition is conceptually distinct from both the Production Property
Catalog and the persistent Production Profile.

Conceptually:

    Production Property Catalog
        │
        │ defines the permitted production vocabulary
        ▼
    Production Profile Definition
        │
        │ selects values for that vocabulary
        ▼
    Persistent Production Profile
        +
    Production Profile Values
        │
        │ selected by
        ▼
    Publication

The Production Property Catalog answers:

> What Production properties does Family Book understand?

A Production Profile Definition answers:

> What values should a particular reusable production configuration
> assign to those properties?

A persistent Production Profile answers:

> What Production Profile is actually available within this project?

These concepts shall remain distinct.

---

## 5.12 Definition Identity

Each Production Profile Definition shall have a stable identity
independent of its display name.

The definition shall conceptually provide information such as:

    definition identifier

    name

    description

    printer or provider
        where applicable

    Production Profile Values

Additional metadata shall be introduced only when justified by an actual
lifecycle or compatibility requirement.

The definition identifier shall permit Family Book to distinguish
different reusable Production Profile Definitions even when display names
change.

The exact identifier format shall be determined during implementation
design.

---

## 5.13 Definition Values

A Production Profile Definition assigns values only to properties
recognized by the Production Property Catalog.

Each defined value shall therefore be validated against the catalog.

Conceptually:

    Profile Definition Value
            │
            ├── property code
            └── configured value
                    │
                    ▼
            Production Property Catalog
                    │
                    ├── recognized?
                    ├── correct group?
                    ├── correct type?
                    ├── correct unit?
                    └── valid value?
                            │
                            ▼
                    accepted / rejected

A definition shall not be considered valid merely because its syntax can
be parsed.

Semantic validation against the Production Property Catalog is required.

---

## 5.14 Complete and Partial Definitions

The Production architecture shall distinguish between properties that
must be explicitly supplied by a Production Profile Definition and
properties for which an approved default may exist.

A Production Profile Definition shall not silently depend on arbitrary
application assumptions.

For every property applicable to a valid Version 1 Production Profile,
one of the following must be true:

- the definition explicitly supplies the value; or
- the Production Property Catalog defines an approved defaulting rule.

The final Version 1 property catalog shall determine which properties are
required and whether any property supports a default.

Missing required values shall make the Production Profile Definition
invalid.

---

## 5.15 Supplied Production Profile Definitions

Family Book may provide application-supplied Production Profile
Definitions.

Such definitions may represent standard production configurations such
as:

- a development or preview production environment;
- a generic print-production environment;
- an approved PDF production standard;
- or another reusable configuration justified by Version 1
  requirements.

The exact supplied profiles shall be determined from approved Production
requirements.

An application-supplied definition is not automatically the selected
Production Profile for every Publication.

Availability and selection are separate concepts.

---

## 5.16 Printer or Provider Definitions

A Production Profile Definition may represent requirements belonging to
a particular printer or production provider.

Such a definition may contain requirements that differ from a generic
Family Book supplied profile.

For example, a printer may require particular:

- PDF characteristics;
- page or bleed characteristics;
- marks;
- color behaviour;
- image characteristics;
- font behaviour;
- preflight requirements; or
- approval requirements.

Printer-specific requirements shall still use the recognized Production
Property Catalog.

A printer definition shall not create an uncontrolled parallel property
vocabulary.

Where a printer requirement cannot be represented by the current
Production Property Catalog, the catalog must be deliberately extended
through an approved application change before that requirement becomes a
controlled Production property.

---

## 5.17 Definition Source Independence

The architectural concept of a Production Profile Definition shall not
depend on a particular storage or interchange format.

A definition may eventually be represented by a controlled resource such
as a definition file.

The physical representation may use YAML or another approved mechanism.

That implementation decision shall not alter the architectural identity
of the Production Profile Definition.

This separation permits the architecture to remain stable if the physical
definition format later changes.

---

## 5.18 Definition Loading

If Version 1 uses external or packaged Production Profile Definition
resources, Production shall provide a controlled loading mechanism.

Conceptually:

    Production Profile Definition Resource
            │
            ▼
    Production Definition Loader
            │
            ▼
    Parsed Definition
            │
            ▼
    Production Property Catalog Validation
            │
            ▼
    Valid Production Profile Definition

Consumers shall not parse Production Profile Definition resources
independently.

The loader shall not persist the definition merely because it has been
successfully loaded.

Loading, validation, installation into a project, and selection by a
Publication are separate lifecycle operations.

---

## 5.19 Profile Installation into a Project

A reusable Production Profile Definition becomes project Production state
through an explicit installation or equivalent controlled operation.

Conceptually:

    Valid Production Profile Definition
            │
            ▼
    Install Production Profile
            │
            ▼
    production_profile
        +
    production_profile_value

Installation shall validate the complete profile before persistent state
is established.

A partially installed Production Profile shall not be left behind when
installation fails.

The Database Subsystem shall provide the persistence mechanics required
for atomic installation.

Production shall own the semantic validation and installation workflow.

---

## 5.20 Installed Profile Identity

A persistent Production Profile is a project-owned instance of a valid
Production Profile configuration.

Its database identity:

    production_profile_id

is persistence identity.

It shall not replace the semantic identity of the reusable definition
from which the profile may have originated.

Production Profiles represent current reusable production configuration.

Version 1 shall not maintain Production Profile version history inside
the project database.

A revised Production Profile Definition may be loaded through the
controlled Production workflow to establish revised current requirements
without creating a persistent Production Profile Version entity.

This follows the same general current-configuration principle used by
Theme: definition resources may exist independently in multiple forms or
revisions, while the project database stores the configuration currently
available for use.

Production Profile definition-resource revisions and persistent
Production Profile versions are therefore distinct concepts.

Version 1 does not require:

- a Production Profile Version entity;
- a Production Profile Version identifier;
- mandatory persistent version numbers; or
- an immutable database history of every Production Profile change.

A Production Profile Definition resource may itself be retained, copied,
named, or revised independently of the project database.

Such resource revisions do not require corresponding Production Profile
Version entities in the database.

When revised production requirements are to become current for a project,
the revised definition shall be introduced through a controlled
Production Profile loading or replacement operation.

Conceptually:

    Production Profile Definition
        Revision A
            │
            ▼
    Installed Production Profile
        current requirements

Later:

    Production Profile Definition
        Revision B
            │
            ▼
    Controlled Profile Replacement
            │
            ▼
    Installed Production Profile
        revised current requirements

The database therefore represents the current usable Production Profile
configuration rather than the historical sequence of definition
revisions that may have existed outside the database.

Historical evidence concerning the exact production state used for a
deliberately retained output belongs to Production Artifact rather than
to Production Profile version history.

The Production Artifact evidence mechanism shall be defined separately
and shall not require Production Profile version-history entities merely
to preserve evidence concerning an exact retained output.

The separate question of whether an installed Production Profile should
retain provenance identifying the definition resource from which it was
loaded shall be determined during implementation design.

---

## 5.21 Profile Selection

Installing a Production Profile into a project does not automatically
mean that the Publication selects it.

Conceptually:

    Available Production Profiles
        ├── Profile A
        ├── Profile B
        └── Profile C
                │
                │ explicit selection
                ▼
            Publication

The Publication shall select exactly one applicable Production Profile
where the persistent Publication model requires one.

Selection shall reference an installed and valid Production Profile.

The Production subsystem shall provide sufficient information for the
application to present valid profiles for selection.

The Publication configuration workflow owns the act of selecting which
valid profile applies.

---

## 5.22 Profile Modification

A Production Profile represents the current technical requirements for
its production environment.

Production shall therefore permit controlled modification or replacement
of an installed Production Profile when those requirements change.

A modification shall:

- use recognized Production properties;
- preserve type and unit correctness;
- satisfy property validation constraints;
- produce a complete valid resulting profile; and
- update persistent state atomically.

Production shall not permit arbitrary mutation of individual typed value
columns outside the Production contract.

A change to Production Profile requirements shall affect subsequent
generation using that profile.

It shall not require creation of a persistent Production Profile Version.

Conceptually:

    Installed Production Profile
        current requirements
            │
            │ controlled replacement
            ▼
    Installed Production Profile
        revised current requirements
            │
            ▼
    Future Generation

The preferred Version 1 modification model is controlled replacement of
the complete Production Profile configuration rather than independent
uncoordinated updates to individual persistent values.

This follows the current-configuration model already used elsewhere in
Family Book and reduces the risk of leaving a Production Profile in a
partially updated state.

Where revised requirements originate from a Production Profile
Definition resource, the revised definition shall be loaded and
validated before the persistent profile state is replaced.

Modification of current Production Profile configuration shall not alter
historical evidence belonging to an already retained Production
Artifact.

The exact production state associated with such an artifact shall be
preserved through the Production Artifact evidence mechanism rather than
by retaining historical Production Profile versions.

---

## 5.23 Profile Deletion

A Production Profile shall not be deleted while referenced by a
Publication.

This rule is already reflected by the persistent relationship:

    publication
        │
        └── production_profile_id
                ON DELETE RESTRICT

Production shall respect this relationship at the application level
rather than relying solely on the database constraint to reject an
invalid operation.

Deletion of an unreferenced Production Profile shall also remove its
Production Profile Values through the approved persistence relationship.

Deletion policy for application-supplied or protected profiles shall be
defined only if Version 1 requires such protection.

---

## 5.24 Definition Update versus Installed Profile Update

An important distinction exists between:

    updating a reusable Production Profile Definition

and:

    updating an installed project Production Profile

They are not automatically the same operation.

A Production Profile Definition exists independently of the persistent
Production Profile installed in a project.

A later application version, printer requirement change, or deliberate
user revision may therefore produce a revised Production Profile
Definition without automatically changing any existing project database.

Conceptually:

    Production Profile Definition
        revised outside the project
                │
                │ no automatic database mutation
                ▼
        Existing Project Profile
        remains unchanged

The installed Production Profile shall change only through an explicit
controlled Production operation.

Where the revised definition is intended to become the current
configuration for the project, it shall be:

    loaded
        ↓
    validated
        ↓
    deliberately applied
        ↓
    persistent Production Profile replaced
        ↓
    revised configuration becomes current

This follows the same general configuration principle used by Theme:
changing or providing a definition resource does not by itself mutate
the current project configuration.

The project uses the configuration that has actually been loaded and
persisted.

Version 1 therefore does not require automatic migration of installed
Production Profiles merely because a supplied Production Profile
Definition has changed.

Nor does it require retention of the previous installed configuration as
a Production Profile Version.

If the previous configuration was used to produce a deliberately
retained controlled output, the historical evidence required for that
exact output belongs to Production Artifact.

Definition compatibility rules may be introduced where required to
prevent an incompatible or obsolete definition from being loaded by a
newer application version.

Such compatibility validation is distinct from Production Profile
version history.

---

## 5.25 Profile Lifecycle Summary

The conceptual Production Profile lifecycle is:

    Production Property Catalog
            │
            ▼
    Production Profile Definition
            │
            ▼
    Definition Validation
            │
            ▼
    Valid Production Profile Definition
            │
            ▼
    Installation
            │
            ▼
    Project Production Profile
            │
            ├── inspect
            ├── validate
            ├── modify where permitted
            └── delete where unreferenced
                    │
                    ▼
            Publication Selection
                    │
                    ▼
            Effective Production Requirements
                    │
                    ▼
            Publication Generation

Definition loading, project installation, Publication selection, and
runtime requirement resolution are distinct operations.

---

## 5.26 Profile Model Invariant

A Production Profile shall always be interpretable through the
authoritative Production Property Catalog.

Reusable definitions describe valid configurations.

Installed profiles represent persistent project configuration.

Publication selection identifies which installed profile applies.

Runtime resolution exposes effective requirements to consumers.

No stage shall invent unknown Production properties or bypass semantic
validation merely because the underlying database can physically store
the value.

---

## 5.27 Enabled State

The Logical Database Design defines an enabled/disabled state for
Production Profiles.

An enabled Production Profile is available for selection during
generation, while a disabled Production Profile remains persistent but
is not normally offered for new generation.

The approved Version 1 physical database schema, however, does not
currently provide an enabled-state column on:

    production_profile

The current physical table contains:

    production_profile_id
    name
    description
    printer_name
    created_at
    updated_at

Version 1 Production implementation shall not invent or persist an
enabled/disabled state outside the approved physical schema.

Accordingly, the initial Production implementation shall treat installed
Production Profiles as available persistent profiles subject to the
normal Production validation and Publication-selection rules.

Persistent enabled/disabled profile lifecycle shall remain deferred
unless the governing database design is explicitly revised to support
it.

This deferral does not affect Production Artifacts previously generated
using any Production Profile.

---

# 6. Production Artifact Generation-State Evidence

## 6.1 Purpose

Production Profiles represent current reusable production requirements.

Theme configuration, Publication configuration, Publication Content, and
other output-affecting persistent configuration may also change after a
PDF has been generated.

A deliberately retained controlled Production Artifact must nevertheless
preserve sufficient evidence to identify the effective configuration
under which that exact output was generated.

Version 1 shall achieve this through an immutable generation-state
snapshot belonging to the Production Artifact.

It shall not require historical Production Profile versions or general
configuration-history tables.

---

## 6.2 Current Configuration versus Artifact Evidence

The Family Book project database contains mutable current configuration.

This includes, as applicable:

    Theme Property
    Production Profile
    Production Profile Value
    Publication
    Publication Content

These records describe the configuration currently available for future
generation.

They are not historical evidence of the configuration used for every
previous generated output.

Conceptually:

    Current Persistent Configuration
                │
                ▼
            Generation
                │
                ▼
              PDF
                │
                │ deliberately retained
                ▼
        Production Artifact
                │
                ▼
      Immutable Generation State

Changes to current configuration after generation shall not alter the
generation-state evidence belonging to an existing retained Production
Artifact.

---

## 6.3 Generation-State Requirement

Each Production Artifact representing a deliberately retained controlled
output shall preserve an immutable snapshot of the effective
output-affecting persistent configuration used to generate that artifact.

The snapshot shall be stored using the existing Production Artifact
fields:

    generation_state_version

    generation_state

The snapshot belongs to the artifact.

It is not a version of the current project configuration.

It is not a Production Profile Version.

It is not a Theme Version.

It is evidence describing the effective generation state of one retained
output.

---

## 6.4 Generation-State Version

The field:

    generation_state_version

identifies the schema used to interpret the serialized generation-state
snapshot.

The initial approved generation-state format shall use:

    generation_state_version = 1

The generation-state schema may evolve independently of Production
Profile definitions and other current configuration models.

A future incompatible change to the serialized generation-state
structure shall use a new generation-state version.

Production shall preserve the ability required by the supported
application lifecycle to interpret retained historical generation-state
versions.

Generation-state versioning is therefore serialization-schema versioning.

It shall not be interpreted as Production Profile versioning.

---

## 6.5 Canonical Generation State

The field:

    generation_state

shall contain an application-controlled canonical serialized
representation of the effective output-affecting configuration used for
the artifact.

Version 1 shall use canonical JSON.

The JSON shall be produced by Family Book.

It shall not be arbitrary user-authored JSON.

The canonical representation shall be deterministic according to the
approved generation-state schema so that equivalent effective state is
represented consistently.

---

## 6.6 Generation-State Scope

The generation-state snapshot shall contain the effective persistent
configuration required to understand or reproduce the generation of the
artifact.

As applicable, this includes:

- effective Theme Property values;
- selected Production Profile identity;
- effective Production Profile Values;
- relevant Publication generation settings;
- relevant Publication Content state or a stable representation of that
  content;
- other mutable persistent output-affecting configuration; and
- applicable system-controlled generation options required for
  reproducibility.

The snapshot shall contain effective values.

It shall not rely solely on references to mutable current-state database
rows.

For example, retaining only:

    production_profile_id = 3

would be insufficient if the Production Profile Values belonging to
profile 3 may later change.

The generation state must preserve the effective Production values that
actually participated in generation.

---

## 6.7 Production Profile Evidence

The selected Production Profile participates in generation as current
configuration.

When a controlled Production Artifact is retained, the artifact's
generation state shall preserve:

    selected Production Profile identity

and:

    effective Production Profile Values used for generation

This permits the installed Production Profile to be modified or replaced
later without changing the evidence associated with the retained
artifact.

Conceptually:

    Production Profile
        current values A
              │
              ▼
          Generate PDF A
              │
              ▼
        Production Artifact A
        generation state = A

Later:

    Production Profile
        current values B
              │
              ▼
          Generate PDF B
              │
              ▼
        Production Artifact B
        generation state = B

No Production Profile Version table is required to preserve the
distinction between the two retained outputs.

Each artifact carries its own immutable generation evidence.

---

## 6.8 Theme Evidence

The same principle applies to Theme configuration.

A retained Production Artifact shall preserve the effective Theme
Property values that affected its generation.

Reloading or replacing the current Theme configuration shall not alter
the Theme evidence belonging to an existing Production Artifact.

The Production Artifact generation state therefore complements the
current-configuration model used by Theme.

It does not require persistent Theme version history.

---

## 6.9 Publication Evidence

Where mutable Publication configuration or Publication Content affects
the generated output, the generation state shall preserve the relevant
effective state or an approved stable representation sufficient for the
artifact evidence requirement.

The precise Version 1 generation-state schema shall determine which
Publication fields and content representations are required.

The snapshot shall not indiscriminately copy the entire project
database.

Only justified output-affecting state belongs in generation-state
evidence.

---

## 6.10 Production Artifact Is Not General History

Production Artifact shall not become a general configuration-history
mechanism.

Its generation state exists to preserve evidence concerning an exact
deliberately retained controlled output.

It shall not be used to create historical working versions of:

- genealogy;
- Publication;
- Publication Content;
- Theme configuration;
- Production Profiles; or
- Production Profile Values.

Historical generation state shall not become editable current project
configuration.

If current configuration must change, the authoritative current
configuration shall be changed through its owning subsystem and the
Publication regenerated.

---

## 6.11 Artifact Immutability

Once a Production PDF is registered as a controlled Production Artifact, **both its exact PDF bytes and its generation-state evidence shall be immutable**, regardless of whether its derived readiness is `READY`, `NOT_READY`, or `NOT_EVALUATED`.

Registration shall preserve a SHA-256 checksum calculated from the actual PDF bytes. Subsequent changes to Theme, Production Profile or values, Publication configuration or content, renderer options, PDF metadata, color conversion, or any other PDF bytes shall not rewrite the registered artifact or its historical generation state.

A changed PDF shall be registered as a new controlled artifact with its own SHA-256 and applicable inspections, compliance findings, preflight evidence, authorizations, and derived readiness. Earlier findings and approvals shall not automatically transfer. Historical evidence shall continue to describe the exact artifact to which it belongs.

Integrity verification shall compare the actual PDF bytes against the registered checksum before final readiness and delivery. An integrity mismatch shall prevent `READY`. Superseding an artifact is a lifecycle event and shall not erase its historical compliance evidence.

---

## 6.12 Renderer Evidence

Production Artifact evidence shall also identify the renderer and
renderer version used to generate the retained output.

Renderer identity is significant because two generations using apparently
equivalent persistent configuration may produce different results when
renderer implementations or versions differ.

Renderer evidence and generation-state evidence therefore complement one
another.

The generation-state snapshot describes the effective configuration.

Renderer metadata identifies the rendering implementation that consumed
that configuration.

---

## 6.13 Artifact Evidence Boundary

The Production Artifact evidence model establishes the boundary between:

    mutable current project configuration

and:

    immutable evidence for a retained controlled output

Current configuration remains reusable and replaceable.

Artifact evidence remains fixed.

This permits Family Book to maintain a simple current-configuration model
for Theme and Production while still preserving the exact effective state
required for retained production outputs.

---

## 6.14 Generation-State Invariant

A retained Production Artifact shall remain understandable independently
of later changes to mutable current configuration.

Therefore:

- Production Profile history shall not be required merely to explain a
  retained artifact;
- Theme history shall not be required merely to explain a retained
  artifact;
- mutable database references alone shall not constitute sufficient
  generation evidence;
- effective output-affecting values shall be captured in the immutable
  generation state; and
- the generation-state schema itself shall be explicitly versioned.

Historical output evidence belongs to the Production Artifact.

Current reusable configuration belongs to the subsystem that owns that
configuration.

# 7. Version 1 Production Property Catalog

## 7.1 Purpose

This section defines the currently approved Version 1 Production
Property Catalog derived from the governing Production requirements and
physical database design.

The catalog identifies the recognized Production Profile Value codes
used by Family Book.

Each property has a controlled:

    code
    property group
    data type
    unit
    semantic meaning

The catalog defines requirements.

It does not store validation results observed from generated artifacts.

---

## 7.2 Catalog Authority

The Version 1 Production Property Catalog is application-controlled.

The persistent table:

    production_profile_value

stores values belonging to recognized catalog properties.

It shall not define new property semantics dynamically.

The authoritative property vocabulary is derived from:

- approved Production requirements;
- approved database architecture;
- approved physical schema; and
- controlled application implementation.

Ordinary Production Profile configuration may change property values.

It shall not change:

    code
    property_group
    data_type
    unit
    semantic meaning

of a Production property.

Such changes require controlled application and specification work.

---

## 7.3 Requirement versus Result

Every Production Profile Value represents a required or permitted
technical production condition.

It shall not represent the measured result of evaluating a generated
artifact.

Conceptually:

    Production Profile
        required condition

            ↓

    Generated Artifact
        actual output

            ↓

    Validation / Preflight
        compare actual output
        against required condition

For example:

    PDF_STANDARD = PDF/X-4

means:

    generated output is required to comply
    with PDF/X-4

It does not mean that the generated artifact has already been verified as
PDF/X-4 compliant.

Likewise:

    MINIMUM_IMAGE_DPI = 300

defines a minimum requirement.

The actual effective DPI of an image belongs to artifact validation or
preflight evidence.

Requirement and observed result shall remain separate throughout the
Production architecture.

---

## 7.4 Canonical Value Model

Production Profile Values use the following approved Version 1 data
types:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM

Their physical value-column mapping is:

    BOOLEAN
        → value_boolean

    INTEGER
        → value_integer

    DECIMAL
        → value_decimal

    TEXT
        → value_text

    ENUM
        → value_text

Each persisted Production Profile Value shall contain exactly one
populated typed-value column.

Production shall validate that the populated column agrees with the
catalog data type.

---

## 7.5 Canonical Units

Physical Production properties shall use controlled canonical units.

Current Version 1 units include:

    mm
    pt
    dpi
    percent

Where a property has no physical measurement unit:

    unit = NULL

The unit belongs to the Production Property definition.

An individual Production Profile shall not redefine the unit of a
property.

---

## 7.6 PDF Properties

### PDF_STANDARD

Definition:

    code            = PDF_STANDARD
    property_group  = PDF
    data_type       = ENUM
    unit            = NULL

Purpose:

Defines the required production PDF standard.

For Version 1, the normal production value is:

    PDF/X-4

Permitted values shall be limited to PDF standards explicitly supported
by the Production specification and Renderer integration.

An arbitrary unsupported PDF-standard name shall not be accepted.

The property expresses a requirement.

Actual compliance is established through validation or preflight.

---

## 7.7 Page Properties

### FINISHED_WIDTH

Definition:

    code            = FINISHED_WIDTH
    property_group  = PAGE
    data_type       = DECIMAL
    unit            = mm

Purpose:

Defines a finished-page width constraint where a particular Production
Profile requires one.

The actual Publication page size remains Publication configuration.

This property is used to determine whether that configured size is
acceptable for the selected production workflow.

It shall not silently resize the Publication.

---

### FINISHED_HEIGHT

Definition:

    code            = FINISHED_HEIGHT
    property_group  = PAGE
    data_type       = DECIMAL
    unit            = mm

Purpose:

Defines a finished-page height constraint where required by the selected
production workflow.

It forms a logical pair with:

    FINISHED_WIDTH

Where the production environment does not impose one fixed finished page
size, these properties need not be present.

---

### MIXED_ORIENTATION_ALLOWED

Definition:

    code            = MIXED_ORIENTATION_ALLOWED
    property_group  = PAGE
    data_type       = BOOLEAN
    unit            = NULL

Purpose:

Defines whether the technical production workflow permits mixed page
orientation in the same output.

It does not define the orientation of individual Publication pages.

The actual orientation remains Publication and generation state.

---

## 7.8 Bleed Properties

Required bleed is Production configuration.

It shall not be stored as authoritative Theme configuration.

The approved controlled properties are:

    BLEED_TOP
    BLEED_RIGHT
    BLEED_BOTTOM
    BLEED_LEFT

Each uses:

    property_group  = BLEED
    data_type       = DECIMAL
    unit            = mm

---

### BLEED_TOP

Defines required top-edge bleed.

---

### BLEED_RIGHT

Defines required right-edge bleed.

---

### BLEED_BOTTOM

Defines required bottom-edge bleed.

---

### BLEED_LEFT

Defines required left-edge bleed.

---

Bleed values shall be non-negative.

Where a printer specifies uniform bleed, the application may offer a
simplified interface that applies one value to all four controlled
properties.

The persisted model shall nevertheless retain side-specific values.

The Production Profile stores required bleed dimensions.

It does not store the generated PDF:

    BleedBox

The BleedBox is derived during generation from:

    finished page geometry
        +
    Production bleed requirements

and is later validated against the generated artifact.

---

## 7.9 Printer Marks

### PRINTER_MARKS

Definition:

    code            = PRINTER_MARKS
    property_group  = MARKS
    data_type       = ENUM
    unit            = NULL

Purpose:

Defines whether and which technical printer marks are required.

Permitted values shall belong to a controlled Production vocabulary.

Possible supported configurations may include:

- no marks;
- crop marks;
- registration marks;
- color bars; or
- another explicitly supported marks configuration.

Printer marks are technical production elements.

They are not Theme decoration.

---

## 7.10 Color and Output-Intent Properties

### ICC_PROFILE_REFERENCE

Definition:

    code            = ICC_PROFILE_REFERENCE
    property_group  = COLOR
    data_type       = TEXT
    unit            = NULL

Purpose:

Identifies the application-managed ICC resource required for the
production workflow.

The value may represent an approved logical resource name or another
controlled application reference.

The ICC binary itself shall not be stored in SQLite merely to satisfy the
Production Profile model.

---

### ICC_PROFILE_CHECKSUM

Definition:

    code            = ICC_PROFILE_CHECKSUM
    property_group  = COLOR
    data_type       = TEXT
    unit            = NULL

Purpose:

Optionally identifies the expected ICC resource through an integrity
checksum.

The checksum may be used to verify that the application-managed ICC file
is the expected production resource.

---

### MAXIMUM_TOTAL_INK_COVERAGE

Definition:

    code            = MAXIMUM_TOTAL_INK_COVERAGE
    property_group  = COLOR
    data_type       = DECIMAL
    unit            = percent

Purpose:

Defines the maximum total ink coverage permitted by the selected
production workflow where such a requirement exists.

Where no printer-specific limit is defined, Production shall not invent
one.

Theme remains responsible for design color choices.

Production remains responsible for technical color suitability.

---

## 7.11 Image Properties

### MINIMUM_IMAGE_DPI

Definition:

    code            = MINIMUM_IMAGE_DPI
    property_group  = IMAGE
    data_type       = INTEGER
    unit            = dpi

Purpose:

Defines the minimum permitted effective raster-image resolution under the
selected Production requirements.

The Production Profile stores the minimum requirement.

It shall not store measured effective DPI values belonging to generated
images.

Actual effective image resolution belongs to validation or preflight.

---

## 7.12 Line Properties

### MINIMUM_LINE_WIDTH

Definition:

    code            = MINIMUM_LINE_WIDTH
    property_group  = LINE
    data_type       = DECIMAL
    unit            = pt

Purpose:

Defines the minimum technical printable line width permitted by the
selected production workflow.

Theme may define visual line widths.

Production defines the technical minimum.

Where a Theme-selected line width falls below the Production minimum, the
configuration shall be rejected, constrained, or otherwise resolved
through an approved cross-boundary rule before final production.

Production shall not silently rewrite Theme configuration.

---

## 7.13 Transparency Properties

### TRANSPARENCY_POLICY

Definition:

    code            = TRANSPARENCY_POLICY
    property_group  = TRANSPARENCY
    data_type       = ENUM
    unit            = NULL

Purpose:

Defines the transparency behaviour permitted or required by the selected
production workflow.

Permitted values shall belong to the controlled Production vocabulary and
must correspond to behaviour supported by the generation and validation
pipeline.

For the normal PDF/X-4 workflow, live transparency may be permitted.

Actual transparency characteristics of a generated PDF belong to
validation or preflight results.

---

## 7.14 Overprint Properties

### OVERPRINT_POLICY

Definition:

    code            = OVERPRINT_POLICY
    property_group  = OVERPRINT
    data_type       = ENUM
    unit            = NULL

Purpose:

Defines applicable technical overprint requirements.

The permitted values and their interpretation shall belong to the
controlled Production vocabulary.

Actual overprint behaviour in the generated PDF shall be evaluated during
validation or preflight where required.

---

## 7.15 Font Properties

### FONT_EMBEDDING_POLICY

Definition:

    code            = FONT_EMBEDDING_POLICY
    property_group  = FONT
    data_type       = ENUM
    unit            = NULL

Purpose:

Defines the technical font-embedding requirement applicable to generated
output.

Theme selects visual font families.

Production defines technical requirements concerning those fonts.

Both boundaries must be satisfied.

A visually suitable font shall not be used for final production when it
cannot satisfy the applicable Production requirement.

Arabic suitability remains a separate presentation/application
requirement and shall not be reduced to the font-embedding property.

---

## 7.16 Preflight Properties

### PREFLIGHT_PROFILE_REFERENCE

Definition:

    code            = PREFLIGHT_PROFILE_REFERENCE
    property_group  = PREFLIGHT
    data_type       = TEXT
    unit            = NULL

Purpose:

Identifies the approved external or controlled preflight configuration
where one is required by the Production Profile.

The value identifies the required preflight configuration.

It shall not contain the generated preflight report.

Preflight results belong to artifact validation evidence.

---

## 7.17 Approval Properties

### HUMAN_APPROVAL_REQUIRED

Definition:

    code            = HUMAN_APPROVAL_REQUIRED
    property_group  = APPROVAL
    data_type       = BOOLEAN
    unit            = NULL

Purpose:

Defines whether human production approval is required in addition to
automated technical validation or preflight.

The Production Profile stores the requirement.

It shall not store the approval result for a particular generated
artifact.

Approval result and approval evidence belong to Production Artifact
state.

---

## 7.18 Optional Properties

Not every installed Production Profile must contain every catalog
property.

For example, a Development Profile may not require:

    ICC_PROFILE_REFERENCE

while a printer-specific Production Profile may require it.

The Production Profile Definition shall determine whether a property is:

    required
    optional
    not applicable

The absence of an optional or non-applicable property is valid.

The accidental absence of a required property makes the Production
Profile invalid.

The Production subsystem shall distinguish these cases through the
controlled Production Profile Definition and Property Catalog.

---

## 7.19 Property Validation Layers

Production Profile Value integrity shall be enforced across multiple
layers.

SQLite shall enforce structural integrity where practical, including:

- primary keys;
- foreign keys;
- Production Profile name uniqueness;
- profile/property-code uniqueness;
- approved property-group vocabulary;
- approved data-type vocabulary;
- Boolean domains;
- exactly-one-value structure; and
- required non-null fields.

The Production application shall enforce semantic integrity, including:

- recognized property code;
- correct group;
- correct data type;
- correct unit;
- typed-value-column agreement;
- numeric ranges;
- ENUM membership;
- required-property presence;
- cross-property consistency; and
- compatibility with supported generation capabilities.

The user interface shall not be the sole validation layer.

---

## 7.20 Catalog Extension

A new Production property may be introduced only when an approved
Production requirement establishes a genuine need.

A new property shall define at minimum:

    stable code
    property group
    data type
    unit where applicable
    semantic meaning
    validation rules
    generation behaviour
    preflight relevance where applicable

Ordinary users shall not create arbitrary Production property codes.

A new dedicated database column or table shall not be introduced merely
because another controlled Production Profile requirement is added.

The existing typed Production Profile Value mechanism shall be used where
the requirement fits the approved model.

---

## 7.21 Version 1 Catalog Summary

The currently approved Version 1 Production Property Catalog is:

| Code | Group | Data Type | Unit |
|---|---|---|---|
| `PDF_STANDARD` | PDF | ENUM | — |
| `FINISHED_WIDTH` | PAGE | DECIMAL | mm |
| `FINISHED_HEIGHT` | PAGE | DECIMAL | mm |
| `MIXED_ORIENTATION_ALLOWED` | PAGE | BOOLEAN | — |
| `BLEED_TOP` | BLEED | DECIMAL | mm |
| `BLEED_RIGHT` | BLEED | DECIMAL | mm |
| `BLEED_BOTTOM` | BLEED | DECIMAL | mm |
| `BLEED_LEFT` | BLEED | DECIMAL | mm |
| `PRINTER_MARKS` | MARKS | ENUM | — |
| `ICC_PROFILE_REFERENCE` | COLOR | TEXT | — |
| `ICC_PROFILE_CHECKSUM` | COLOR | TEXT | — |
| `MAXIMUM_TOTAL_INK_COVERAGE` | COLOR | DECIMAL | percent |
| `MINIMUM_IMAGE_DPI` | IMAGE | INTEGER | dpi |
| `MINIMUM_LINE_WIDTH` | LINE | DECIMAL | pt |
| `TRANSPARENCY_POLICY` | TRANSPARENCY | ENUM | — |
| `OVERPRINT_POLICY` | OVERPRINT | ENUM | — |
| `FONT_EMBEDDING_POLICY` | FONT | ENUM | — |
| `PREFLIGHT_PROFILE_REFERENCE` | PREFLIGHT | TEXT | — |
| `HUMAN_APPROVAL_REQUIRED` | APPROVAL | BOOLEAN | — |

This catalog represents the currently approved physical Production
property vocabulary.

Additional Production requirements described in higher-level
specifications shall not automatically become persistent profile
properties unless their controlled representation has been approved.

---

## 7.22 Catalog Invariant

Production Profile Values represent controlled technical requirements.

They shall never become a storage location for arbitrary configuration or
generated artifact results.

For every persisted Production Profile Value:

- the code shall be recognized;
- the group shall match the catalog;
- the data type shall match the catalog;
- the unit shall match the catalog where applicable;
- exactly one typed value shall be populated;
- the value shall satisfy semantic validation; and
- the property shall represent a production requirement rather than an
  observed artifact result.

The Production Property Catalog is the authoritative application-level
vocabulary through which those requirements are interpreted.

# 8. Production Profile Definition Resources and Loading

## 8.1 Purpose

Production Profiles are reusable descriptions of technical output
requirements.

Family Book requires a controlled mechanism through which such profiles
can be defined outside an individual project database and subsequently
installed into a project.

The Production subsystem shall therefore distinguish between:

    Production Profile Definition

and:

    Installed Production Profile

A Production Profile Definition is a reusable external definition
resource.

An Installed Production Profile is the validated current configuration
persisted in a Family Book project database.

The loading process transforms the former into the latter.

---

## 8.2 Definition Resource Concept

A Production Profile Definition describes a complete reusable Production
Profile that may be loaded into a Family Book project.

Examples may include definitions for:

    Development

    Generic PDF/X-4

    specific printer requirements

    specific press or production workflows

Definition resources exist independently of a particular `.fbk` project
database.

The same definition may therefore be installed into multiple projects.

A definition resource is not itself persistent project state.

Once successfully loaded, the installed Production Profile stored in the
project database becomes the authoritative current Production
configuration for that profile.

---

## 8.3 YAML as the Version 1 Resource Format

Version 1 shall use YAML as the serialization format for Production
Profile Definition resources.

Conceptually:

    Production Profile Definition
            │
            │ Version 1 serialization
            ▼
           YAML

YAML is a representation format.

It is not the architectural identity of a Production Profile.

The Production subsystem architecture shall therefore operate in terms
of:

    Production Profile Definition

rather than making YAML syntax part of the subsystem's conceptual model.

A future approved application version may support another serialization
format without changing the fundamental Production Profile architecture.

---

## 8.4 Definition versus Installed Profile

A Production Profile Definition and an Installed Production Profile have
different responsibilities.

The definition resource provides reusable configuration suitable for
loading.

The installed profile provides current project Production configuration.

Conceptually:

    Definition Resource
            │
            ▼
          Loader
            │
            ▼
        Validation
            │
            ▼
    Installed Profile
            │
            ▼
      Project Database

The definition resource shall not be consulted repeatedly during normal
publication generation.

Once a profile has been successfully installed, Production consumers
shall obtain its effective current values through the Production
subsystem and Database subsystem.

Changing the external definition file alone shall not silently modify an
installed project Production Profile.

A changed definition affects a project only when it is deliberately
loaded or otherwise applied through an approved Production operation.

---

## 8.5 Definition Structure

A Version 1 Production Profile Definition shall contain sufficient
information to construct one complete Production Profile.

Conceptually, the definition consists of:

    metadata
    profile
    properties

The exact YAML syntax is an implementation concern, but the conceptual
structure shall remain controlled.

For example:

    metadata
        definition information

    profile
        installed profile metadata

    properties
        controlled Production property values

The loader shall interpret this structure and produce an
application-level Production Profile Definition model before persistence
is attempted.

---

## 8.6 Profile Metadata

The definition shall provide the persistent profile-level information
required to construct:

    production_profile

This includes, as applicable:

    name
    description
    printer_name

The loader shall not require definition resources to provide database
identity or operational timestamps.

The following are project persistence concerns and shall be established
by the application:

    production_profile_id
    created_at
    updated_at

External definition resources shall therefore describe semantic profile
identity and configuration rather than SQLite row identity.

---

## 8.7 Property Representation

Production Profile Definitions shall express Production requirements
using the controlled Production Property Catalog.

Properties shall ultimately resolve to stable Production codes such as:

    PDF_STANDARD
    FINISHED_WIDTH
    FINISHED_HEIGHT
    BLEED_TOP
    MINIMUM_IMAGE_DPI
    FONT_EMBEDDING_POLICY

Version 1 definitions may use these stable controlled codes directly.

The definition shall not be permitted to create arbitrary new Production
property identities.

For each supplied property, the loader shall resolve the code against the
Production Property Catalog.

The catalog determines:

    property_group
    data_type
    unit
    validation rules
    generation behaviour
    preflight relevance

The definition supplies the configured value.

It shall not redefine the catalog semantics.

---

## 8.8 Production Property Catalog Authority

The Production Property Catalog is authoritative over property
definitions.

A YAML resource shall not be able to change the controlled meaning of:

    code
    property_group
    data_type
    unit

For example, a definition containing:

    MINIMUM_IMAGE_DPI

cannot redefine that property as:

    property_group = PAGE

or:

    data_type = TEXT

or:

    unit = mm

The loader shall derive or verify controlled property metadata from the
Production Property Catalog.

Unknown property codes shall cause definition validation to fail.

This prevents external definition resources from turning
`production_profile_value` into an unrestricted key/value mechanism.

---

## 8.9 Loading Pipeline

The Version 1 Production Profile loading pipeline shall conceptually be:

    Production Profile Definition Resource
                    │
                    ▼
                 Loader
                    │
                    ▼
           Definition Parsing
                    │
                    ▼
          Catalog Resolution
                    │
                    ▼
        Semantic Validation
                    │
                    ▼
      Complete Validated Profile
                    │
                    ▼
          Production Manager
                    │
                    ▼
       Database Operations Boundary
                    │
                    ▼
        Atomic Persistence Update

Persistence shall occur only after the complete definition has been
successfully parsed and validated.

The loader shall not progressively modify persistent Production state
while still discovering whether the definition is valid.

---

## 8.10 Validation Before Persistence

A Production Profile Definition shall be validated before installation.

Validation shall include, as applicable:

- required definition structure;
- required profile metadata;
- recognized Production property codes;
- property uniqueness;
- correct data types;
- correct canonical units;
- valid Boolean values;
- valid ENUM membership;
- numeric ranges;
- required-property presence;
- cross-property consistency;
- supported PDF standards;
- supported generation capabilities; and
- other controlled Production rules.

Validation shall distinguish between:

    required property missing

and:

    optional or non-applicable property absent

according to the controlled definition and Production requirements.

An invalid definition shall not partially modify the installed profile.

---

## 8.11 Atomic Profile Installation

Installation of one Production Profile shall be an atomic operation.

The atomic unit is:

    one Production Profile
        +
    its complete Production Profile Value set

The operation shall either:

    install the complete valid profile

or:

    leave persistent Production state unchanged

It shall not leave a partially installed profile.

The Database Operations boundary shall provide the transaction control
required for this behaviour.

Conceptually:

    BEGIN

        create or update profile metadata

        replace complete value set
        belonging to that profile

    COMMIT

If any required operation fails:

    ROLLBACK

---

## 8.12 Existing Profile Replacement

Production Profile loading shall follow the current-configuration model.

Where a deliberately loaded definition corresponds to an existing
installed Production Profile, the approved loading operation may replace
that profile's current configuration.

Replacement shall operate on that profile only.

Conceptually:

    Existing Profile A
        values A1

            ↓ load revised definition

    Existing Profile A
        values A2

Other installed Production Profiles shall remain unchanged.

Replacement shall not create a Production Profile Version entity.

The previous current value set does not remain as a database profile
version merely because replacement occurred.

Where historical evidence is required for a deliberately retained
Production Artifact, that evidence belongs to the artifact's immutable
generation state.

---

## 8.13 Multiple Installed Profiles

Unlike Theme, Version 1 may contain multiple installed Production
Profiles.

For example:

    Development

    Generic PDF/X-4

    Printer A

    Printer B

Loading or replacing one profile shall not delete unrelated profiles.

Therefore Production loading shall not implement a global operation
equivalent to:

    DELETE all Production Profiles

followed by reconstruction of every profile.

The replacement boundary is one identified Production Profile and its
complete value set.

The application shall preserve all other installed profiles.

---

## 8.14 Failure Behaviour

A failed Production Profile load shall leave the previously valid
persistent state intact.

Failure may occur because of:

- malformed YAML;
- invalid definition structure;
- missing required metadata;
- unknown Production property codes;
- invalid property values;
- unsupported ENUM values;
- invalid cross-property combinations;
- missing required properties;
- unsupported generation requirements; or
- persistence failure.

The loader and Production Manager shall report the failure through the
approved application error boundary.

No failed load shall intentionally leave:

    an incomplete Production Profile

    a partially replaced value set

    orphaned Production Profile Values

or:

    unrelated Production Profiles modified

---

## 8.15 Definition Metadata and Schema Version

Production Profile Definition resources may contain definition-level
metadata required to identify and interpret the reusable resource.

This may include an application-controlled definition format version.

Such a version identifies the structure of the external definition
resource.

For example:

    metadata:
        format_version: 1

The exact field name and YAML structure shall be finalized during
implementation design.

Definition format versioning shall not be confused with Production
Profile versioning.

They represent different concepts:

    Definition format version
        = how the external resource is interpreted

    Production Profile
        = current installed technical requirements

    generation_state_version
        = how retained artifact generation-state JSON is interpreted

Version 1 shall not create a persistent Production Profile Version entity
merely because definition resources have a format version.

---

## 8.16 Resource Location and Discovery

Production Profile Definition resources shall be managed as application
resources rather than project database rows until deliberately installed.

The implementation may provide a controlled resource directory analogous
to other Family Book reusable definition resources.

Conceptually:

    resources/
        production/
            profiles/
                ...

The exact filesystem location and naming convention shall be finalized
during implementation.

Resource discovery shall not itself modify project state.

A profile becomes installed only through an explicit Production loading
operation.

User-supplied definition resources, if supported, shall pass through the
same parsing, catalog resolution, validation, and persistence boundaries
as application-supplied definitions.

---

## 8.17 Application and Renderer Independence

Production Profile Definition resources shall describe Family Book
Production requirements.

They shall not become uncontrolled renderer command files.

For example, the definition may state:

    PDF_STANDARD = PDF/X-4

The Production and Renderer integration layers determine how that
requirement is translated into the applicable rendering configuration.

Likewise:

    BLEED_TOP = 3 mm

expresses a Family Book Production requirement.

The definition shall not need to encode arbitrary renderer-specific
command syntax merely to express that requirement.

This separation permits:

    Production vocabulary

to remain stable while:

    renderer implementation

may evolve independently.

Renderer-specific integration belongs at the Production/Renderer
boundary.

---

## 8.18 Theme Pattern Reuse Boundary

Production Profile loading deliberately follows the successful
configuration-loading pattern already established by the Theme
subsystem.

The shared architectural pattern is:

    reusable definition resource
            │
            ▼
    subsystem-specific loader
            │
            ▼
    controlled property catalog
            │
            ▼
    complete validated configuration
            │
            ▼
    subsystem manager
            │
            ▼
    Database Operations
            │
            ▼
    atomic persistent current state

Production shall not, however, reuse Theme-specific semantics.

Important differences include:

    Theme
        one current Theme configuration

    Production
        multiple installed Production Profiles

and:

    Theme replacement
        replaces the complete current Theme

    Production replacement
        replaces one Production Profile and
        its complete value set

Production shall therefore reuse the architectural pattern where useful
without coupling Production implementation to Theme classes or Theme
property semantics.

---

## 8.19 Loading Invariant

Production Profile loading shall preserve the following invariant:

> An installed Production Profile is a complete, validated, current
> technical production configuration derived from a controlled
> Production Profile Definition and persisted atomically.

Therefore:

- external definitions shall not become authoritative merely by existing
  on disk;
- YAML shall remain a Version 1 serialization format rather than the
  conceptual Production model;
- property semantics shall come from the Production Property Catalog;
- invalid definitions shall not partially modify project state;
- loading one profile shall not modify unrelated installed profiles;
- replacing a profile shall replace its current configuration rather
  than create database profile versions;
- persistent database identity and timestamps shall remain
  application-controlled; and
- retained historical generation evidence shall remain the
  responsibility of Production Artifact generation state.

The Production subsystem owns the transition from reusable definition
resource to validated installed Production Profile.
