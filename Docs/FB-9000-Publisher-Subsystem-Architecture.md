# FB-9000 — Publisher Subsystem Architecture

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of this specification is to define the architecture of the
Family Book Publisher Subsystem.

The Publisher Subsystem is responsible for constructing the complete
Family Book publication from the publication information, publication
content, generated family-tree presentation, and other approved inputs
provided by collaborating Family Book subsystems.

This specification establishes the responsibilities, boundaries,
collaboration model, generation responsibilities, and architectural
constraints of the Publisher Subsystem.

It defines where Publisher responsibility begins and ends and establishes
the separation between publication assembly and the responsibilities of
the Database, Layout, Theme, rendering, and production capabilities of
the Family Book system.

---

## 1.2 Architectural Authority

This specification is the primary architectural authority for the
Publisher Subsystem.

Publisher implementation, components, services, and workflows shall
conform to the responsibilities and boundaries established by this
specification.

Where earlier Family Book specifications describe publication generation,
rendering, or publication assembly in a manner that conflicts with the
current approved Publisher architecture, this specification shall govern
the implementation of the Publisher Subsystem.

Earlier specifications remain valid for responsibilities outside the
Publisher Subsystem unless explicitly superseded by an approved
architectural decision.

---

## 1.3 Version 1 Scope

This specification defines the Publisher architecture required to
generate the Version 1 Family Book.

The architecture shall support the complete publication-generation
workflow while preserving clear separation between:

- persistent publication intent;
- authored publication content;
- generated family-tree layout;
- publication assembly and sequencing;
- visual presentation configuration;
- rendering technology; and
- technical production requirements and validation.

The specification does not prescribe implementation classes, programming
techniques, or renderer-specific mechanisms except where necessary to
establish an architectural boundary.

# 2. Architectural Context

## 2.1 Position within the Family Book Architecture

The Publisher Subsystem is the application subsystem responsible for
transforming the information and generated presentation produced by the
Family Book system into a complete Family Book publication.

Publisher operates after the required genealogy, publication information,
publication content, Theme configuration, and family-tree layout are
available.

Conceptually:

    Genealogy
        │
        ▼
    Database
        │
        ├──────────────┐
        │              │
        ▼              ▼
    Publication       Layout
    Information       Subsystem
    and Content           │
                          │
                          ▼
                   Family-Tree
                   Presentation
                          │
                          │
        Theme ────────────┤
                          │
                          ▼
                  Publisher Subsystem
                          │
                          ▼
                 Complete Family Book
                          │
                          ▼
                     Rendering
                          │
                          ▼
                   Publication Output

The Publisher Subsystem does not replace the responsibilities of the
subsystems that provide these inputs.

Its responsibility is to coordinate and assemble those inputs into the
complete publication.

---

## 2.2 Relationship with the Database Subsystem

The Database Subsystem owns persistent storage and retrieval of Family
Book project information.

Publisher may consume persistent information including:

- Publication configuration;
- Publication Content;
- genealogy information where required for publication-level functions;
- Production Profile selection or other approved production
  configuration.

Publisher shall obtain persistent information through the approved
Database Subsystem services.

Publisher shall not:

- access the project database directly;
- manage database connections;
- implement persistence mechanisms;
- manage the physical database schema; or
- assume ownership of persistent data merely because that data is used
  during publication generation.

The Database Subsystem stores publication intent and configuration.

The Publisher Subsystem interprets that information for the purpose of
publication generation.

---

## 2.3 Relationship with the Layout Subsystem

The Layout Subsystem owns the structural and geometric organization of
family-tree information.

Layout responsibilities include the determination of family-tree
structure, Family Unit placement, relationship routing, chart geometry,
spacing, and other physical arrangement required to produce the approved
family-tree presentation.

The Layout Subsystem produces a completed family-tree presentation for
consumption by Publisher.

For Version 1, the Layout Subsystem may provide this presentation as
generated HTML containing the approved family-tree layout.

Publisher shall treat the approved Layout result as an input.

Publisher shall not independently recalculate or reinterpret:

- Family Unit geometry;
- Person Box placement;
- spouse placement;
- child placement;
- generation placement;
- Family Stream ordering;
- relationship routing;
- chart packing; or
- other family-tree layout decisions owned by Layout.

Publisher may place the completed family-tree presentation within the
larger publication structure, but shall not assume ownership of the
family-tree layout algorithm.

---

## 2.4 Relationship with the Theme Subsystem

The Theme Subsystem owns the approved visual and presentation
configuration of the Family Book.

Theme determines configurable presentation characteristics such as
typography, visual treatment, spacing preferences, decorative treatment,
and other approved Theme properties.

Publisher may consume Theme information when constructing the complete
publication.

Publisher shall not redefine Theme properties or duplicate Theme
responsibility within publication-generation logic.

The Publisher Subsystem determines what publication elements are assembled
and in what publication sequence.

The Theme Subsystem determines how Theme-controlled publication elements
are visually presented.

---

## 2.5 Relationship with Rendering

Rendering is the technical transformation of the completed publication
representation into a requested output format.

Rendering is not defined as an independent Family Book application
subsystem in Version 1.

The Publisher Subsystem shall access rendering through an approved
renderer interface or adapter.

This separation allows the Publisher to request publication rendering
without depending directly upon renderer-specific implementation details.

A rendering engine such as Prince is therefore an implementation
technology used by the publication-generation workflow and is not the
architectural owner of publication structure, sequencing, or content.

Publisher creates and coordinates the Family Book publication.

The rendering capability converts the completed publication
representation into the requested rendered output.

---

## 2.6 Relationship with Production

Production requirements define the technical conditions that a generated
publication must satisfy for its intended output or press workflow.

Such requirements may include PDF standards, bleed, output intent,
printer marks, font requirements, image requirements, preflight
requirements, and other technical production constraints.

Publisher may use an approved Production Profile when requesting or
coordinating generation of publication output.

Publisher shall not confuse technical production requirements with:

- publication content;
- family-tree layout;
- Theme configuration; or
- publication sequencing.

Production validation determines whether generated output satisfies its
required technical production conditions.

Publication assembly determines what constitutes the Family Book.

These responsibilities shall remain distinct.

---

## 2.7 Architectural Principle

The principal architectural relationship is:

    Layout builds the family-tree presentation.

    Publisher builds the Family Book.

    Theme controls approved visual presentation.

    Rendering converts the completed publication representation
    into rendered output.

    Production requirements determine the technical conditions
    that the rendered output must satisfy.

No subsystem or supporting capability shall duplicate responsibilities
owned by another architectural element.

# 3. Publisher Subsystem Boundary

## 3.1 Boundary Definition

The Publisher Subsystem begins when the information and generated
presentation required to construct a Family Book publication are
available from the responsible Family Book subsystems.

The Publisher Subsystem ends when it has assembled the complete
publication and coordinated generation of the requested publication
output through the approved rendering capability.

Publisher owns the transformation from publication intent and prepared
publication inputs into the complete Family Book.

Publisher does not own the creation of authoritative genealogy, the
calculation of family-tree layout, the definition of Theme configuration,
database persistence mechanisms, or renderer implementation.

---

## 3.2 Publisher Inputs

Publisher may consume the following categories of input.

### 3.2.1 Publication Configuration

Publication configuration defines the persistent intent of the Family
Book publication.

It may identify or configure matters such as:

- the Publication being generated;
- publication identity and metadata;
- publication-level options;
- selected Production Profile; and
- other approved persistent Publication properties.

Publication configuration is persistent project information and shall be
obtained through the approved Database Subsystem services.

---

### 3.2.2 Publication Content

Publication Content represents persistent authored or configured content
that belongs to the Publication.

Examples may include content intended for:

- front matter;
- introductory material;
- acknowledgements;
- explanatory material;
- back matter; and
- other authored publication sections supported by the approved
  Publication model.

Publisher owns the incorporation and sequencing of such content within
the complete Family Book.

Publisher does not treat generated family-tree geometry as Publication
Content.

---

### 3.2.3 Family-Tree Presentation

The family-tree presentation is generated by the Layout Subsystem.

It represents the approved structural and geometric presentation of the
genealogy for publication.

For Version 1, this presentation may be supplied as generated HTML.

Publisher shall consume this result without reproducing the Layout
Subsystem's structural or geometric calculations.

The family-tree presentation is generated publication input and is not
persistent authored Publication Content.

---

### 3.2.4 Theme Configuration

Publisher may consume approved Theme configuration required to present
publication elements outside or around the generated family-tree
presentation.

Theme remains the authority for Theme-controlled visual properties.

Publisher shall not create an independent visual-property system.

---

### 3.2.5 Production Configuration

Publisher may consume the selected Production Profile and associated
technical requirements where they are required to coordinate generation
of the requested publication output.

Production configuration defines technical output requirements.

It does not determine publication content or publication sequence.

---

## 3.3 Publisher Processing Boundary

Within its boundary, Publisher is responsible for transforming its
approved inputs into one coherent Family Book publication.

This includes responsibility for:

- establishing the complete publication structure;
- establishing the authoritative publication sequence;
- coordinating authored and generated publication content;
- incorporating the completed family-tree presentation;
- generating publication-level content that belongs to Publisher;
- resolving publication-level relationships and references where
  required;
- constructing the complete publication representation; and
- coordinating rendering of that representation.

Publisher may use internal components to perform these responsibilities.

The internal decomposition of Publisher shall not alter the subsystem
boundary defined by this specification.

---

## 3.4 Publisher Outputs

Publisher may produce two distinct categories of output.

### 3.4.1 Complete Publication Representation

The complete publication representation is the assembled representation
of the Family Book before or during renderer processing.

It contains the publication structure and content required to generate
the requested Family Book output.

It may contain or reference:

- publication metadata;
- ordered publication sections;
- authored Publication Content;
- generated publication-level content;
- the completed family-tree presentation;
- index material;
- front matter;
- back matter;
- Theme-controlled presentation information; and
- other elements required by the approved Publication model.

The exact technical representation is an implementation decision unless
otherwise constrained by an approved renderer interface.

---

### 3.4.2 Rendered Publication Output

Publisher coordinates generation of the requested rendered publication
through the approved renderer interface or adapter.

Version 1 rendered output may include PDF suitable for the applicable
development, review, or production workflow.

The renderer performs the technical rendering operation.

Publisher remains responsible for the publication that is submitted for
rendering.

---

## 3.5 Explicit Boundary Exclusions

The following responsibilities are outside the Publisher Subsystem.

Publisher shall not:

- parse or import GEDCOM;
- establish authoritative genealogy;
- manage project database lifecycle;
- implement database persistence;
- calculate family-tree topology;
- determine Family Stream structure;
- place Family Units;
- position Person Boxes;
- calculate relationship routes;
- perform family-tree chart packing;
- redefine Layout decisions;
- own Theme property definitions;
- duplicate Theme configuration;
- implement renderer-specific layout algorithms within Publisher
  business logic;
- treat a rendering engine as the owner of publication structure;
- define printer-specific technical requirements as publication content;
  or
- persist transient generated layout merely because it participates in
  publication generation.

---

## 3.6 Boundary Invariant

