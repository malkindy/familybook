# FB-9100 — Publisher Implementation Plan

**Status:** Draft

**Branch:** `fb-8000-publication`

**Parent Architecture:**
`Docs/FB-9000-Publisher-Subsystem-Architecture.md`

---

# 1. Purpose

This document defines the controlled implementation sequence for the
Family Book Publisher Subsystem.

The implementation shall derive directly from the architectural
responsibilities and boundaries established by FB-9000.

Publisher implementation shall proceed incrementally.

No Publisher component shall be introduced merely because it appears
convenient.

Every implementation stage shall correspond to an approved Publisher
responsibility.

---

# 2. Implementation Objective

The Version 1 Publisher Subsystem shall construct the complete Family
Book from:

- persistent Publication configuration;
- persistent authored Publication Content;
- the completed Layout Result;
- published Person occurrence information;
- resolved Theme configuration;
- applicable Production Profile information; and
- Publisher-generated publication content.

Publisher shall then prepare the complete publication representation and
coordinate rendering through the approved renderer boundary.

The initial renderer implementation may use Prince.

---

# 3. Architectural Constraints

Implementation shall preserve the following established boundaries.

## Database

Persistent information shall be obtained and stored through:

    Project
        ↓
    Operations
        ↓
    Persistence

Publisher shall not execute SQL directly.

Publisher shall not introduce a parallel persistence layer.

---

## Layout

Publisher shall consume Layout through the approved Layout application
service.

Publisher shall not reproduce:

- Family Stream generation;
- geometry;
- Family Unit placement;
- Person Box placement;
- chart allocation;
- relationship routing;
- RTL layout rules; or
- family-tree HTML generation.

Layout already provides published Person occurrence destinations through
the approved occurrence contract.

---

## Theme

Publisher shall reuse the existing Theme-loading architecture:

    Project
        ↓
    ThemeManager
        ↓
    Operations
        ↓
    Persistence

Publisher shall not load Theme YAML directly or duplicate Theme property
resolution.

---

## Rendering

Rendering shall remain behind a renderer interface or adapter.

Prince-specific behaviour shall not enter Publisher domain models.

---

## Pagination

Publisher owns complete-book pagination policy.

The renderer performs technical physical pagination.

Layout shall not calculate page numbers.

Publisher-generated Index and Table-of-Contents references shall use
stable destinations and renderer-assisted page references where
practical.

---

# 4. Implementation Strategy

Publisher implementation shall proceed in controlled stages.

Each stage shall:

1. inspect the relevant existing architecture;
2. define the smallest required responsibility;
3. identify existing reusable services;
4. implement only that responsibility;
5. add focused verification;
6. run regression verification;
7. commit the completed stage before proceeding.

Implementation shall proceed one file or one tightly related
responsibility at a time.

---

# 5. Stage 1 — Persistent Publisher Input Services

## Objective

Provide the Publisher Subsystem with approved access to existing
persistent publication information.

The current database schema already contains:

    publication
    publication_content
    production_profile
    production_profile_value

The implementation shall expose the required information through the
existing Database Subsystem architecture.

---

## Required Investigation

Before implementation:

- inspect current `db/contracts.py`;
- inspect `Operations.execute`;
- inspect existing Persistence request dispatch;
- inspect current Project service methods;
- inspect the exact schema definitions for:
  - publication;
  - publication_content;
  - production_profile;
  - production_profile_value.

---

## Expected Capabilities

Publisher will likely require read capabilities equivalent to:

    get Publication Configuration
    get Publication Content
    get selected Production Profile
    get Production Profile values

The final request/result names shall follow existing Family Book
contract conventions.

Names shall not be frozen until the current Operations catalog has been
reviewed.

---

## Constraints

No schema change shall be introduced unless an actual requirement proves
the current schema insufficient.

No `PublicationReader` abstraction shall be introduced merely to wrap
existing Project/Operations access.

---

