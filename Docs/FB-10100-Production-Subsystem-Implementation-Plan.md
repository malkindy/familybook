# FB-10100 — Production Subsystem Implementation Plan

**Status:** Complete

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This document defines the implementation plan for the Family Book
Production Subsystem established by:

    FB-10000 — Production Subsystem Architecture

The purpose of the implementation is to introduce the minimum
application and persistence infrastructure required to manage controlled
Production Profiles.

The initial implementation shall support:

- the controlled Production Property Catalog;
- reusable Production Profile Definition resources;
- loading and validation of Production Profile Definitions;
- installation of Production Profiles into a Family Book project;
- replacement of one installed Production Profile;
- persistence of Production Profile Values;
- retrieval of installed Production Profiles; and
- integration with the existing Project and Database subsystem
  boundaries.

The implementation shall establish Production configuration before
Publisher, Renderer, preflight, and Production Artifact workflows depend
upon it.

---

# 2. Implementation Principles

## 2.1 Architecture First

Implementation shall conform to FB-10000.

Code shall not introduce Production concepts merely because they are
convenient to implement.

In particular, Version 1 shall not introduce:

- Production Profile Version entities;
- profile-history tables;
- renderer command configuration as Production architecture;
- persistent generated layout;
- persistent validation results as Production Profile Values; or
- arbitrary user-defined Production property codes.

---

## 2.2 Current-State Model

An installed Production Profile represents current technical production
requirements.

Loading a revised definition for an existing profile shall replace that
profile's current configuration.

It shall not create a historical Production Profile version.

Historical evidence concerning a deliberately retained generated output
belongs to Production Artifact generation state.

---

## 2.3 Multiple Production Profiles

A Family Book project may contain multiple installed Production Profiles.

Operations affecting one profile shall not modify unrelated profiles.

The implementation shall therefore use a profile-specific replacement
boundary rather than a global Production configuration replacement.

---

## 2.4 Existing Family Book Boundaries

Production shall use the established Family Book subsystem boundaries.

Conceptually:

    Application
        ↓
    Project / Production
        ↓
    Database Operations
        ↓
    Persistence
        ↓
    SQLite

Production implementation shall not execute SQLite directly outside the
Database subsystem.

---

# 3. Initial Package Structure

## 3.1 Production Package

Create:

    src/familybook/production/

Initial modules shall be:

    __init__.py
    model.py
    property_catalog.py
    loader.py
    manager.py

Additional modules shall be introduced only where implementation
responsibility establishes a genuine need.

---

# 4. Production Property Catalog

## 4.1 Purpose

The Production Property Catalog shall provide the application-controlled
definition of every supported Production Profile Value.

The catalog shall prevent external definition resources and ordinary
application operations from inventing arbitrary Production property
semantics.

---

## 4.2 Property Definition

`property_catalog.py` shall define an immutable representation of one
controlled Production property.

Conceptually:

    ProductionPropertyDefinition

with information including:

    code
    property_group
    data_type
    unit

The implementation may later include additional controlled metadata where
required for:

    validation
    ENUM membership
    generation behaviour
    preflight relevance

Such additions shall remain application-controlled.

---

## 4.3 Version 1 Catalog

The initial catalog shall implement the approved Version 1 vocabulary:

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

Each code shall have the group, data type, and unit established by
FB-10000 and the approved database design.

---

## 4.4 Catalog Resolution

The catalog shall provide controlled resolution by property code.

Conceptually:

    resolve(code)

shall return the corresponding controlled property definition.

Unknown codes shall be rejected.

The loader shall not infer property semantics from the value appearing in
a YAML resource.

---

# 5. Production Model

## 5.1 Purpose

`model.py` shall contain application-level data structures required to
represent a parsed and validated Production Profile Definition.

These structures shall remain independent of SQLite row identity.

---

## 5.2 Production Property Record

Define a representation for one configured Production property.

Conceptually:

    ProductionPropertyRecord

containing:

    code
    property_group
    data_type
    unit
    value

The record represents one resolved configured requirement.

It does not represent a validation result.

---