The Publisher boundary shall preserve the following invariant:

    Persistent information expresses publication intent.

    Layout expresses the calculated family-tree presentation.

    Theme expresses approved visual configuration.

    Publisher determines and assembles the complete publication.

    Rendering converts that publication into rendered output.

    Production requirements define the technical conditions that
    rendered output must satisfy.

Generated implementation artifacts shall not be promoted into persistent
business information unless an approved Family Book requirement
explicitly requires their retention.

# 4. Responsibilities and Non-Responsibilities

## 4.1 Responsibility Model

The Publisher Subsystem owns the application responsibilities required
to construct and generate the complete Family Book publication.

Publisher responsibilities shall be concerned with the publication as a
book-level product.

Responsibilities already owned by collaborating subsystems shall not be
duplicated within Publisher.

Every Publisher component introduced during implementation shall trace
to one or more responsibilities defined by this specification.

---

## 4.2 Publication Construction

Publisher is responsible for constructing the complete Family Book
publication from the approved publication inputs.

Publication construction includes:

- establishing the complete book structure;
- identifying the publication elements that participate in the book;
- incorporating authored Publication Content;
- incorporating generated publication content;
- incorporating the completed family-tree presentation;
- coordinating publication-level elements; and
- producing one coherent publication representation.

Publication construction shall not require Publisher to reproduce work
already completed by Layout, Theme, Database, or other collaborating
subsystems.

---

## 4.3 Publication Sequencing

Publisher owns the authoritative sequence of the complete Family Book.

Publisher shall determine the order in which publication sections and
book-level elements appear.

The publication sequence may include, where required by the approved
Publication model:

    front matter
        │
        ▼
    introductory or authored content
        │
        ▼
    family-tree presentation
        │
        ▼
    generated publication-level content
        │
        ▼
    index
        │
        ▼
    back matter

This sequence is conceptual.

The exact sections supported by Version 1 shall be defined by the
approved Publication model and subsequent Publisher design decisions.

Publication sequencing shall not alter the internal genealogical or
geometric ordering established by the Layout Subsystem.

---

## 4.4 Publication Content Coordination

Publisher is responsible for coordinating the different categories of
content that participate in the complete Family Book.

Publisher shall preserve the distinction between:

- authored Publication Content;
- generated family-tree presentation;
- generated Publisher content; and
- publication metadata and configuration.

These categories may participate in one publication but shall not be
treated as equivalent persistent information.

Publisher shall determine where each approved content element belongs
within the publication sequence.

---

## 4.5 Family-Tree Incorporation

Publisher is responsible for incorporating the completed family-tree
presentation produced by the Layout Subsystem into the complete Family
Book.

Publisher may:

- receive the Layout result;
- verify that the required Layout result is available;
- place that result within the publication sequence;
- wrap or integrate it into the complete publication representation; and
- preserve references required by publication-level functions.

Publisher shall not modify the semantic or geometric meaning of the
approved Layout result.

Where Publisher integration requires a change to family-tree geometry,
routing, structure, or Layout-owned ordering, the change shall be
requested from or implemented within the Layout Subsystem rather than
reimplemented by Publisher.

---

## 4.6 Generated Publication-Level Content

Publisher may generate content that exists because a complete book is
being constructed rather than because that content was authored or
stored as genealogy.

Such content may include:

- publication title structures;
- section structures;
- publication navigation elements;
- book-level references;
- indexes;
- generated labels or headings;
- publication metadata presentation; and
- other derived book-level material required by the approved
  Publication model.

Generated publication-level content is derived state.

It shall not automatically become persistent Publication Content merely
because it appears in the generated book.

---

## 4.7 Publication References

Publisher is responsible for publication-level references that depend
upon the assembled book.

Such references may include links or references between generated
publication elements and the family-tree presentation.

Where page numbers or other references depend upon final pagination or
rendering, Publisher shall coordinate their resolution through the
publication-generation and rendering workflow rather than predict them
independently.

Publisher shall not introduce a second family-tree identity system merely
for publication-reference purposes.

Existing approved publication-facing identities shall be used where
appropriate.

---

## 4.8 Rendering Coordination

Publisher is responsible for coordinating rendering of the complete
publication.

This responsibility includes:

- preparing the complete publication representation;
- submitting that representation through the approved renderer
  interface or adapter;
- supplying required rendering or production configuration;
- initiating the rendering operation;
- receiving the rendering result; and
- reporting rendering success or failure to the calling application
  workflow.

Publisher shall remain independent of the internal implementation of the
selected rendering engine.

Renderer-specific integration shall be isolated behind the approved
renderer boundary.

---

## 4.9 Publication Generation

Publisher owns the publication-generation operation as an application
capability.

A publication-generation operation conceptually coordinates:

    publication configuration
            +
    Publication Content
            +
    completed Layout result
            +
    Theme configuration
            +
    applicable production configuration
            │
            ▼
    publication construction
            │
            ▼
    publication sequencing
            │
            ▼
    generated publication-level content
            │
            ▼
    complete publication representation
            │
            ▼
    rendering
            │
            ▼
    rendered publication output

The exact internal workflow shall be defined later without changing the
responsibility ownership established here.

---

## 4.10 Publisher Non-Responsibilities

The Publisher Subsystem is not responsible for the following.

### Genealogy

Publisher shall not:

- parse GEDCOM;
- import genealogy;
- determine authoritative genealogical relationships;
- repair genealogical source information; or
- maintain the working genealogy.

These responsibilities belong to the appropriate genealogy import and
data-management capabilities.

### Persistence

Publisher shall not:

- open or close database connections directly;
- execute SQL directly;
- manage database transactions directly;
- install or migrate database schemas; or
- bypass the approved Database Subsystem services.

### Family-Tree Layout

Publisher shall not:

- discover genealogical branches for Layout purposes;
- determine Publication Root for Layout purposes;
- construct the Family Stream;
- determine descendant traversal order;
- calculate Family Unit dimensions;
- allocate Family Units to Layout rows;
- calculate chart geometry;
- position Person Boxes;
- route relationship lines;
- pack chart regions; or
- independently paginate family-tree geometry.

These responsibilities belong to Layout.

### Theme

Publisher shall not:

- define the Theme property vocabulary;
- determine Theme property semantics;
- maintain Theme definitions;
- duplicate Theme configuration; or
- replace Theme-controlled values with Publisher-specific equivalents.

### Rendering Technology

Publisher business logic shall not:

- depend directly upon Prince-specific commands;
- contain renderer-specific implementation details;
- assume that one rendering engine is permanently required; or
- transfer ownership of publication structure to the renderer.

### Production Requirements

Publisher shall not define technical press requirements that belong to
the selected Production Profile.

Publisher may coordinate their use during publication generation but
shall not reinterpret them as publication content, Theme properties, or
Layout rules.

---

## 4.11 Responsibility Test

A proposed Publisher responsibility should satisfy the following test:

    Does this responsibility exist because Family Book
    must construct, sequence, coordinate, or generate
    the complete publication?

If yes, the responsibility may belong to Publisher.

If the responsibility instead exists because Family Book must:

    store information,
    understand genealogy,
    calculate family-tree geometry,
    define visual configuration,
    perform renderer-specific conversion,
    or define technical press requirements,

then the responsibility belongs outside Publisher unless another
approved architectural decision explicitly assigns it to Publisher.

---

## 4.12 Responsibility Invariant

Publisher shall remain the owner of the complete Family Book as a
publication-level product without becoming the owner of every technical
operation required to produce that product.

Publisher coordinates collaborating capabilities.

It does not absorb their responsibilities.

# 5. Publication Information Model

## 5.1 Purpose

The Publisher Subsystem operates with several different forms of
publication-related information.

These forms shall remain conceptually distinct.

In particular, the persistent `publication` entity shall not be confused
with the complete generated Family Book.

This section establishes the publication information model used by the
Publisher architecture.

---

## 5.2 Publication Configuration

Publication Configuration is the persistent information that identifies
and configures the Family Book publication.

It represents publication intent.

Publication Configuration may contain information such as:

- Publication identity;
- Publication title or other approved metadata;
- publication-level configuration;
- selected Production Profile; and
- other persistent properties defined by the approved database model.

Publication Configuration is stored by the Database Subsystem.

Publisher consumes and interprets this information when generating the
Family Book.

Publication Configuration does not contain the generated representation
of the complete book.

---

## 5.3 Publication Content

Publication Content is persistent authored or configured content
belonging to a Publication.

It represents content intentionally supplied for inclusion in the Family
Book rather than content derived automatically during generation.

Publication Content may support approved book sections such as:

- introductory material;
- acknowledgements;
- explanatory text;
- front matter;
- back matter; and
- other authored sections defined by the Publication model.

Publication Content shall remain independent from:

- generated family-tree geometry;
- generated family-tree HTML;
- generated indexes;
- calculated page numbers;
- renderer output; and
- other transient generation results.

Publisher is responsible for incorporating Publication Content into the
complete publication sequence.

---

## 5.3.1 Distinction from Layout Publication Runtime Content

Persistent Publication Content shall not be confused with publication
objects or content representations created internally by the Layout
Subsystem.

The Layout Subsystem maintains an in-memory Publication Graph used to
transform genealogy into the completed family-tree presentation.

That graph and all content derived from it during Layout processing are
runtime generated state.

They are not instances of the persistent `publication_content` entity
and shall not be persisted as Publication Content.

For architectural purposes:

    Persistent Publication Content
        represents authored book content.

    Layout Publication Graph
        represents transient Layout working state.

    Layout Result
        represents generated family-tree presentation.

The use of the term `Publication` within Layout implementation names
does not transfer Publisher responsibility to the Layout Subsystem and
does not imply persistence.

---

## 5.4 Layout Result

The Layout Result is the generated family-tree presentation supplied by
the Layout Subsystem.

It represents the result of Layout-owned structural and geometric
processing.

For Version 1, the Layout Result may be represented as generated HTML
containing the completed family-tree presentation.

The Layout Result is:

- generated;
- derived from the current genealogy and applicable Layout inputs;
- owned structurally and geometrically by Layout; and
- consumed by Publisher as publication input.

The Layout Result is not:

- authored Publication Content;
- persistent Publication Configuration;
- a replacement for the working genealogy; or
- the complete Family Book.

Publisher incorporates the Layout Result into the book without assuming
ownership of its internal Layout decisions.

---

## 5.5 Generated Publisher Content

Generated Publisher Content is publication-level content created during
construction of the Family Book.

It exists because Publisher is assembling a complete publication.

Examples may include:

- generated section structures;
- publication headings;
- navigation structures;
- indexes;
- book-level references;
- generated labels;
- generated publication metadata presentation; and
- other derived publication-level material.

Generated Publisher Content is normally transient derived state.

Its presence in a generated publication does not by itself justify
persistent storage.

---

## 5.6 Publication Assembly

Publication Assembly is the runtime representation created by Publisher
while constructing the complete Family Book.

It combines or coordinates the approved publication inputs in their
authoritative publication sequence.

Conceptually:

    Publication Configuration
              +
       Publication Content
              +
          Layout Result
              +
    Generated Publisher Content
              +
      Theme information
              +
    applicable Production
        configuration
              │
              ▼
      Publication Assembly