## Verification

Focused verification shall prove:

- Publication Configuration can be retrieved;
- Publication Content can be retrieved;
- content types are preserved;
- Production Profile linkage is correct;
- Production Profile values can be obtained;
- Publisher does not access SQLite directly.

---

# 6. Stage 2 — Publisher Application Service Boundary

## Objective

Introduce the application-facing Publisher capability.

Conceptually:

    Application
        ↓
    PublisherService
        ↓
    Publisher workflow

The initial service shall remain small.

---

## Responsibilities

The Publisher Service shall eventually:

- accept a Publication generation request;
- establish project context;
- obtain required Publisher inputs;
- coordinate Layout;
- coordinate publication assembly;
- coordinate rendering;
- return a controlled generation result.

The first implementation shall introduce only the minimum behaviour
required by the active development milestone.

---

## Non-Responsibilities

Publisher Service shall not:

- execute SQL;
- calculate Layout geometry;
- load Theme files directly;
- construct renderer command lines;
- contain Index-generation algorithms;
- contain detailed publication-assembly logic.

---
# 7. Stage 3 — Runtime Publication Assembly Model

## Objective

Define the transient Publisher-owned representation of the complete
logical book.

The Publication Assembly shall represent the ordered semantic structure
of the finished Publication before renderer-specific output is produced.

This model shall be distinct from:

- persistent `publication`;

- persistent `publication_content`;

- Layout runtime Publication Graph;

- Layout HTML;

- renderer output.

---

## Conceptual Model

The runtime model shall contain concepts equivalent to:

    PublicationAssembly

        publication identity

        metadata

        cover

        interior

        generated content

        Layout content

        references

The logical Publication shall consist of two principal parts:

    PublicationAssembly
        Cover
        Interior

The Cover and Interior have different publication and pagination
behaviour and shall remain logically distinguishable within the
assembly.

---

## Cover Assembly

The logical Cover shall contain:

    Cover
        Front Cover
        Back Cover

The Front Cover and Back Cover shall always exist as logical Publication
components.

The Cover shall not participate in visible interior page numbering.

The Front Cover may reuse authored Publication Content such as:

- `TITLE`;

- `SUBTITLE`.

The Back Cover shall exist logically even when no authored Back Cover
content is present.

No persistent Back Cover authored-content role is currently defined by
the approved Publication Content schema.

Shared authored content shall not be duplicated merely because it is
used in more than one logical location.

Physical cover components such as:

- spine;

- flaps;

- wraparound dimensions;

- bleed;

- other binding-specific structures;

shall not be assumed by the logical Publication Assembly.

Their existence and physical requirements shall be determined by the
selected Production Profile during later production processing.

The Theme shall define the visual presentation of cover content.

The Publication shall supply Publication-specific authored content and
selected assets.

The Production Profile shall supply physical manufacturing
requirements.

---

## Interior Assembly

The Interior shall consist of ordered semantic Publication Sections.

The runtime model may contain a concept equivalent to:

    PublicationSection

        semantic section type

        content

        identity

        destination where applicable

The initial controlled section types shall be:

    TITLE_PAGE
    DEDICATION
    ACKNOWLEDGEMENTS
    INTRODUCTION
    EXPLANATORY_TEXT
    FAMILY_TREE
    INDEX

The canonical Version 1 section order shall be:

    TITLE_PAGE
    DEDICATION
    ACKNOWLEDGEMENTS
    INTRODUCTION
    EXPLANATORY_TEXT
    FAMILY_TREE
    INDEX

`TITLE_PAGE`, `FAMILY_TREE`, and `INDEX` are structural Publication
sections.

`DEDICATION`, `ACKNOWLEDGEMENTS`, `INTRODUCTION`, and
`EXPLANATORY_TEXT` are optional authored sections and shall be omitted
when their corresponding authored content is absent.

Version 1 shall use Publisher-controlled canonical section ordering.