## 5.3 Production Profile Definition

Define:

    ProductionProfileDefinition

containing profile-level information such as:

    name
    description
    printer_name
    properties

The definition shall represent one complete profile ready for
installation after successful validation.

It shall not require:

    production_profile_id
    created_at
    updated_at

because those belong to project persistence.

---

## 5.4 No Premature Runtime Profile Model

The initial implementation shall not introduce a separate complex
Production runtime object merely to mirror the persistent profile.

A new runtime representation shall be introduced only when Publisher,
Renderer, validation, or another concrete consumer establishes a need.

---

# 6. Production Profile Loader

## 6.1 Purpose

`loader.py` shall implement:

    ProductionProfileLoader

The loader shall transform a reusable Production Profile Definition
resource into a complete validated application-level definition.

---

## 6.2 Version 1 Input Format

Version 1 shall load YAML Production Profile Definition resources.

The loader shall use safe YAML parsing.

YAML remains the Version 1 serialization format rather than the
architectural identity of Production Profiles.

---

## 6.3 Loading Stages

The loader shall perform conceptually:

    read resource
        ↓
    parse YAML
        ↓
    validate structure
        ↓
    read profile metadata
        ↓
    enumerate property values
        ↓
    resolve each property through catalog
        ↓
    convert to controlled typed value
        ↓
    validate complete profile
        ↓
    return ProductionProfileDefinition

No persistence shall occur during these stages.

---

## 6.4 Property Resolution

For each supplied property code, the loader shall obtain:

    property_group
    data_type
    unit

from the Production Property Catalog.

The YAML resource shall provide the configured value.

The loader shall reject unknown property codes.

---

## 6.5 Typed Values

The loader shall convert values according to the controlled catalog data
type:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM

Invalid type conversion shall fail loading before persistence.

---

## 6.6 Definition Validation

Initial validation shall include:

- valid YAML structure;
- required profile name;
- recognized property codes;
- no duplicate property codes;
- correct value types;
- valid units derived from the catalog;
- required controlled ENUM values where defined;
- numeric constraints where defined; and
- required cross-property rules implemented for Version 1.

Validation may be expanded incrementally as Production capabilities are
implemented.

---

# 7. Production Manager

## 7.1 Purpose

`manager.py` shall implement the Production application coordinator:

    ProductionManager

The manager shall coordinate Production Profile installation and
retrieval through the Database Operations boundary.

It shall not contain SQLite statements.

---

## 7.2 Initial Responsibilities

Initial responsibilities shall include:

    install_profile()

and the minimum retrieval operations required to verify and consume
installed Production Profiles.

A convenience operation such as:

    load_profile(path)

may coordinate:

    ProductionProfileLoader
        +
    install_profile()

where consistent with existing Family Book patterns.

---

## 7.3 Installation Boundary

The manager shall receive a complete validated:

    ProductionProfileDefinition

and convert it into the applicable Database persistence request.

The Database subsystem remains responsible for atomic persistence.

---

# 8. Database Contracts

## 8.1 Purpose

Production shall communicate with Persistence using explicit Database
contracts.

Production classes shall not depend on Persistence implementation
details.

---

## 8.2 Production Profile Value Contract

Introduce the minimum value representation required by the persistence
request.

Conceptually:

    ProductionProfileValue

containing the controlled persisted information required for one value.

The final field structure shall align exactly with:

    production_profile_value

and the approved typed-value rules.

---

## 8.3 Replace Production Profile Request

Introduce:

    ReplaceProductionProfileRequest

The request shall represent atomic installation or replacement of:

    one Production Profile
        +
    its complete Production Profile Value set

It shall include the profile metadata and complete resolved value set
required by Persistence.

---

## 8.4 Retrieval Request

Introduce the minimum retrieval contract required to obtain an installed
Production Profile.

Conceptually:

    GetProductionProfileRequest

The exact lookup identity shall be selected during implementation based
on the approved profile identity boundary.

Version 1 should prefer stable application meaning rather than exposing
SQLite row identity unnecessarily.

---

## 8.5 Retrieval Result