Publication Assembly represents the complete book being prepared for
generation.

It is not the persistent `publication` database entity.

It is not the Layout Result.

It is not renderer output.

Publication Assembly is generated runtime state owned by Publisher.

---

## 5.7 Publication Representation

The Publication Representation is the form of the assembled Family Book
prepared for submission through the renderer boundary.

It contains sufficient structure, content, presentation information, and
references for the selected rendering workflow to generate the requested
output.

The Publication Representation may be produced directly from Publication
Assembly or through additional Publisher processing.

Its exact technical format is an implementation decision.

The architecture shall not require the Publisher domain model to become
identical to a renderer-specific document format.

---

## 5.8 Rendered Publication

A Rendered Publication is output produced by the rendering capability
from the Publication Representation.

Examples may include:

- development PDF;
- review PDF; or
- production-oriented PDF.

A Rendered Publication is a generated artifact.

It shall not be confused with the persistent Publication Configuration
that caused it to be generated.

---

## 5.9 Production Artifact

A Production Artifact is a deliberately retained record or output
associated with an approved production workflow where retention is
required by the Family Book production model.

Not every intermediate Publisher or renderer result becomes a Production
Artifact.

Temporary files, intermediate HTML, transient renderings, calculated
references, and other generation state shall remain transient unless an
approved requirement explicitly requires their retention.

The Production Artifact model therefore represents deliberate retained
production evidence rather than a general archive of Publisher
intermediate state.

---

## 5.10 Publication Information Lifecycle

The publication information lifecycle is conceptually:

    Persistent State
    ─────────────────────────

    Publication Configuration
    Publication Content
    Theme Configuration
    Production Configuration
    Working Genealogy

                │
                ▼

    Derived Layout State
    ─────────────────────────

    Layout Result

                │
                ▼

    Publisher Runtime State
    ─────────────────────────

    Generated Publisher Content
    Publication Assembly
    Publication Representation

                │
                ▼

    Rendering State
    ─────────────────────────

    Rendered Publication

                │
                ▼

    Retained State
    where explicitly required
    ─────────────────────────

    Production Artifact
    Production Findings

Intermediate generated state shall not become persistent merely because
it participates in this lifecycle.

---

## 5.11 Identity Across Publication Processing

Publisher shall preserve approved Family Book identities when information
passes through publication processing.

A Person, Family, Publication, Publication Content item, or other
identified Family Book concept shall not receive an unrelated replacement
identity merely because Publisher creates a runtime representation of it.

Runtime implementation identifiers may be used where technically
necessary, but they shall not replace or redefine approved domain
identity.

This is particularly important for:

- publication references;
- index generation;
- links into family-tree content;
- generated navigation; and
- coordination between Layout and Publisher.

Publisher and Layout shall therefore share sufficient stable identity
information to relate publication-level references to the corresponding
family-tree elements.

---

## 5.12 Persistent and Generated State Rule

The following rule shall govern Publisher information:

    Store intent and approved authored information.

    Generate derived publication state.

    Retain generated production evidence only where
    an approved requirement requires retention.

Publisher shall not introduce new persistence merely to avoid
recalculating information that is correctly classified as generated
state.

Any proposal to persist Publication Assembly, Layout Result, generated
indexes, page placement, renderer representation, or similar derived
state shall require an explicit architectural justification.

---

## 5.13 Terminology Rule

Within Publisher architecture and implementation, the following terms
shall be used distinctly:

    Publication Configuration
        persistent publication intent

    Publication Content
        persistent authored/configured content

    Layout Result
        generated family-tree presentation

    Generated Publisher Content
        derived book-level content

    Publication Assembly
        Publisher's complete runtime book model

    Publication Representation
        renderer-facing representation of the book

    Rendered Publication
        generated rendered output

    Production Artifact
        deliberately retained production evidence

Implementations shall avoid using the single unqualified term
`Publication` where doing so makes it unclear which of these concepts is
intended.

# 6. Publication Structure and Sequencing

## 6.1 Purpose

The Publisher Subsystem is responsible for organizing the complete
Family Book as an ordered publication.

Publication structure defines the book-level elements that participate
in a Publication.

Publication sequencing defines the authoritative order in which those
elements appear.

These responsibilities belong to Publisher because they concern the
Family Book as a complete publication rather than the internal structure
of any individual content source.

---

## 6.2 Publication Structure

A Family Book is composed of one or more publication sections.

A publication section represents a logical book-level unit that
participates in the complete publication sequence.

A section may contain:

- authored Publication Content;
- generated Publisher Content;
- a Layout Result;
- publication metadata presentation; or
- another approved publication-level element.

The exact set of supported Version 1 sections shall be established by
the approved Publisher requirements.

The architecture shall not require every possible section to exist in
every Publication.

---

## 6.3 Section Categories

Publisher shall distinguish between section categories according to the
origin and responsibility of their content.

Conceptually, publication sections may include:

### Authored Sections

Sections whose primary content originates from persistent Publication
Content.

Examples may include introductory, explanatory, acknowledgement, or
other authored material.

### Layout Sections

Sections whose primary content is a completed Layout Result supplied by
the Layout Subsystem.

The family-tree presentation belongs to this category.

### Generated Sections

Sections whose primary content is generated by Publisher as a consequence
of constructing the complete book.

An index is an example of a possible generated section.

### Publication-Control Sections

Sections whose purpose is to present publication-level information or
structures derived from Publication Configuration.

The precise Version 1 section vocabulary shall be defined separately
from this architectural classification.

---

## 6.4 Authoritative Publication Sequence

Publisher owns the authoritative sequence of publication sections.

The sequence determines the reading order of the complete Family Book.

Conceptually:

    Publication
        │
        ├── Section 1
        ├── Section 2
        ├── Section 3
        │      ...
        └── Section N

Each participating section shall occupy a deterministic position in the
publication sequence.

Publisher shall preserve this sequence throughout publication assembly
and generation.

---

## 6.5 Sequence Sources

The publication sequence may be determined from a combination of:

- system-defined publication rules;
- persistent Publication Configuration;
- persistent Publication Content ordering;
- generated-section rules; and
- other approved Publisher configuration.

The source of sequencing authority for each section type shall be
explicit.

Publisher shall not rely upon incidental:

- database row order;
- filesystem order;
- dictionary order;
- renderer processing order; or
- Layout implementation order

to establish the complete book sequence.

---

## 6.6 Authored Content Ordering

Where multiple Publication Content items participate in the same
publication region or section, their ordering shall be deterministic.

Persistent authored ordering shall be represented by approved
Publication Content information where user-controlled ordering is
required.

Publisher shall preserve that approved order during publication
assembly.

Publisher shall not infer authored content order from database identity
unless that identity is explicitly defined as the ordering mechanism.

---

## 6.7 Layout Result Position

Publisher determines where the completed family-tree presentation
participates in the overall Family Book sequence.

Publisher does not determine the internal ordering of the family-tree
presentation.

Therefore:

    Publisher owns:

        position of the family-tree section
        within the complete book

    Layout owns:

        structure and ordering within the
        family-tree presentation

This boundary shall remain explicit.

---

## 6.8 Generated Section Position

Publisher-generated sections shall have deterministic placement within
the complete publication.

Their placement shall be governed by approved Publisher rules rather
than by the point in time at which they happen to be generated.

For example, if an Index is generated after initial publication assembly,
its logical position in the book is determined by the publication
sequence and not by its generation time.

---

## 6.9 Optional Sections

A publication section may be optional where permitted by the approved
Publication model.

The absence of an optional section shall not invalidate the relative
ordering of the remaining sections.

Conceptually:

    A
    B
    C
    D

If B is optional and absent:

    A
    C
    D

Publisher shall not create empty publication sections merely to preserve
a physical position unless required by an approved publication rule.

---

## 6.10 Publication Sequence Independence

Publication sequence shall remain conceptually independent from physical
page numbers.

Publisher may establish:

    Section A
        before
    Section B

without knowing that Section A eventually occupies pages 1 through 8
and Section B begins on page 9.

Logical publication order therefore precedes final pagination.

This distinction allows Publisher to assemble the book before the
rendering process resolves final physical page positions.

---

## 6.11 Publication Sequence and Pagination

Final pagination may depend upon:

- content length;
- Theme-controlled presentation;
- Layout Result dimensions;
- renderer behaviour;
- page dimensions; and
- applicable production requirements.

Publisher shall not predict final page numbers merely from logical
publication sequence.

Where generated content requires final page references, Publisher shall
use an approved generation workflow capable of resolving those references
after sufficient pagination information exists.

The detailed mechanism for resolving such references shall be defined by
the Publisher generation architecture.

---

## 6.12 Publication Structure Model

The Publisher architecture shall support a runtime publication structure
equivalent conceptually to:

    Publication Assembly
        │
        ├── Publication Section
        │       └── Content
        │
        ├── Publication Section
        │       └── Content
        │
        ├── Publication Section
        │       └── Layout Result
        │
        ├── Publication Section
        │       └── Generated Content
        │
        └── ...

This is an architectural model rather than a required implementation
class hierarchy.

Implementation shall remain free to represent the structure differently
provided that the architectural responsibilities and ordering guarantees
are preserved.

---

## 6.13 Section Identity

Publication sections that require references, navigation, indexing, or
generation coordination shall have sufficient stable identity within the
Publication Assembly.

Section identity shall allow Publisher to distinguish logical publication
elements without relying upon physical page numbers.

Runtime section identity does not automatically require persistent
database identity.

Persistent identity shall be introduced only where the persistent
Publication model requires it.

---

## 6.14 Publication Structure Validation

Before rendering, Publisher shall be able to determine whether the
Publication Assembly satisfies the structural requirements necessary for
generation.

Structural validation may include verification that:

- required publication information is available;
- required sections are present;
- section ordering is valid;
- required Layout Results are available;
- required content can be resolved;
- publication references can be represented; and
- required generation configuration is available.

Structural validation is distinct from:

- genealogy validation;
- Layout correctness verification;
- renderer execution;
- PDF technical validation; and
- production preflight.

Publisher validates the structure it owns.

---

## 6.15 Sequencing Invariant

The following rule shall govern publication sequencing:

    Publisher determines the order of the book.

    Content owners determine the internal meaning and structure
    of the content they supply.

Therefore Publisher may determine that:

    authored introduction
        precedes
    family-tree presentation
        precedes
    generated index

without becoming responsible for the internal structure of the authored
content or the internal geometry of the family-tree presentation.

---

## 6.16 Version 1 Section Vocabulary

The precise Version 1 Family Book section vocabulary shall not be inferred
from examples in this specification.

Terms such as:

    front matter
    introduction
    family tree
    index
    back matter

describe expected publication concepts but do not by themselves establish
the complete mandatory Version 1 book structure.

The supported section set, required sections, optional sections, and their
ordering rules shall be established explicitly as Publisher requirements
before implementation is frozen.

# 7. Publisher Generation Workflow

## 7.1 Purpose

The Publisher Subsystem shall provide a controlled workflow for
transforming approved publication inputs into the requested complete
Family Book output.

The workflow coordinates Publisher-owned responsibilities while invoking
services provided by collaborating Family Book subsystems and supporting
technical capabilities.