Arbitrary user reordering of Publication Sections is outside the
Version 1 scope.

---

## Authored Content Reuse

Publication Content defines what the Publication says.

Publication Assembly defines where that content is used.

The same authored content may therefore be referenced by more than one
logical Publication component.

For example:

    TITLE
        -> Front Cover
        -> Title Page

and:

    SUBTITLE
        -> Front Cover
        -> Title Page

Separate authored values such as `COVER_TITLE` and
`TITLE_PAGE_TITLE` shall not be introduced merely to represent
different placements of the same semantic content.

---

## Pagination Behaviour

The Cover shall not carry a visible page number.

The following preliminary Interior sections shall not carry visible
page numbers:

- `TITLE_PAGE`;

- `DEDICATION`;

- `ACKNOWLEDGEMENTS`;

- `INTRODUCTION`;

- `EXPLANATORY_TEXT`.

Visible Publication page numbering shall begin with the first
`FAMILY_TREE` page as Page 1.

The `INDEX` shall follow the Family Tree and continue the same visible
page-number sequence.

Physical output-page position and visible Publication page number are
distinct concepts.

The runtime assembly shall not assign final page numbers before
pagination has established the actual page structure.

---

## Responsibility Separation

The following separation shall be preserved:

    Publication Content
        what the book says

    Theme
        how the book looks

    Publication Assembly
        where content appears and in what logical order

    Layout
        Family Tree geometry and occurrence information

    Publisher
        complete book assembly and pagination coordination

    Production Profile
        physical manufacturing requirements

    Renderer
        final output generation

---

## Constraints

The runtime assembly shall not be persisted.

No geometry shall be stored in Publisher assembly models.

No renderer-specific representation shall become the Publisher domain
model.

The Publication Assembly shall not duplicate persistent authored
content merely to represent repeated use of that content.

The logical Cover shall not encode printer-specific spine, flap, or
imposition geometry.

The exact Python class structure shall remain minimal and shall be
derived from these Version 1 requirements.

---

## Verification

Focused verification shall prove:

- deterministic canonical section sequence;

- optional authored sections are omitted when their content is absent;

- shared authored content may be reused by multiple logical components
  without duplication;

- Front Cover and Back Cover exist as distinct logical components;

- Layout content occupies the `FAMILY_TREE` position;

- persistent authored content remains distinct from generated content;

- preliminary sections do not participate in visible page numbering;

- visible numbering begins with Family Tree Page 1;

- Index numbering continues the Family Tree page-number sequence;

- physical cover production requirements remain outside the logical
  Publication Assembly.---

# 8. Stage 4 — Consume Layout Result

## Objective

Integrate the completed family-tree presentation into Publisher.

Publisher shall request the Layout result through `LayoutService`.

The result already provides:

    HTML family-tree presentation

and:

    PublishedPersonOccurrence(
        person_id,
        destination_id
    )

---

## Responsibilities

Publisher shall:

- obtain the completed Layout HTML;
- obtain published Person occurrences;
- preserve occurrence destinations;
- incorporate Layout HTML into the publication assembly.

Publisher shall not parse the Layout HTML to discover Person semantics.

---

## Verification

Prove:

- Layout HTML is incorporated without modification to geometry;
- Person occurrence records remain available;
- occurrence destination IDs remain unchanged;
- repeated Persons remain represented by multiple destinations.

---

# 9. Stage 5 — Theme Integration

## Objective

Allow Publisher-owned publication elements to use the same current
resolved Theme used elsewhere in Family Book.

Publisher shall obtain Theme information through the existing Project
and ThemeManager architecture.

---

## Publisher-Owned Theme Areas

Current Theme `PUBLICATION_ELEMENTS` properties support:

    Cover
    Text Sections
    Footer
    Page Numbers
    Table of Contents
    Index

Publisher shall use those properties rather than introducing duplicate
presentation configuration.

---

## Verification

Prove:

- Publisher receives resolved Theme properties through the approved path;
- no direct Theme YAML access is introduced;
- no duplicate Theme resolver is introduced;
- Publisher-owned elements use existing Theme property codes.

---
# 10. Stage 6 — Version 1 Book Assembly

**Status: Complete**

Stage 6 implementation and verification completed on 2026-09-08.

## Objective

Construct the initial complete Family Book from the runtime
Publication Assembly established in Stage 3.

Version 1 assembly shall use a deterministic Publisher-controlled
structure consisting of:

    Cover

        Front Cover
        Back Cover

        ↓

    Interior

        Title Page

        ↓

        Dedication
        where authored

        ↓

        Acknowledgements
        where authored

        ↓

        Introduction
        where authored

        ↓

        Explanatory Text
        where authored

        ↓

        Family-Tree Content

        ↓

        Individual Index

Optional authored sections shall be omitted when their corresponding
Publication Content is absent.

Version 1 shall not require arbitrary user-controlled section
reordering.

---

## Cover

The logical Cover shall consist of:

    Front Cover
    Back Cover

The Cover shall remain outside the visible interior page-number
sequence.

The Front Cover may use:

    TITLE
    SUBTITLE

The Back Cover shall exist logically in Version 1.

No persistent Back Cover authored-content role is currently defined by
the approved Publication Content schema.

A future Back Cover content role may be introduced only when its
persistent content requirement is formally established.

The same authored content may be reused elsewhere in the Publication.

For example, `TITLE` and `SUBTITLE` may be used by both the Front Cover
and the internal Title Page without duplicating their persistent
content.

Physical cover construction is outside logical book assembly.

Spine, flaps, wraparound dimensions, bleed, and other binding-specific
requirements shall be determined through Production processing using
the selected Production Profile.

---

## Authored Interior Content

The persistent authored content roles currently supported for Version 1
shall be:

    TITLE
    SUBTITLE
    INTRODUCTION
    ACKNOWLEDGEMENTS
    DEDICATION
    EXPLANATORY_TEXT

Publisher shall interpret these as semantic Publication roles.

The initial mapping shall be:

    TITLE
        -> Front Cover
        -> Title Page

    SUBTITLE
        -> Front Cover
        -> Title Page

    DEDICATION
        -> Dedication section

    ACKNOWLEDGEMENTS
        -> Acknowledgements section

    INTRODUCTION
        -> Introduction section

    EXPLANATORY_TEXT
        -> Explanatory Text section


Publisher shall not invent persistent display-order or placement state
unless a real requirement proves it necessary.

---

## Family-Tree Content

Family-Tree Content shall occupy the required `FAMILY_TREE` section of
the Interior Assembly.

Its geometry and person-occurrence information shall originate from
Layout.

Publisher shall assemble the Layout result into the complete
Publication but shall not recalculate Family Tree geometry.

The first Family Tree page shall carry visible Publication page
number 1.

---

## Individual Index

The Individual Index shall follow all Family Tree pages.

The Index shall be generated from authoritative person-occurrence
information after pagination has established final visible Publication
page numbers.

Index pages shall continue the visible page-number sequence established
by the Family Tree.

For example, if the final Family Tree page is Page 184, the first Index
page shall be Page 185.

---

## Preliminary Interior Pagination

The following sections shall not display Publication page numbers:

    TITLE_PAGE
    DEDICATION
    ACKNOWLEDGEMENTS
    INTRODUCTION
    EXPLANATORY_TEXT

These sections still occupy physical output positions even though they
do not participate in the visible Publication page-number sequence.

Physical output-page position and visible Publication page number shall
therefore remain distinct concepts.

---

## Version 1 Scope

The Version 1 canonical assembly shall not introduce sections without
an established requirement.

In particular, Table of Contents and additional Back Matter are not
part of the currently approved Version 1 assembly.

They may be introduced later when their requirements and generation
rules are explicitly defined.