Introduce:

    ProductionProfileResult

or an equivalent explicit result contract containing the installed
profile metadata and values.

The result shall remain a Database contract rather than a Production
domain implementation object.

---

# 9. Operations Integration

## 9.1 Request Routing

`Operations.execute()` shall recognize the new Production persistence
requests and delegate them to Persistence.

---

## 9.2 Transaction Boundary

`ReplaceProductionProfileRequest` shall be transaction-controlled by
Operations.

Conceptually:

    begin transaction

    persistence.execute(
        ReplaceProductionProfileRequest
    )

    commit transaction

On failure:

    rollback transaction

This follows the established Family Book pattern used for complete
configuration replacement.

---

## 9.3 Atomicity Requirement

The transaction shall cover both:

    production_profile

and:

    production_profile_value

for the affected profile.

No successful operation may expose a profile whose metadata and value set
belong to different replacement states.

---

# 10. Persistence Implementation

## 10.1 Profile Identification

Persistence shall determine whether the requested Production Profile
already exists using the approved persistent uniqueness rule.

The current physical schema defines profile name uniqueness.

The initial implementation may therefore use the controlled profile name
to identify an existing installed profile.

---

## 10.2 New Profile Installation

Where no matching profile exists:

    INSERT production_profile

then obtain its:

    production_profile_id

and insert the complete validated value set into:

    production_profile_value

---

## 10.3 Existing Profile Replacement

Where the profile already exists:

    UPDATE production_profile metadata

then:

    DELETE production_profile_value
    WHERE production_profile_id = ?

then insert the complete new value set.

Only the selected profile's values shall be replaced.

---

## 10.4 Unrelated Profiles

Persistence shall never delete or modify unrelated Production Profiles as
a side effect of profile installation.

This shall be explicitly verified.

---

## 10.5 Timestamps

Persistence shall maintain:

    created_at
    updated_at

according to the approved database semantics.

Replacing an existing profile shall preserve its original creation
identity while updating its modification timestamp.

Each inserted Production Profile Value shall receive the applicable
current:

    updated_at

value.

---

# 11. Project Integration

## 11.1 Project Operation

The Project boundary shall expose the minimum operation required to load a
Production Profile Definition into the current project.

Conceptually:

    Project.load_production_profile(path)

The exact public method name shall be finalized during implementation.

---

## 11.2 Coordination

The Project operation shall coordinate the established Production
components rather than implement Production rules itself.

Conceptually:

    Project
        ↓
    ProductionProfileLoader
        ↓
    ProductionManager
        ↓
    Operations
        ↓
    Persistence

---

# 12. Application Service Integration

## 12.1 Project Service

Where required by the application layer, `ProjectService` shall expose a
corresponding Production Profile loading operation.

This permits later Web application integration without allowing routes to
construct Persistence requests directly.

---

## 12.2 Web Interface

A Production Profile Web interface is not required for the first
implementation milestone.

Initial implementation and verification may operate through direct
application/service calls.

Web configuration shall be introduced only after the Production core has
been verified.

---

# 13. Definition Resources

## 13.1 Resource Directory

Create a controlled Version 1 resource location for Production Profile
Definitions.

The final path shall be selected consistently with the existing Family
Book resource organization.

A likely structure is:

    resources/
        production/
            profiles/

The exact directory shall be confirmed during implementation rather than
treated as an architectural requirement.

---

## 13.2 Initial Definition

At least one controlled Production Profile Definition shall be created for
verification.

The first profile should be intentionally simple while exercising several
property types.

A later milestone may introduce a complete normal PDF/X-4 production
profile derived from the approved Press Output requirements.

---

# 14. Verification Strategy

## 14.1 Verification Philosophy

Production implementation shall be developed through small executable
verification programs consistent with existing Family Book development
practice.

Each milestone shall establish one clear capability before the next is
introduced.

---

## 14.2 Verification M01 — Property Catalog

Verify:

- catalog creation;
- all approved Version 1 codes are present;
- correct group;
- correct data type;
- correct unit; and
- unknown-code rejection.

---

## 14.3 Verification M02 — Definition Model