The workflow shall preserve the architectural boundaries defined by this
specification.

---

## 7.2 Generation Request

Publication generation begins with a request to generate a specific
Publication.

A generation request shall identify sufficient information to determine:

- the Publication to generate;
- the required publication configuration;
- the applicable publication content;
- the required Layout Result;
- the applicable Theme configuration;
- the applicable Production Profile where required; and
- the requested output purpose or form where relevant.

The exact software contract representing a generation request shall be
defined during Publisher component design.

---

## 7.3 Generation Preconditions

Before publication construction begins, Publisher shall verify that the
inputs required for the requested generation operation are available.

Preconditions may include:

- a valid project is open;
- the requested Publication exists;
- required Publication Configuration is available;
- required Publication Content can be obtained;
- the required Layout Result can be produced or obtained;
- required Theme information is available;
- applicable Production Profile information is available; and
- required rendering capability is available.

Publisher shall verify only preconditions relevant to responsibilities it
owns or coordinates.

Publisher shall not duplicate validation already owned by another
subsystem.

---

## 7.4 Input Acquisition

Publisher shall obtain required inputs through approved subsystem
interfaces.

Conceptually:

    Publisher
        │
        ├──► Database
        │       Publication Configuration
        │       Publication Content
        │       other approved persistent information
        │
        ├──► Layout
        │       completed family-tree presentation
        │
        ├──► Theme
        │       approved presentation configuration
        │
        └──► Production Configuration
                applicable technical output requirements

Publisher shall not bypass subsystem boundaries merely to simplify the
generation workflow.

---

## 7.5 Initial Publication Assembly

Publisher shall construct an initial Publication Assembly from the
approved inputs.

The initial assembly establishes:

- the Publication being generated;
- the publication structure;
- the authoritative section sequence;
- authored Publication Content;
- the completed Layout Result;
- Publisher-generated content that can already be determined;
- publication metadata; and
- unresolved publication-level information that requires later
  generation stages.

The initial Publication Assembly represents the logical complete book
even where some derived values have not yet been resolved.

---

## 7.6 Structural Validation

Publisher shall validate the Publication Assembly before submitting it
for rendering.

Structural validation shall verify Publisher-owned requirements such as:

- required sections are present;
- section sequence is valid;
- required content is available;
- the required Layout Result has been incorporated;
- required publication identities and references are available;
- required generation configuration is available; and
- the Publication Assembly can be represented for rendering.

Failure of structural validation shall stop publication generation before
renderer execution where continued processing would not produce a valid
publication.

---

## 7.7 Publication Representation Generation

Publisher shall transform the validated Publication Assembly into a
Publication Representation suitable for the approved renderer boundary.

The Publication Representation may combine:

- Publisher-generated document structure;
- authored content;
- the Layout-generated HTML presentation;
- Theme-controlled presentation information;
- generated publication-level structures;
- renderer-facing metadata; and
- other information required for rendering.

Publisher shall preserve the Layout Result rather than reconstruct its
family-tree geometry during this transformation.

Renderer-specific translation shall remain isolated from Publisher
business responsibilities.

---

## 7.8 Preliminary Rendering

Where publication-level information depends upon physical pagination or
other renderer-resolved information, Publisher may request a preliminary
render.

A preliminary render exists to obtain information that cannot be
determined reliably from logical Publication Assembly alone.

Such information may include:

- resolved page positions;
- page numbers;
- page destinations;
- physical location of indexed content; or
- other renderer-resolved references.

A preliminary render is not required when all information needed for the
requested publication can be resolved without it.

---

## 7.9 Publication Reference Resolution

Where the publication contains references that depend upon renderer-
resolved information, Publisher shall coordinate their resolution after
the required information becomes available.

Conceptually:

    Publication Assembly
            │
            ▼
    Preliminary Representation
            │
            ▼
      Preliminary Render
            │
            ▼
     Resolved Pagination
       or Destinations
            │
            ▼
      Publisher Reference
          Resolution
            │
            ▼
      Updated Publication
          Assembly

Examples may include:

- index page references;
- generated table-of-contents page references;
- cross-references; and
- other book-level references whose final value depends upon pagination.

Publisher owns the semantic relationship represented by such references.

The renderer owns the physical pagination from which final physical
reference values may be obtained.

---

## 7.10 Iterative Generation

Publication generation may require more than one representation or render
when generated content changes the physical pagination upon which that
content depends.

The Publisher architecture shall therefore permit controlled iterative
generation.

Conceptually:

    Assemble
       │
       ▼
    Render
       │
       ▼
    Resolve
       │
       ▼
    Update
       │
       └──────────┐
                  │
             if required
                  │
       ┌──────────┘
       ▼
    Render Again

Iteration shall occur only where required to resolve publication
information correctly.

Publisher shall not assume that repeated rendering is always necessary.

---

## 7.11 Generation Stability

Where iterative generation is required, Publisher shall determine when
the publication has reached a stable generation state.

A stable state exists when information that must agree with the rendered
publication no longer requires another publication-changing update.

Examples may include:

- index page references correspond to the current pagination;
- generated contents references correspond to the current pagination;
- publication-level cross-references are resolved; and
- no remaining Publisher-generated change requires pagination to be
  recalculated.

The detailed stability algorithm shall be defined during Publisher
component design if Version 1 requires iterative generation.

The architecture shall not assume unlimited generation passes.

---

## 7.12 Final Rendering

Once the Publication Assembly contains all information required for the
requested output, Publisher shall request final rendering through the
approved renderer interface or adapter.

The final render shall use:

- the final Publication Representation;
- the applicable Theme-controlled presentation;
- the applicable rendering configuration; and
- the applicable Production Profile requirements where required.

The renderer shall return a rendering result to Publisher.

Publisher shall not interpret renderer success as proof that the output
satisfies all production validation requirements.

---

## 7.13 Production Validation

Where the requested workflow requires technical production validation,
the rendered publication shall be evaluated against the applicable
Production Profile.

Production validation may include:

- PDF standard validation;
- page-dimension validation;
- bleed validation;
- font validation;
- image-resolution validation;
- color/output-intent validation;
- preflight checks; and
- other approved production requirements.

Production validation is distinct from Publisher structural validation.

Publisher determines whether the correct book was assembled.

Production validation determines whether the generated output satisfies
the required technical production conditions.

---

## 7.14 Generation Result

A Publisher generation operation shall return a controlled generation
result.

The result shall communicate sufficient information to determine:

- whether publication generation succeeded;
- whether rendering succeeded;
- whether required production validation succeeded;
- what requested output was generated;
- whether a retained Production Artifact was created;
- relevant generation findings or failures; and
- other information required by the calling application workflow.

The generation result shall not expose unnecessary renderer-specific or
database-specific implementation details.

---

## 7.15 Failure Behaviour

Failure during publication generation shall not corrupt persistent
Publication Configuration, Publication Content, genealogy, Theme
configuration, or other valid project information.

Generated intermediate state shall be disposable unless explicitly
retained by an approved production requirement.

A failed generation attempt shall not automatically become the current
or approved publication output.

Failures shall be reported at the architectural boundary where they can
be understood without leaking unnecessary implementation details.

---

## 7.16 Generation Workflow Summary

The complete Publisher workflow is conceptually:

    Generation Request
            │
            ▼
    Verify Preconditions
            │
            ▼
      Acquire Inputs
            │
            ▼
    Publication Assembly
            │
            ▼
    Structural Validation
            │
            ▼
    Publication Representation
            │
            ▼
       ┌───────────────────┐
       │                   │
       │ References require│
       │ rendered physical │
       │ information?      │
       │                   │
       └─────────┬─────────┘
                 │
          ┌──────┴──────┐
          │             │
         Yes            No
          │             │
          ▼             │
    Preliminary Render  │
          │             │
          ▼             │
    Resolve References  │
          │             │
          ▼             │
    Update Assembly     │
          │             │
          └──────┬──────┘
                 │
                 ▼
          Final Representation
                 │
                 ▼
            Final Render
                 │
                 ▼
       Production Validation
          where required
                 │
                 ▼
          Generation Result

Additional controlled iterations may occur where a resolved publication
change affects pagination and another render is required.

---

## 7.17 Workflow Ownership Rule

Publisher owns orchestration of the publication-generation workflow.

Ownership of the workflow does not transfer ownership of participating
responsibilities.

Therefore:

    Database still owns persistence.

    Layout still owns family-tree layout.

    Theme still owns Theme configuration.

    Renderer still performs technical rendering.

    Production validation still evaluates technical
    production requirements.

Publisher coordinates these capabilities because they participate in
generation of the complete Family Book.

---

## 7.18 Version 1 Rendering Decision

Version 1 shall not introduce a separate Renderer Subsystem.

Publisher shall access rendering through a defined renderer interface or
adapter.

The initial implementation may use Prince as the rendering engine.

Prince shall remain an implementation dependency behind the renderer
boundary and shall not become part of the Publisher domain model.

A future renderer may replace Prince without requiring redesign of
Publisher publication responsibilities.

# 8. Publisher Component Architecture

## 8.1 Purpose

The Publisher Subsystem shall be internally decomposed into components
that implement the responsibilities established by this specification.

Component boundaries shall follow existing Family Book architectural
patterns wherever those patterns already provide the required
responsibility.

Publisher shall not introduce new abstraction layers merely to wrap
existing Project, Operations, Theme, or Layout services.

---

## 8.2 Existing Architectural Pattern

The Publisher Subsystem shall follow the established Family Book
application pattern:

    Application
        │
        ▼
    Application Service
        │
        ▼
    Project
        │
        ├──► Domain or Subsystem Manager
        │
        └──► Operations
                    │
                    ▼
                Persistence

Where another subsystem already provides an approved application service,
Publisher shall use that service rather than access the subsystem's
internal implementation directly.

This pattern is already used by the Layout and Theme implementations and
shall be preserved for Publisher.

---

## 8.3 Publisher Service

The Publisher Service is the application-facing interface of the
Publisher Subsystem.

Its responsibilities include:

- accepting publication-generation requests;
- identifying the Publication to generate;
- coordinating the Publisher generation workflow;
- obtaining required project context;
- requesting required Layout output;
- coordinating publication assembly;
- coordinating rendering;
- and returning a controlled generation result.

The Publisher Service shall shield calling application code from
Publisher internal implementation details.

Conceptually:

    Application
        │
        ▼
    Publisher Service
        │
        ├──► Project
        ├──► Layout Service
        ├──► Publication Assembly
        └──► Rendering

The Publisher Service shall not directly implement persistence,
family-tree layout algorithms, Theme loading, or renderer-specific
technology.

---

## 8.4 Project Collaboration

Publisher shall use the existing Project component as the project-level
access point for persistent project information required during
publication generation.

Publisher may require Project capabilities for information such as:

- Publication Configuration;
- persistent Publication Content;
- selected Production Profile;
- other approved Publisher persistent information;
- and current Theme information.

Project shall continue to use the Database Subsystem through Operations
for persistence access.

Publisher shall not introduce a separate persistence abstraction merely
to duplicate this established path.