---

## Verification

Prove deterministic assembly for Publications with:

- all supported authored content;

- only required content;

- missing optional authored content;

- Front Cover and Back Cover;

- reused `TITLE` and `SUBTITLE` content;

- Layout-generated Family Tree content;

- Family Tree visible numbering beginning at Page 1;

- Individual Index following the Family Tree and continuing its page
  numbering;

- preliminary Interior sections without visible page numbers;

- physical cover-production requirements remaining outside logical
  book assembly.

---

# 11. Stage 7 — Individual Index Model

**Status: Complete**

Stage 7 implementation and verification completed on 2026-09-08.

## Objective

Implement the semantic Individual Index independently from physical page
numbers.

The Index shall be generated by Publisher.

---

## Index Source Information

Publisher may require:

- Person publication-facing identity;
- Person display name;
- other approved identifying information;
- Layout occurrence destinations.

The exact identifying fields shall be established from existing Person
information and Index requirements.

---

## Conceptual Entry

An Index entry may conceptually contain:

    PersonIndexEntry

        person_id
        display_name
        destinations

Example:

    P-001385
        name = ...
        destinations =
            destination-A
            destination-B
            destination-C

No physical page number is required in the Index domain model.

---

## Repeated Persons

Multiple Layout occurrences shall be grouped under the same Person
identity.

Conceptually:

    P-001385
        occurrence A
        occurrence B
        occurrence C

becomes one Index entry with multiple destination references.

---

## Verification

Prove:

- every indexed Person is identified by stable Person identity;
- repeated Persons become one Person entry;
- all distinct occurrence destinations are preserved;
- no page-number dependency enters Index generation;
- Publisher does not parse HTML to discover occurrences.

---

# 12. Stage 8 — Table of Contents

**Status: Deferred from Version 1**

Table of Contents is not part of the currently approved Version 1
Publication Assembly. This stage is retained for future implementation
when the requirement is formally approved.

## Objective

Generate publication-level Table-of-Contents information where enabled
and required.

TOC is generated Publisher content.

It shall not be stored as persistent Publication Content.

---

## Responsibilities

Publisher shall determine:

- which publication sections participate;
- section labels;
- section destinations;
- TOC ordering.

Physical page numbers shall be resolved by the renderer where supported.

---

# 13. Stage 9 — Renderer-Facing Publication Representation

## Objective

Transform the Publisher runtime Publication Assembly into a complete
renderable document.

For Version 1 this will likely be HTML/CSS suitable for Prince.

---

## Responsibilities

The representation builder shall combine:

- Publisher-generated document structure;
- authored Publication Content;
- Layout HTML;
- Index;
- Theme-controlled publication styling;
- publication destinations and references;
- applicable production metadata.

---

## Constraints

The representation builder shall not:

- reconstruct family-tree geometry;
- change Layout destinations;
- make Prince-specific concepts part of the Publisher domain model.

The Publisher shall not parse Layout-generated HTML in order to extract
Family Tree presentation content.

Layout shall expose an approved renderer-facing presentation boundary
that allows Publisher to incorporate Layout-owned Family Tree markup
and styling without reconstructing geometry or parsing a complete HTML
document.

### Implementation Status

**Status: COMPLETE**

Stage 9 has been implemented and verified against the real `historical development project`
publication.

The renderer-facing Publication representation now combines:

- Publisher-controlled document structure;
- authored Publication Content;
- Layout-owned Family Tree body HTML;
- Layout-owned Family Tree stylesheet;
- Publisher Theme-controlled styling;
- the Individual Index;
- Layout publication destinations and Publisher references to those
  destinations; and
- the selected installed Production Profile.

The real Publication representation verification confirms:

- 902 Family Tree families;
- 395 Layout chart chunks;
- 4,250 published person occurrences;
- 3,219 Individual Index entries;
- 72 Publisher-selected Theme properties;
- installed Production Profile 1; and
- successful generation of the complete renderer-facing HTML
  representation.