Verify construction of:

    ProductionPropertyRecord
    ProductionProfileDefinition

without database dependency.

---

## 14.4 Verification M03 — Loader

Load a controlled YAML definition and verify:

- profile metadata;
- property count;
- property codes;
- resolved groups;
- resolved data types;
- resolved units; and
- typed values.

Also verify rejection of at least one invalid definition.

---

## 14.5 Verification M04 — New Profile Persistence

Install one Production Profile into a clean test project.

Verify:

    production_profile = 1 row

and the expected number of:

    production_profile_value

rows.

Verify persisted metadata and values.

---

## 14.6 Verification M05 — Profile Replacement

Load a revised definition having the same profile identity.

Verify:

- no second profile row is created;
- profile metadata is updated where applicable;
- the old value set is replaced;
- removed properties no longer exist;
- new properties exist;
- changed values contain the new values; and
- unrelated database state remains intact.

---

## 14.7 Verification M06 — Multiple Profiles

Install at least two different Production Profiles.

Replace one of them.

Verify that the other profile remains completely unchanged.

This milestone establishes the profile-specific atomic replacement
boundary.

---

## 14.8 Verification M07 — Transaction Rollback

Cause a controlled persistence failure during replacement.

Verify that the previously valid profile remains intact.

No partial new value set shall remain.

---

## 14.9 Verification M08 — Retrieval

Retrieve an installed Production Profile through:

    Production Manager
        ↓
    Operations
        ↓
    Persistence

Verify that the returned metadata and complete value set match persistent
state.

---

## 14.10 Verification M09 — Project Integration

Load a Production Profile through the Project/Application boundary.

Verify that application callers do not require direct Database or
Persistence access.

---

# 15. Implementation Sequence

The recommended implementation sequence is:

    M01
    Production Property Catalog

        ↓

    M02
    Production Definition Model

        ↓

    M03
    Production Profile Loader

        ↓

    M04
    Database Contracts

        ↓

    M05
    Production Manager

        ↓

    M06
    Operations Transaction Integration

        ↓

    M07
    Persistence Installation / Replacement

        ↓

    M08
    Retrieval

        ↓

    M09
    Project / Application Integration

        ↓

    M10
    Controlled Production Profile Resources

This sequence deliberately establishes semantic control before persistent
mutation.

---

# 16. Deferred Production Capabilities

The initial Production Profile implementation shall not attempt to
implement the entire output pipeline.

The following remain later Production milestones:

- Renderer integration;
- Prince configuration;
- PDF generation;
- PDF/X validation;
- ICC resource resolution;
- image-resolution inspection;
- line-width validation;
- transparency inspection;
- overprint inspection;
- font-embedding inspection;
- external preflight;
- human approval workflow;
- Production Artifact creation;
- Production Finding creation;
- generation-state snapshot construction; and
- final press-ready artifact lifecycle.
- completion of the general Theme asset-resolution capability, including


  removal of renderer-specific asset shortcuts where appropriate;

The Production Profile foundation shall be completed first because these
capabilities depend upon controlled technical requirements.

---

# 17. Completion Criteria

The initial Production Profile implementation shall be considered
complete when:

1. the Version 1 Production Property Catalog exists in application code;

2. controlled YAML Production Profile Definitions can be loaded;

3. definitions are resolved and validated against the catalog;

4. a complete Production Profile can be installed into a project;

5. an existing profile can be atomically replaced;

6. multiple profiles can coexist without unintended modification;

7. failed replacement preserves the previously valid profile;

8. installed profiles can be retrieved through the approved subsystem
   boundaries;

9. Project/Application integration can invoke Production loading without
   direct Persistence access; and

10. all associated verification programs pass.

At that point the Production subsystem will provide a stable technical
configuration foundation upon which Publisher and Renderer integration
can proceed.

---

# 18. Implementation Invariant

The implementation shall preserve the following invariant:

> Production configuration entering persistent project state is complete,
> controlled, catalog-resolved, validated, and atomically installed for
> exactly one Production Profile.

No implementation convenience shall weaken that boundary.