Conceptually:

    Publisher Service
            │
            ▼
         Project
            │
            ▼
        Operations
            │
            ▼
       Persistence

Where a cohesive Publisher-specific management responsibility later
justifies a manager component, such a component may be introduced.

A manager shall not be introduced merely to wrap read operations.

---

## 8.5 Theme Collaboration

Publisher shall obtain Theme information through the same established
Theme-loading path already used by the Layout Subsystem.

Conceptually:

    Publisher
        │
        ▼
      Project
        │
        ▼
    Theme Manager
        │
        ▼
     Operations
        │
        ▼
    Persistence

Publisher shall not:

- read Theme definition files directly;
- instantiate Theme loaders for normal publication generation;
- query `theme_property` directly;
- duplicate Theme property resolution;
- or maintain a Publisher-specific Theme model that conflicts with the
  approved Theme Subsystem.

Theme loading and resolution shall remain owned by the Theme Subsystem.

---

## 8.6 Layout Collaboration

Publisher shall obtain the completed family-tree presentation through the
approved Layout application service.

Conceptually:

    Publisher Service
            │
            ▼
       Layout Service
            │
            ▼
        Layout Result

Publisher shall not access Layout internal implementation packages in
order to reproduce or manipulate Layout processing.

In particular, Publisher shall not depend directly upon internal Layout
components responsible for:

- Layout Publication Graph construction;
- family sequencing;
- Family Stream generation;
- geometry analysis;
- Family Unit placement;
- row allocation;
- chart chunk planning;
- relationship routing;
- or HTML presentation internals.

The Layout Service shall expose the completed result required by
Publisher.

---

## 8.7 Layout Runtime Publication Model

The Layout Subsystem may internally use classes and modules named
`Publication`, `Publication Content`, or similar publication-oriented
terms.

These objects form part of the Layout runtime model.

They shall not be interpreted as Publisher components or persistent
Publication entities.

The Publisher Subsystem shall depend upon the approved Layout service
result rather than upon the internal Layout Publication Graph.

This preserves independence between Publisher and Layout implementation.

---

## 8.8 Publication Assembler

The Publication Assembler owns construction of the runtime Publication
Assembly.

Its responsibilities include:

- establishing the complete book structure;
- establishing the authoritative publication sequence;
- incorporating persistent Publication Content;
- incorporating the completed Layout Result;
- incorporating Publisher-generated content;
- associating publication metadata;
- and producing one coherent runtime representation of the Family Book.

The Publication Assembler operates at book level.

It shall not:

- retrieve persistent information directly from the database;
- load Theme definitions;
- calculate family-tree geometry;
- invoke Layout internals;
- or perform renderer-specific execution.

Conceptually:

    Publication Configuration ──┐
                                │
    Publication Content ────────┤
                                │
    Layout Result ──────────────┼──► Publication Assembler
                                │              │
    Generated Content ─────────┤              ▼
                                │      Publication Assembly
    Metadata ──────────────────┘

---

## 8.9 Publication Generator

The Publication Generator owns creation of Publisher-derived book-level
content.

Such content may include, where required by the approved Publisher
requirements:

- indexes;
- publication navigation structures;
- generated headings;
- generated section structures;
- publication-level references;
- table-of-contents information;
- and other derived book-level material.

Generated Publisher Content shall remain runtime derived state unless an
approved requirement explicitly requires persistence.

The Publication Generator shall not calculate or modify family-tree
geometry.

---

## 8.10 Structural Validation

Publisher shall validate the structure it owns before requesting final
generation.

Structural validation may include checking that:

- required publication information exists;
- required sections are present;
- publication ordering is valid;
- the Layout Result is available;
- required Publisher-generated information has been resolved;
- and the Publication Assembly can proceed to rendering.

This responsibility may initially remain within Publisher workflow
coordination.

A separate Structural Validator component shall be introduced only if the
complexity of Publisher validation justifies independent ownership.

---

## 8.11 Publication Representation Builder

The Publication Representation Builder owns transformation of the runtime
Publication Assembly into the representation required by the renderer
boundary.

Its responsibilities include:

- translating publication structure into renderer-facing structure;
- incorporating persistent authored content;
- incorporating completed Layout HTML;
- incorporating Publisher-generated content;
- incorporating approved Theme-controlled presentation information;
- and preparing the complete publication for rendering.

The Representation Builder shall not reconstruct Layout geometry.

The representation it produces is generated runtime state.

---

## 8.12 Renderer Adapter

The Renderer Adapter provides the technical boundary between Publisher
and the selected rendering engine.

Its responsibilities include:

- accepting the Publication Representation;
- preparing renderer-specific invocation;
- invoking the configured renderer;
- supplying approved rendering options;
- receiving renderer output;
- capturing technical success or failure;
- and returning a controlled Rendering Result.

Version 1 may provide a Prince Renderer Adapter.

Prince-specific implementation details shall remain behind this boundary.

The Renderer Adapter shall not determine publication structure,
publication sequence, Publication Content meaning, Layout geometry, or
Theme semantics.

---

## 8.13 Reference Resolution

Publisher owns semantic publication references.

Where a reference depends upon physical pagination, Publisher may use
renderer-provided information to resolve the final physical reference.

Conceptually:

    Approved Family Book Identity
              │
              ▼
       Layout Destination
              │
              ▼
       Renderer Result
              │
              ▼
       Resolved Reference
              │
              ▼
      Publisher Generated Content

Reference-resolution responsibility may initially remain within the
Publication Generator and Publisher workflow.

A separate Reference Resolver shall be introduced only if Version 1
complexity justifies it.

---

## 8.14 Production Validation Collaboration

Production validation remains separate from Publisher publication
assembly.

Where required, Publisher may coordinate validation of the rendered
output against the selected Production Profile.

Publisher shall consume the result of that validation.

It shall not duplicate production-validation rules internally.

---

## 8.15 Publisher Persistence Operations

Publisher shall use the existing Database Subsystem architecture for
persistent publication information.

Where required Publisher persistence services do not yet exist, they
shall be introduced as approved Operations contracts and Persistence
services.

Examples may include services for obtaining:

- Publication Configuration;
- Publication Content;
- Publication Content ordering;
- Production Profile information;
- and other persistent Publisher data required by Version 1.

These services shall follow the existing:

    Project
        │
        ▼
    Operations
        │
        ▼
    Persistence

architecture.

Publisher shall not introduce direct SQL access or a parallel
Publisher-specific persistence layer.

---

## 8.16 Minimum Version 1 Responsibility Owners

The current architecture identifies the following likely Version 1
Publisher responsibility owners:

    Publisher Service
        application-facing publication generation

    Project
        project-level access to persistent Publisher information
        and established subsystem services

    Publication Assembler
        runtime construction of the complete book

    Publication Generator
        generated book-level content

    Publication Representation Builder
        construction of the renderer-facing representation

    Renderer Adapter
        rendering-engine integration

The existing:

    Layout Service
    Theme Manager
    Operations
    Persistence

shall be reused rather than duplicated inside Publisher.

Additional Publisher components shall be introduced only when a distinct
responsibility requires an independent owner.

---

## 8.17 Components Not Currently Justified

The current architecture does not justify introducing the following
components merely as abstraction wrappers:

    Publication Reader
    Publisher Theme Loader
    Publisher Layout Builder
    Publisher Persistence Layer

Their proposed responsibilities are already provided by existing Family
Book architectural mechanisms.

They shall not be introduced unless a future approved requirement creates
a genuinely distinct responsibility.

---

## 8.18 Component Dependency Direction

The current intended dependency direction is:

    Application
        │
        ▼
    Publisher Service
        │
        ├──► Project
        │       │
        │       ├──► Operations
        │       │       │
        │       │       ▼
        │       │   Persistence
        │       │
        │       └──► Theme Manager
        │
        ├──► Layout Service
        │
        ├──► Publication Assembler
        │
        ├──► Publication Generator
        │
        ├──► Publication Representation Builder
        │
        └──► Renderer Adapter

Lower-level Publisher components shall not depend upon the
application-facing Publisher Service.

Publisher shall not bypass an established subsystem service merely to
obtain lower-level implementation access.

---

## 8.19 Component Creation Rule

A new Publisher component shall represent a meaningful responsibility
boundary.

Before introducing a component, the design shall answer:

    What Publisher responsibility does this component own?

    Is that responsibility already owned by an existing
    Family Book component or subsystem?

    What information does the component receive?

    What result does it produce?

    Who is permitted to call it?

    What responsibilities must it explicitly not absorb?

If an existing Family Book service already owns the required
responsibility, Publisher shall reuse that service rather than introduce
a duplicate component.

---

## 8.20 Component Architecture Invariant

The Publisher architecture shall reuse established Family Book
infrastructure and subsystem boundaries.

In particular:

    Project provides project context.

    Operations provides the Database operational boundary.

    Theme Manager provides Theme access.

    Layout Service provides the completed family-tree presentation.

    Publication Assembler builds the book.

    Publication Generator creates derived book-level content.

    Publication Representation Builder makes the book renderable.

    Renderer Adapter invokes the rendering technology.

Publisher shall add only the responsibilities necessary to construct and
generate the complete Family Book.

---

# 9. Subsystem Interfaces and Contracts

## 9.1 Purpose

The Publisher Subsystem collaborates with other Family Book subsystems
and supporting technical capabilities through defined architectural
interfaces.

These interfaces shall preserve subsystem ownership and prevent
implementation details from crossing architectural boundaries.

This section defines the information and responsibilities that cross
Publisher boundaries.

It does not define final Python classes, method signatures, request
dataclasses, or persistence operations.

Those shall be defined during component and implementation design.

---

## 9.2 Application-to-Publisher Interface

The calling application shall access Publisher through the Publisher
Service.

The application may request operations such as:

    generate a Publication

and, where later requirements justify them:

    generate a preview
    generate production output
    inspect generation status or result

The application shall provide sufficient information to identify the
requested Publication and generation purpose.

The application shall not be required to:

- acquire Publication Content itself;
- call Layout directly on behalf of Publisher;
- assemble publication sections;
- invoke the renderer;
- resolve publication references; or
- coordinate Publisher internal workflow.

These responsibilities remain behind the Publisher Service boundary.

Conceptually:

    Application
        │
        │ Generation Request
        ▼
    Publisher Service
        │
        │ Generation Result
        ▼
    Application

---

## 9.3 Publisher-to-Database Interface

Publisher requires persistent information from the Database Subsystem.

The approved Database interface shall provide Publisher with access to
persistent information required for publication generation.

This may include:

- Publication Configuration;
- Publication Content;
- publication metadata;
- Publication Content ordering;
- selected Production Profile identity;
- production configuration where appropriate; and
- other approved persistent publication information.

Publisher shall request information in terms meaningful to Publisher.

It shall not depend upon:

- SQL statements;
- SQLite-specific behaviour;
- table traversal logic;
- connection objects;
- cursors; or
- database transaction implementation.

Conceptually:

    Publisher
        │
        │ Publication Information Request
        ▼
    Database Services
        │
        │ Publication Information Result
        ▼
    Publisher

The Database Subsystem remains responsible for persistence mechanics.

---

## 9.4 Publisher-to-Layout Interface