Publisher incorporates Layout presentation through the approved
renderer-facing Layout boundary and does not reconstruct Family Tree
geometry or parse Layout HTML to discover presentation information.

Layout-owned publication destinations are preserved unchanged.

Production Profile information is carried through the Publisher
representation without Publisher interpreting renderer- or
manufacturing-specific properties.

#### Deferred Theme Presentation

Some Theme presentation properties cannot yet produce visible output
because the corresponding authoritative Publication content model does
not yet exist.

In particular, text-section heading properties are retained in the
Theme model, but authored text sections currently provide body content
without authoritative heading content. Publisher therefore does not
invent section headings or human-readable labels.

This does not block Stage 9. The Theme-to-Publisher representation
boundary and stylesheet composition mechanism are implemented and
verified. Additional presentation properties may be activated when
their corresponding authoritative Publication content is introduced.

---

# 14. Stage 10 — Renderer Adapter

## Objective

Introduce the renderer-neutral technical boundary.

Conceptually:

    Publisher
        ↓
    Renderer Adapter
        ↓
    Prince

---

## Initial Prince Responsibilities

A Prince adapter may:

- prepare the render invocation;
- supply input HTML/CSS/resources;
- configure output location;
- invoke Prince;
- capture stdout/stderr;
- capture exit status;
- return a controlled RenderingResult.

---

## Constraints

Prince-specific behaviour shall remain isolated.

The adapter shall not determine publication structure or Index semantics.

---

# 15. Stage 11 — Renderer-Assisted Page References

## Objective

Use renderer-supported destination page resolution for Index and
Table-of-Contents references.

For Prince, target page references shall be investigated and implemented
through the renderer-facing representation.

---

## Intended Flow

    Layout destination
        ↓
    Publisher reference
        ↓
    Prince pagination
        ↓
    rendered page number

Publisher shall not calculate page numbers from Layout geometry.

---

## Multi-Pass Rule

Multi-pass rendering shall not be introduced merely to resolve ordinary
destination page references when the renderer can resolve them directly.

Controlled iterative generation remains permitted for future
requirements that cannot be satisfied in one pass.

---

# 16. Stage 12 — Production Artifact Registration

## Objective

Register deliberately retained generated publication output through the
existing Database Subsystem.

Relevant persistent tables include:

    production_artifact
    production_finding

---

## Responsibilities

Publisher may coordinate registration of retained output including:

- Publication identity;
- artifact purpose;
- output location;
- checksum;
- file size;
- renderer identity/version;
- generation state;
- validation/preflight status;
- findings where applicable.

---

## Constraints

Temporary files shall not automatically become Production Artifacts.

Artifact persistence shall use Operations/Persistence services.

---

# 17. Stage 13 — Production Validation

## Objective

Coordinate technical production validation where required by the selected
Production Profile.

Possible checks may include:

- PDF standard;
- page size;
- bleed;
- fonts;
- images;
- color/output intent;
- preflight requirements.

Publisher coordinates the result.

Publisher shall not duplicate Production Profile rules internally.

---

# 18. Verification Strategy

Every implementation stage shall include focused verification.

The Publisher verification suite shall eventually prove:

## Persistent Inputs

- Publication Configuration retrieval;
- Publication Content retrieval;
- Production Profile retrieval.

## Layout Integration

- Layout HTML incorporated unchanged;
- all PublishedPersonOccurrence records preserved.

## Publication Assembly

- deterministic section order;
- optional sections behave correctly.

## Index

- every relevant Person is represented;
- repeated Persons group correctly;
- all destinations are preserved;
- no geometry dependency exists.

## Renderer Representation

- valid destinations;
- valid references;
- Layout HTML preserved;
- Theme properties correctly represented.

## Rendering

- renderer invocation succeeds;
- output is produced;
- page references resolve.

## Regression

Existing:

- Import;
- Database;
- Theme;
- Layout;
- Layout occurrence-contract

verification shall remain valid.

---

# 19. Commit Strategy

Each completed implementation stage shall normally produce its own
commit.

Large mixed commits shall be avoided.

A typical sequence may resemble:

    Publisher persistence contracts
    Publisher persistence services
    Publisher service foundation
    Publication Assembly model
    Layout integration
    Theme integration
    Index generation
    Publication representation
    Prince adapter
    Production artifact support

Exact commit boundaries shall follow responsibility boundaries rather
than this example mechanically.

---

# 20. Branch Strategy

Publisher development shall continue on:

    fb-8000-publication

Where a change modifies another established subsystem substantially, a
short-lived isolated branch shall be used before integration.

The Layout occurrence-contract work followed this pattern successfully.

Minor Publisher-local implementation shall remain on the Publisher branch
unless risk or subsystem ownership justifies isolation.

---

# 21. Non-Goals

This implementation plan shall not be used to justify:

- redesigning the Layout engine;
- redesigning Theme;
- changing genealogy import;
- introducing a new persistence architecture;
- creating a separate Renderer Subsystem;
- persisting runtime Publisher assembly;
- calculating page numbers inside Layout;
- creating new database entities for temporary state;
- implementing speculative future publication features.

---

# 22. First Implementation Milestone

The first Publisher implementation milestone shall establish:

    persistent Publication input access

before creating the full publication-generation workflow.

The milestone shall:

1. inspect existing Database contracts;
2. identify missing Publisher read capabilities;
3. implement the minimum required Operations requests/results;
4. expose them through the existing Project architecture;
5. verify the real `historical development project` Publication data can be retrieved.

No Publisher book assembly code shall begin until this input boundary is
working and verified.

---

# 23. Implementation Principle

The implementation shall preserve the central Publisher architecture:

    Database stores publication intent.

    Layout produces the family-tree presentation
    and identifies published occurrences.

    Theme controls visual presentation.

    Publisher assembles and generates the book.

    Renderer determines physical pagination
    and produces rendered output.

    Production validation determines whether
    that output satisfies technical requirements.

Publisher shall integrate these responsibilities without absorbing them.

# 24. Implementation Checkpoint and Production Prerequisite

## 24.1 Checkpoint Purpose

This section records the implementation state reached during the first
execution of this plan.

It exists so that Publisher implementation can later resume from the
correct architectural boundary without repeating completed investigation
or introducing responsibilities belonging to another subsystem.

---

## 24.2 Layout Prerequisite — Completed

Publisher required Layout to expose stable identity for each published
Person occurrence.

That prerequisite has been completed through the Layout Person
Occurrence Contract.

Layout now exposes, for every published Person occurrence:

    person_id
    destination_id

The implementation preserves distinct destinations when the same Person
appears multiple times in the family-tree presentation.

The contract has been verified against the complete real historical development
publication.

Verified result:

    Published Occurrences : 4250
    Rendered Person Boxes : 4250
    Unique Destinations   : 4250
    Repeated Persons      : 930

    Occurrence ↔ HTML Map : PASS
    Occurrence Contract   : PASS

The implementation and verification are contained in the Publisher
development history and documented by:

    FB-9000-Layout-Occurrence-Contract-Implementation.md

No additional Layout work is currently required for this Publisher
dependency.

---

## 24.3 Publisher Stage 1 Investigation — Started

Stage 1 investigation of persistent Publisher inputs has begun.

The existing Database Subsystem was inspected.

The established persistence path is:

    Project
        ↓
    Operations
        ↓
    Persistence

Persistence requests are dispatched through the existing
PersistenceRequest contract mechanism.

No separate Publisher persistence layer is required.

The existing schema contains:

    publication
    publication_content
    production_profile
    production_profile_value

The real historical development project currently contains zero rows in each of these
tables.

This state shall not be interpreted as a persistence failure.

These portions of the project lifecycle have not yet been established by
the application.

---

## 24.4 Theme Clarification

Publisher shall not introduce another Theme-loading mechanism.

The existing Theme subsystem already provides the architectural path for
resolved Theme properties.

Publisher shall consume applicable publication presentation properties
through the established Theme boundary.

Production Profile configuration is distinct from Theme configuration.

Theme controls visual presentation.

Production Profile controls technical production requirements.

These concepts shall remain separate.

---

## 24.5 Production Prerequisite Discovered

During Stage 1 investigation, the persistent Publication model exposed an
important prerequisite:

    publication.production_profile_id

is mandatory.

A Publication therefore selects a Production Profile.

However, the Production Profile lifecycle and the corresponding
Production subsystem services have not yet been implemented.

Publisher shall not resolve this dependency by inventing Production
Profile defaults, directly inserting Production Profile rows, or
absorbing Production responsibilities.

Stage 1 Publisher implementation is therefore paused at this boundary.

---

## 24.6 Production Work to Perform Next

Before Publisher implementation resumes, separate Production subsystem
work shall investigate and establish the minimum stable Version 1
Production capability required by Publisher.

That work should determine:

- Production subsystem responsibilities and non-responsibilities;
- Production Profile lifecycle;
- Production Profile definition mechanism;
- Production Profile persistence;
- Production Profile value handling;
- standard/default profile policy;
- printer-specific profile policy;
- profile selection by Publication;
- production validation responsibilities;
- Production Artifact ownership;
- Production Finding ownership;
- renderer relationship;
- Publisher-facing Production contracts.

The Production work shall be performed independently rather than inside
Publisher implementation.

---

## 24.7 Minimum Resume Condition

Publisher does not require the entire future Production subsystem to be
completed before development resumes.

The minimum prerequisite is a stable Version 1 capability through which
Publisher can obtain:

    selected Production Profile
        +
    applicable resolved Production Profile values

through an approved subsystem interface.

The Publication configuration lifecycle must also have a defined
relationship with Production Profile selection.

Once that boundary is stable, Publisher Stage 1 may resume.

---

## 24.8 Publisher Work Remaining

When Publisher implementation resumes, continue from Stage 1 rather than
restarting the Publisher investigation.

The established facts are:

    Layout occurrence contract
        COMPLETE

    Theme integration path
        ESTABLISHED

    Database persistence architecture
        ESTABLISHED

    Publisher persistent schema
        EXISTS

    Production Profile lifecycle
        PENDING PRODUCTION WORK

    Publisher persistence read contracts
        NOT YET IMPLEMENTED

    Publication assembly
        NOT YET IMPLEMENTED

    Individual Index
        NOT YET IMPLEMENTED

    Renderer integration
        NOT YET IMPLEMENTED

    Production Artifact integration
        NOT YET IMPLEMENTED

No Publisher source implementation was required before reaching this
checkpoint.

---

## 24.9 Resume Sequence

After the required Production work is available, Publisher development
shall resume in this order:

    1. Review the completed Production contract.

    2. Resume Stage 1 persistent Publisher input services.

    3. Establish retrieval of the project's Publication.

    4. Establish retrieval of Publication Content.

    5. Consume the selected Production Profile through the
       Production boundary.

    6. Verify the complete Publisher input boundary.

    7. Continue with Stage 2 — Publisher Application Service
       Boundary.

Subsequent stages of this implementation plan remain applicable unless
later approved architecture explicitly supersedes them.

---

## 24.10 Checkpoint Invariant

Publisher implementation is paused because an architectural dependency
has been identified, not because the Publisher architecture has failed.

Completed Publisher prerequisite work shall be preserved.

Production responsibilities shall be implemented in Production.

When the Production boundary is sufficiently stable, Publisher
implementation shall continue from this checkpoint without redesigning
the completed Layout occurrence contract or duplicating Production
capabilities.