Publisher requires a completed family-tree presentation from the Layout
Subsystem.

The Layout interface shall allow Publisher to request or obtain the
approved Layout Result for the Publication being generated.

The request shall provide sufficient information for Layout to identify
the required publication context.

The result shall provide:

- the completed family-tree presentation;
- sufficient identity information for publication-level references;
- sufficient metadata to identify the Layout Result; and
- failure information where Layout generation cannot complete.

For Version 1, the completed family-tree presentation may be supplied as
HTML.

Publisher shall not require Layout to expose:

- internal geometry-analysis objects;
- Family Row allocation internals;
- Chart Chunk planning internals;
- routing algorithms;
- temporary placement calculations; or
- other Layout implementation state

unless an approved cross-subsystem contract explicitly requires such
information.

Conceptually:

    Publisher
        │
        │ Layout Request
        ▼
    Layout Service
        │
        │ Layout Result
        ▼
    Publisher

The Layout Result is a publication input.

It is not the complete Family Book.

---

## 9.5 Layout Identity Contract

Publisher-level functions may need to refer to Persons, Families,
sections, or other elements represented within the Layout Result.

Layout shall therefore preserve sufficient approved Family Book identity
within its generated presentation to support publication-level
references.

For example, where Publisher generates an index for Persons, Publisher
must be able to associate:

    Person identity

with:

    corresponding destination in
    the Layout Result

without understanding the coordinates or geometry of that Person's
presentation.

Conceptually:

    Person Publication Identity
              │
              ▼
       Layout Destination
              │
              ▼
      Renderer Destination
              │
              ▼
        Physical Reference

The precise technical representation of this identity bridge shall be
defined during interface design.

Identity shall be explicit and deterministic.

Publisher shall not attempt to infer identity from visible text,
coordinates, DOM position, or other incidental presentation details.

---

## 9.5.1 Layout Occurrence Contract

The Layout Result shall provide sufficient information for Publisher to
identify each published occurrence of an individual within the completed
family-tree presentation.

This requirement exists because an individual may legitimately appear
more than once within the generated family-tree content.

The occurrence contract shall remain independent from final publication
pagination.

---

### Person Identity and Occurrence Identity

The stable publication-facing Person identity identifies the underlying
individual.

For example:

    P-001385

identifies the Person regardless of how many times that Person appears
within the family-tree presentation.

A Person occurrence identifies one particular rendered appearance of
that Person.

Therefore:

    Person Identity
        identifies WHO the individual is.

    Occurrence Identity
        identifies WHICH rendered appearance
        of that individual is being referenced.

These identities shall not be confused.

---

### Stable Layout Destinations

Each published Person occurrence required for publication navigation
shall have a unique stable destination within the Layout Result.

Conceptually:

    Person P-001385
        │
        ├── occurrence 1
        │       destination A
        │
        ├── occurrence 2
        │       destination B
        │
        └── occurrence 3
                destination C

For an HTML Layout Result, a destination may be represented by a unique
HTML element identifier.

Conceptually:

    id="person-P-001385-occ-001"

The exact destination naming convention shall be defined by the Layout
output contract.

Destination identity shall be deterministic and unique within the
generated Layout Result.

---

### Published Person Occurrence Identity

For the Layout Result consumed by Publisher, a published Person
occurrence is defined as the participation of one Person in one emitted
Family Unit in one role.

The published occurrence identity is therefore determined by:

    Person Identity
    Family Identity
    Family Role

Conceptually:

    (person_id, family_id, role)

For example:

    P-001385
    F-000784
    FATHER

identifies one published occurrence of Person P-001385 as the father in
Family F-000784.

This identity differs from structural occurrences used internally during
Layout traversal.

Structural traversal may encounter the same Family or Person more than
once while constructing generations and descendant relationships.

The final Family Stream, however, emits each Family once. Consequently,
the final Layout Result contains one published Family Unit for each
emitted Family.

Within an emitted Family Unit, each participating Person occupies one
defined family role.

The combination:

    (person_id, family_id, role)

therefore uniquely identifies a published Person Box occurrence within
the Version 1 Layout Result.

Generation number, physical coordinates, chunk position, row position,
and renderer order shall not form part of published occurrence identity.

---

### Deterministic Destination Identity

Layout shall derive the destination associated with a published Person
occurrence deterministically from its published occurrence identity.

Conceptually, a destination may take the form:

    person-P-001385-family-F-000784-father

The exact encoding and normalization rules shall be defined by the
Layout output implementation.

The destination shall:

- be unique within the Layout Result;
- remain associated with exactly one published Person occurrence;
- be suitable for use as an HTML destination identifier;
- be independent of physical coordinates;
- be independent of renderer pagination; and
- not depend upon incidental HTML rendering order.

Publisher shall treat the destination as an opaque identifier.

Publisher shall not reconstruct the destination from Person, Family, or
role information.

---

### Publisher-Facing Occurrence Record

The Layout Result shall expose published Person occurrences through a
minimal structured runtime contract.

Conceptually:

    PublishedPersonOccurrence

        person_id
        destination_id

For example:

    person_id:
        P-001385

    destination_id:
        person-P-001385-family-F-000784-father

The Publisher-facing contract need not expose Family identity, role,
generation, coordinates, chunk placement, or other Layout implementation
information unless a future approved Publisher requirement requires that
information.

Layout may retain richer internal information while constructing the
published occurrence.

For every PublishedPersonOccurrence returned by Layout:

    destination_id

shall identify exactly one corresponding Person Box in the returned
family-tree presentation, and that Person Box shall represent:

    person_id

The structured occurrence information and the HTML destination therefore
form two representations of the same published occurrence.

This information is runtime Layout output and shall not be persisted as
genealogy data or persistent Publication Content.

---

### Existing Person Identity

The existing Layout HTML representation may continue to expose the
publication-facing Person identity separately from the occurrence
destination.

Conceptually:

    data-person-id="P-001385"

and:

    id="person-P-001385-occ-001"

represent different information.

The first identifies the underlying Person.

The second identifies a particular published occurrence.

Publisher shall preserve this distinction.

---

### Structured Occurrence Information

Publisher shall not be required to parse Layout HTML in order to discover
which individuals or occurrences participate in the family-tree
presentation.

The Layout Result shall therefore provide structured runtime information
sufficient to associate Person identities with their published
destinations.

Conceptually:

    Layout Result
        │
        ├── completed family-tree HTML
        │
        └── Person Occurrences
                │
                ├── Person Identity
                ├── Occurrence Identity
                └── Destination Identity

The exact runtime classes and data structures implementing this contract
shall be defined during Layout interface design.

This information is generated runtime state and shall not become
persistent genealogy or Publication Content.

---

### Layout Responsibility

Layout owns identification of the Person occurrences created by the
family-tree presentation it generates.

Layout therefore owns the relationship:

    Person
        ↓
    Layout Occurrence
        ↓
    Layout Destination

Layout shall expose that relationship as part of its approved result.

Layout does not own the final physical publication page on which an
occurrence appears.

---

### Publisher Responsibility

Publisher owns the complete book into which the Layout Result is
incorporated.

Publisher therefore owns the publication context in which Layout
destinations acquire physical page positions.

Publisher may use the occurrence information supplied by Layout for:

- Individual Index generation;
- publication navigation;
- cross-references;
- destination-to-page resolution; and
- other approved publication-level functions.

Publisher shall not infer occurrence identity from:

- visible Person names;
- coordinates;
- DOM ordering;
- Family Unit position;
- renderer page position; or
- other incidental presentation information.

---

### Pagination Boundary

The Layout occurrence contract shall contain no final publication page
number.

For example:

    PersonOccurrence

        person_publication_id = P-001385

        destination_id =
            person-P-001385-occ-001

is valid Layout output.

A value such as:

        page_number = 27

is not Layout output.

Final physical page numbers depend upon the complete assembled Family
Book and therefore belong to Publisher publication generation.

---

### Complete-Book Pagination

The physical page occupied by a Layout occurrence may depend upon
Publisher-owned material appearing before or around the Layout Result.

Such material may include:

- Cover;
- Dedication;
- Introduction;
- Explanatory Text;
- Table of Contents;
- other authored sections;
- generated publication sections; and
- other approved book-level material.

Therefore the same Layout Result may begin on a different physical page
when incorporated into different complete publication assemblies.

Layout shall not predict or assign final publication page numbers.

---

### Destination Resolution

Publisher shall associate Layout destinations with final physical pages
through the approved publication rendering and pagination workflow.

Conceptually:

    Layout

    P-001385
        │
        ├── destination A
        ├── destination B
        └── destination C

                │
                ▼

    Publisher

    Complete Publication Assembly

                │
                ▼

    Rendering / Pagination

        destination A → page 24
        destination B → page 67
        destination C → page 103

                │
                ▼

    Publisher

    Individual Index

        P-001385
        pages 24, 67, 103

The mechanism by which destination-to-page relationships are resolved
shall remain behind the approved Publisher/rendering boundary.

---

### Renderer-Assisted Page References

Version 1 shall use renderer-assisted target page references where the
configured renderer provides the required capability.

The initial Prince renderer supports generated page references to HTML
destinations. Publisher may therefore construct publication navigation
using stable destination references without calculating physical page
numbers itself.

For example, Layout may provide a Person occurrence destination:

    person-P-001385-occ-001

Publisher may construct an Index reference to:

    #person-P-001385-occ-001

During rendering, Prince resolves that destination against the physical
pagination of the complete assembled publication and generates the
corresponding page reference.

Conceptually:

    Layout

    Person P-001385
        │
        ▼
    person-P-001385-occ-001

                │
                ▼

    Publisher

    Index Entry
        │
        └──► #person-P-001385-occ-001

                │
                ▼

    Prince

    Complete-Book Pagination
        │
        ▼
    Target Page Resolution
        │
        ▼
    Printed Page Reference

This allows the physical page reference to be determined only after the
complete Family Book has been assembled, while preserving the
architectural rule that Layout does not own final publication
pagination.

Publisher owns:

- construction of the Index;
- association of Index entries with Layout destinations;
- publication structure;
- page-numbering policy; and
- use of page references within the complete book.

Layout owns:

- Person occurrence identity;
- occurrence destinations; and
- the completed family-tree presentation.

The renderer performs:

- physical pagination; and
- technical resolution of destination page references.

For the initial Prince implementation, Publisher-generated Index and
Table-of-Contents references shall use stable publication destinations
and renderer-resolved target page references where practical.

Multi-pass rendering shall not be required solely for ordinary
destination page references when the configured renderer can resolve
those references during rendering.

The Publisher architecture shall nevertheless retain the ability to use
controlled iterative generation if a future publication requirement
cannot be satisfied by renderer-assisted target references.

Publisher shall not make Prince-specific target-counter syntax part of
its publication domain model.

Prince-specific implementation details shall remain behind the approved
renderer and publication-representation boundaries.

---

### Occurrence Contract Invariant

The Layout-to-Publisher boundary shall preserve the following ownership:

    Layout owns:

        Person identity within Layout output;
        occurrence identity;
        occurrence destination;
        completed family-tree presentation.

    Publisher owns:

        complete publication assembly;
        publication pagination;
        publication page numbering;
        Individual Index construction;
        destination-to-page use;
        book-level navigation.

    Renderer owns:

        technical calculation of physical
        pagination during rendering.

The fundamental rule is:

    Layout identifies the occurrence.

    Publisher determines how that occurrence
    participates in the complete publication.

    Rendering determines where that occurrence
    physically falls during pagination.

---

## 9.6 Publisher-to-Theme Interface

Publisher shall obtain Theme information through the established Theme
access mechanism already used by the Family Book application.

Publisher shall not introduce an independent Theme-loading or
Theme-resolution path.

The established collaboration is conceptually:

    Publisher
        │
        ▼
      Project
        │
        ▼
    Theme Manager
        │
        ▼
     Operations
        │
        ▼
    Persistence

Publisher may request the current resolved Theme information required to
construct Publisher-owned publication elements.

Such elements may include:

- publication-level headings;
- persistent authored Publication Content;
- generated indexes;
- navigation structures;
- front or back matter; and
- other Publisher-owned presentation elements.

Theme Manager remains responsible for obtaining and resolving Theme
properties through the approved Theme architecture.

Publisher shall not:

- read Theme definition files directly;
- instantiate Theme Loader as part of normal publication generation;
- query `theme_property` directly;
- duplicate Theme property mapping or resolution;
- maintain a separate Publisher Theme configuration; or
- reinterpret Theme property semantics.

The same resolved Theme configuration used by Layout and Publisher shall
originate from the approved Theme architecture.

This ensures that the complete Family Book is generated from one
consistent current Theme configuration.

Theme remains the authority for Theme-controlled values.

Publisher determines where Publisher-owned elements participate in the
book and uses the approved Theme information to present those elements.

---

## 9.7 Publisher-to-Production-Configuration Interface

Where generation requires technical production configuration, Publisher
shall obtain the applicable Production Profile through an approved
application or Database service.

The information provided may include requirements necessary to configure
rendering or subsequent production validation.

Publisher shall consume these requirements without redefining their
meaning.

Conceptually:

    Publisher
        │
        │ Production Profile Request
        ▼
    Approved Production Configuration Service
        │
        │ Production Requirements
        ▼
    Publisher

The final ownership and service boundary for Production Profile
management shall be established by the applicable production
architecture.

Publisher shall not introduce an alternative Production Profile model.

---

## 9.8 Publisher-to-Renderer Interface

Publisher shall access rendering through a renderer-neutral interface.

The renderer interface shall accept sufficient information to render the
complete Publication Representation.

Conceptually, the request may contain:

- the Publication Representation;
- required renderer configuration;
- required output information;
- applicable production options; and
- other approved rendering inputs.

The renderer interface shall return a controlled Rendering Result.

The result may contain:

- rendering success or failure;
- generated output location or identity;
- renderer diagnostics;
- pagination or destination information where requested and available;
- and other approved rendering information.

Conceptually:

    Publisher
        │
        │ Rendering Request
        ▼
    Renderer Adapter
        │
        ▼
    Rendering Engine
        │
        ▼
    Renderer Adapter
        │
        │ Rendering Result
        ▼
    Publisher

Publisher business logic shall remain independent from renderer-specific
command syntax and execution mechanisms.

---

## 9.9 Prince Adapter Contract

Version 1 may use Prince as the rendering engine.

A Prince-specific adapter shall translate the renderer-neutral request
into the technical invocation required by Prince.

The Prince adapter may own responsibilities such as:

- preparing Prince invocation;
- supplying input documents;
- supplying required style or resource information;
- configuring approved Prince options;
- selecting the requested output location;
- invoking the Prince process;
- capturing process output;
- interpreting technical success or failure; and
- returning a renderer-neutral Rendering Result.

The Prince adapter shall not determine:

- what sections belong in the Family Book;
- publication sequence;
- meaning of Publication Content;
- index semantics;
- family-tree geometry; or
- Theme property semantics.

Those responsibilities remain outside the adapter.

---

## 9.10 Renderer Pagination Contract

Where Publisher-generated references depend upon physical pagination,
the renderer boundary shall provide a controlled mechanism for obtaining
the required physical information.

The mechanism may provide information such as:

    destination identity
        →
    resolved page number

or an equivalent renderer-neutral relationship.

Publisher shall use this information to resolve semantic publication
references.

The contract shall not require Publisher to parse renderer-specific
internal output unless such parsing is isolated within the Renderer
Adapter.

Conceptually:

    Renderer-specific information
              │
              ▼
        Renderer Adapter
              │
              ▼
    Renderer-neutral pagination
          information
              │
              ▼
           Publisher

This preserves renderer replaceability.

---

## 9.11 Publisher-to-Production-Validation Interface

Where production validation is required, the rendered publication may be
submitted to an approved production-validation capability.

The validation request shall identify:

- the rendered output;
- the applicable Production Profile; and
- other information required by the approved production workflow.

The result may identify:

- validation success or failure;
- findings;
- warnings;
- errors;
- technical measurements; and
- approval status where applicable.

Publisher may coordinate this operation as part of publication
generation.

Publisher shall not contain duplicated copies of production-validation
rules.

---

## 9.12 Production Artifact Interface

Where an approved generation workflow requires retention of a Production
Artifact, Publisher shall request persistence through the approved
Database services.

Publisher may provide information such as:

- Publication identity;
- generation purpose;
- artifact type;
- artifact location or controlled reference;
- generation date/time;
- validation result;
- production findings; and
- other information required by the approved Production Artifact model.

Publisher shall not persist Production Artifacts by directly modifying
database tables.

Temporary generation files shall not automatically be registered as
Production Artifacts.

Retention shall be deliberate.

---

## 9.13 Error Contract

Subsystem interfaces used by Publisher shall communicate failures through
controlled results or approved Family Book exceptions.

Publisher shall distinguish, where useful to the calling workflow,
between failures originating from:

- publication configuration;
- publication assembly;
- Layout generation;
- Theme resolution;
- rendering;
- production validation; and
- persistence.

Publisher shall not expose unnecessary implementation details merely
because a lower-level capability failed.

For example, a renderer process failure may be reported as a controlled
rendering failure while technical diagnostics remain available for
development or operational investigation.

---

## 9.14 Interface Data Ownership

Information crossing a subsystem boundary does not transfer architectural
ownership of the underlying responsibility.

Therefore:

    Database information consumed by Publisher
        remains persistent information owned by
        the Database architecture.

    Layout Result consumed by Publisher
        remains a Layout-produced result.

    Theme information consumed by Publisher
        remains Theme-controlled information.

    Production requirements consumed by Publisher
        remain Production Profile information.

    Rendering Result consumed by Publisher
        remains the result of rendering.

Publisher owns how these approved inputs participate in construction of
the complete Family Book.

---

## 9.15 Interface Stability

Publisher interfaces shall expose the minimum information required for
cross-subsystem collaboration.

Interfaces shall avoid exposing internal implementation structures where
a smaller stable contract is sufficient.

In particular:

- Publisher shall not depend upon Layout internal classes;
- Layout shall not depend upon Publisher internal classes;
- Publisher shall not depend upon SQLite structures;
- Publisher shall not depend upon Theme-loader internals;
- application routes shall not depend upon Publisher internal
  components; and
- Publisher domain processing shall not depend upon Prince-specific
  structures.

Stable interfaces shall permit each subsystem to evolve internally
without unnecessary changes to collaborating subsystems.

---

## 9.16 Contract Evolution

The exact software contracts implementing these architectural interfaces
shall be defined only after the required information exchanged across
each boundary is understood.

Implementation contracts may include:

- request objects;
- result objects;
- immutable runtime models;
- application services; and
- controlled exceptions.

Such contracts shall derive from the architectural interfaces defined in
this section.

The architecture shall not be changed merely to accommodate an
implementation convenience.

---

## 9.17 Interface Invariant

The Publisher collaboration model shall obey the following rule:

    Ask another subsystem for the result of
    the responsibility it owns.

    Do not reproduce that responsibility
    inside Publisher.

Therefore Publisher asks:

    Database for persistent information.

    Layout for the completed family-tree presentation.

    Theme for resolved Theme information.

    Renderer for rendered output and required
    physical rendering information.

    Production validation for technical
    validation results.

Publisher then uses those results to fulfil the responsibility that it
alone owns:

    constructing and generating the
    complete Family Book publication.

# 10. Version 1 Publication Structure

## 10.1 Purpose

This section defines the publication elements currently established for
the Version 1 Family Book.

It consolidates the valid publication requirements identified from the
existing Family Book specifications with the current Database, Layout,
and Theme architectures.

Where older publication specifications assign family-tree geometry or
chart composition responsibilities to Publisher, those responsibilities
are superseded by the current Layout Subsystem architecture.

---

## 10.2 Content Categories

The Version 1 Family Book shall distinguish three principal categories of
publication content:

    Persistent Authored Content

    Layout-Generated Family-Tree Content

    Publisher-Generated Content

These categories may participate in the same completed Family Book but
have different architectural ownership and lifecycle.

They shall remain distinct throughout publication generation.

---

## 10.3 Persistent Authored Content

Persistent Authored Content is Publication Content intentionally stored
for inclusion in the Family Book.

The current persistent Publication model supports the following authored
content types:

    TITLE

    SUBTITLE

    INTRODUCTION

    ACKNOWLEDGEMENTS

    DEDICATION

    EXPLANATORY_TEXT

These content types represent semantic publication roles rather than
arbitrary ordered book fragments.

Publisher shall obtain them through the approved Project and Database
Subsystem architecture.

Their physical position within the Family Book shall be determined by
Publisher publication rules.

Their visual presentation shall use the applicable resolved Theme
properties.

The absence of an optional authored content item shall not require
Publisher to generate an empty section.

---

## 10.4 Cover

Publisher shall construct the Cover as a publication-level element.

The Cover may incorporate persistent Publication Content including:

    TITLE
    SUBTITLE

and other approved publication information where required.

Publisher owns:

- construction of the Cover;
- association of the appropriate publication information with it; and
- placement of the Cover within the complete publication sequence.

Theme owns configurable Cover presentation through the approved
`PUBLICATION_ELEMENTS` Theme properties.

Publisher shall not introduce a separate Cover styling model.

---

## 10.5 Authored Text Sections

Persistent authored material may participate in book-level text sections.

Current authored content types that may participate in such sections
include:

    INTRODUCTION
    ACKNOWLEDGEMENTS
    DEDICATION
    EXPLANATORY_TEXT

Publisher owns:

- recognition of the semantic content type;
- creation of the corresponding publication section where required;
- placement of that section within the publication sequence; and
- incorporation of its authored content.

Theme owns the configurable visual presentation of Publisher text
sections through the applicable `PUBLICATION_ELEMENTS` Theme properties.

---

## 10.6 Family-Tree Content

The family-tree content of the Family Book shall be supplied by the
Layout Subsystem as the completed Layout Result.

For Version 1, this result may be supplied as generated HTML.

Publisher owns:

- requesting or obtaining the required Layout Result;
- incorporating it into the complete Family Book; and
- positioning the family-tree content within the book-level publication
  sequence.

Layout owns:

- genealogy traversal for Layout purposes;
- Family Stream ordering;
- Family Unit placement;
- Person Box placement;
- generation placement;
- chart geometry;
- relationship routing;
- chart packing;
- RTL family-tree presentation; and
- generation of the completed family-tree presentation.

Publisher shall preserve the Layout Result.

Publisher shall not independently reorder, reposition, reroute, or
reconstruct family-tree content.

---

## 10.7 Table of Contents

Where enabled and required by the approved Version 1 publication rules,
the Table of Contents shall be generated by Publisher.

The Table of Contents is generated publication content.

It is not persistent Publication Content.

Publisher owns:

- determining which publication-level sections participate;
- determining their logical order;
- generating Table-of-Contents entries;
- associating entries with publication destinations; and
- resolving physical page references where required.

Theme owns configurable Table-of-Contents presentation through the
approved `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS` properties.

The presence of Table-of-Contents Theme properties does not imply that
Table-of-Contents content shall be persisted.

---

## 10.8 Individual Index

The Individual Index is a Publisher-generated publication element.

Its purpose is to provide navigation from an individual identity to the
location or locations where that individual appears within the
family-tree publication.

Publisher shall generate the Individual Index from approved Family Book
identity and Layout occurrence information.

An Index entry may include:

- individual display name;
- stable publication-facing Person identity;
- one or more resolved page references; and
- other approved identifying information where required.

The exact Version 1 Index entry model shall be defined during Publisher
design.

---

## 10.9 Multiple Individual Occurrences

An individual may appear more than once within the generated family-tree
presentation.

The Individual Index shall support multiple references for the same
individual where multiple published occurrences require navigation.

Publisher shall not create a different Person identity for each
occurrence.

Conceptually:

    Person
      P-001385
          │
          ├──► occurrence
          │       page 24
          │
          ├──► occurrence
          │       page 67
          │
          └──► occurrence
                  page 103

results conceptually in an Index relationship equivalent to:

    Person Name
    P-001385
    24, 67, 103

The exact printed representation is Theme-controlled.

---

## 10.10 Index Identity

Index generation shall use stable approved Family Book identity.

The publication-facing Person identity already associated with genealogy
records shall be preserved through Layout sufficiently to allow Publisher
to associate an Index entry with the corresponding Layout occurrence or
occurrences.

Publisher shall not infer Person identity from:

- display name;
- visible HTML text;
- physical coordinates;
- DOM order; or
- page position.

This identity relationship shall be explicit.

---

## 10.11 Index Page References

Final Index page references depend upon physical pagination.

Publisher shall therefore not predict page references from family-tree
order or Layout geometry.

Where final physical page numbers are required, Publisher shall obtain
the necessary resolved destination information through the approved
rendering workflow.

Conceptually:

    Person Identity
          │
          ▼
    Layout Occurrence
          │
          ▼
    Rendered Destination
          │
          ▼
    Physical Page
          │
          ▼
    Index Reference

Where generation of the Index changes pagination, Publisher may perform
the controlled iterative generation process defined by this
specification.

---

## 10.12 Index Presentation

Theme owns configurable presentation of the Individual Index through the
approved `PUBLICATION_ELEMENTS.INDEX` Theme properties.

These properties may control matters such as:

- Index visibility;
- heading presentation;
- entry typography;
- publication-number presentation;
- page-number presentation;
- leader dots;
- column count; and
- entry spacing.

Publisher owns the Index information.

Theme owns how that information is presented.

Publisher shall not introduce duplicate Index styling configuration.

---

## 10.13 Page Numbers

Physical page numbers are generated publication information.

Publisher owns their semantic participation in the complete Family Book.

Final physical pagination is resolved through rendering.

Theme owns configurable page-number presentation through the approved
`PUBLICATION_ELEMENTS.PAGE_NUMBERS` properties.

Publisher shall not create a separate page-number styling model.

---

## 10.14 Footer

Where the Version 1 Family Book uses a publication footer, Publisher
shall incorporate the footer as part of the complete publication
representation.

Theme owns configurable Footer presentation through the approved
`PUBLICATION_ELEMENTS.FOOTER` properties.

The precise semantic content of the Version 1 Footer shall be established
by Publisher requirements.

Theme visibility configuration shall be respected where Footer
presentation is Theme-controlled.

---

## 10.15 Back Matter

The Version 1 architecture permits approved authored or generated
publication material to appear after the principal family-tree content
where required by the Publication model.

Back Matter is a publication-structure concept.

It is not a separate persistence mechanism.

Publisher determines which approved content participates as Back Matter
and where it appears within the complete publication sequence.

Theme controls the applicable presentation of that content.

---

## 10.16 Version 1 Conceptual Sequence

Based upon the currently established publication model, the Version 1
Family Book may conceptually contain:

    Cover
        │
        ▼
    Authored Publication Material
        │
        ▼
    Generated Table of Contents
        where enabled and required
        │
        ▼
    Family-Tree Content
        │
        ▼
    Individual Index
        │
        ▼
    Approved Back Matter

This diagram establishes the currently understood book-level structure.

It does not make every optional element mandatory.

The exact inclusion rules shall be defined by approved Publisher
requirements.

---

## 10.17 Publication Navigation Principle

The Family Book shall be treated as a navigable genealogical publication
rather than merely as a sequence of family-tree diagrams.

Publisher-generated navigation may connect book-level structures with
the family-tree presentation through stable Family Book identities and
renderer-resolved destinations.

Navigation shall not require Publisher to understand family-tree
geometry.

---

## 10.18 Superseded Publication-Layout Responsibilities

Earlier Family Book publication specifications may describe a
Publication Model containing:

- Pages;
- Person Boxes;
- Relationship Lines;
- chart coordinates;
- chart geometry; or
- other family-tree physical structures.

Those responsibilities are superseded for current implementation by the
approved Layout Subsystem architecture.

Publisher shall not recreate those structures as an independent
Publisher layout model.

The completed family-tree presentation supplied by Layout is the
authoritative family-tree Layout Result consumed by Publisher.

---

## 10.19 Version 1 Structure Invariant

The Version 1 publication structure shall preserve the following
responsibility division:

    Authored book content
        originates from persistent Publication Content.

    Family-tree content
        originates from the Layout Subsystem.

    Book-level generated content
        originates from Publisher.

    Visual presentation
        is controlled by the resolved Theme.

    Physical pagination
        is resolved through rendering.

Publisher combines these elements into one coherent and navigable
Family Book without duplicating the responsibilities of the systems that
produce them.

# 11. Implementation Dependency Status

## 11.1 Purpose

This section records architectural dependencies identified while
preparing the Publisher Subsystem for implementation.

These dependencies do not transfer responsibility to Publisher.

They identify capabilities that must expose sufficiently stable
interfaces before the corresponding Publisher responsibilities can be
implemented safely.

---

## 11.2 Layout Dependency

Publisher requires Layout to identify every published occurrence of a
Person independently of physical pagination.

During Publisher implementation preparation, the existing Layout result
did not expose this information as a formal contract.

This dependency has now been resolved by the Layout Person Occurrence
Contract.

Layout now provides a stable occurrence identity consisting of:

    person_id
    destination_id

for every published Person occurrence.

The destination identifies the specific occurrence in the rendered
family-tree presentation.

Repeated appearances of the same Person therefore retain the same Person
identity while receiving distinct occurrence destinations.

The contract has been implemented and verified against the complete real
historical development Layout publication.

Verification established:

    Published Person Occurrences : 4250
    Rendered Person Boxes        : 4250
    Unique Destinations          : 4250
    Repeated Persons             : 930

and proved a one-to-one correspondence between structured published
occurrences and rendered HTML Person Boxes.

The implementation is documented by:

    FB-9000-Layout-Occurrence-Contract-Implementation.md

Publisher may therefore rely on the Layout occurrence contract defined
by Section 9.5.1 of this architecture.

Layout remains responsible only for occurrence identity and destination
identity.

Layout does not own complete-book pagination or physical page-number
resolution.

---

## 11.3 Production Dependency

Publisher also depends on Production configuration describing the
technical requirements applicable to the generated publication.

The persistent database model already contains:

    production_profile
    production_profile_value
    production_artifact
    production_finding

and Publication selects a Production Profile through:

    publication.production_profile_id

At the time Publisher implementation preparation reached this boundary,
the Production Profile lifecycle and Production subsystem services had
not yet been implemented.

Publisher shall not compensate for that absence by:

- creating an independent Production Profile model;
- defining production defaults inside Publisher;
- directly populating Production Profile tables;
- duplicating production validation rules; or
- making printer or PDF-production policy part of Publisher.

Production therefore requires separate architectural investigation and
implementation.

---

## 11.4 Production Responsibility Boundary

The Production capability is expected to own the technical production
contract for generated publication artifacts.

This includes responsibilities such as:

- Production Profile definition and lifecycle;
- Production Profile values;
- standard and printer-specific production requirements;
- production validation and preflight requirements;
- retained Production Artifact information;
- production findings; and
- applicable technical approval state.

Publisher remains responsible for assembling and generating the
publication.

Production determines the technical requirements that the resulting
artifact must satisfy.

The renderer remains responsible for performing the technical rendering
operation.

This preserves the conceptual separation:

    Publisher
        assembles the book

    Renderer
        renders the book

    Production
        defines and validates the technical output requirements

---

## 11.5 Publication Configuration Relationship

The persistent Publication entity selects one Production Profile.

Consequently, implementation of the Publication configuration lifecycle
cannot be completed safely by inventing Production Profile state inside
Publisher.

The Production subsystem shall first establish a stable mechanism by
which Production Profiles are defined, persisted, selected, and exposed
to consumers.

Publisher may then consume the selected Production Profile through the
approved subsystem boundary.

This does not require every future Production capability to be complete
before Publisher implementation resumes.

Only the Production contracts required by Version 1 Publisher shall be
treated as Publisher prerequisites.

---

## 11.6 Implementation Sequencing Decision

Publisher implementation is intentionally paused at the Production
boundary.

The dependency sequence is:

    Publisher Architecture
            │
            ├── Layout occurrence dependency
            │       │
            │       └── RESOLVED
            │
            │           Layout Person Occurrence Contract
            │           implemented and verified
            │
            └── Production dependency
                    │
                    └── NEXT
                        investigate Production architecture
                        establish required Production contracts
                        implement minimum stable capability
                                │
                                ▼
                        resume Publisher implementation

This sequence prevents Publisher from absorbing responsibilities that
belong to Production.

---

## 11.7 Resume Condition

Publisher implementation may resume when the Production work has
established the minimum stable Version 1 contract required by Publisher.

At minimum, Publisher must be able to obtain the selected Production
Profile and the applicable resolved Production Profile values through an
approved application or subsystem interface.

Additional Production capabilities may continue to evolve independently
where they are not required for Publisher generation.

---

## 11.8 Dependency Invariant

Publisher shall consume stable capabilities from Layout and Production
without assuming ownership of either subsystem.

Layout owns family-tree presentation and published occurrence identity.

Production owns technical production requirements and production
validation.

Publisher owns complete-book assembly and publication generation.

No implementation dependency shall be resolved by moving another
subsystem's responsibility into Publisher.