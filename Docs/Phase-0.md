# Phase 0 — P0.1
## Pass 1 — Project Philosophy and Architectural Principles

### Source

FB-0000 — Family Book Architecture

Part I — Foundation

Sections 1–3

---

# Architectural Principles Inherited by the Layout Engine

The following principles are inherited directly from the Family Book
architecture and therefore govern the design of the Layout Engine.

---

## AP-001 — FB-0000 is the Supreme Architectural Authority

FB-0000 establishes the architectural framework for the entire Family Book
project.

Every FB-7000 specification shall conform to the architectural principles
defined by FB-0000.

### Implication

The FB-7000 series extends the project architecture.

It does not redefine it.

---

## AP-002 — Architecture Precedes Implementation

Architectural design shall always precede implementation.

Implementation is the realization of an approved architecture rather than
the process through which the architecture is discovered.

### Implication

The Layout Engine shall be fully specified before production
implementation begins.

---

## AP-003 — Implementation Shall Pause When Architecture is Unclear

Whenever implementation exposes architectural uncertainty,
implementation shall pause until the uncertainty has been resolved
through architectural review.

### Implication

Architectural clarity has priority over implementation progress.

---

## AP-004 — Single Responsibility

Every subsystem owns one primary architectural responsibility.

### Implication

The Layout Engine shall compute publication layout.

It shall not assume responsibilities belonging to:

- Importer
- Database
- Theme
- Publication

---

## AP-005 — Exclusive Ownership

Every architectural responsibility has exactly one owner.

### Implication

Responsibilities shall never be duplicated between the Layout Engine
and other subsystems.

Ownership questions shall be resolved during design rather than
implementation.

---

## AP-006 — Separation of Concerns

Architectural concerns remain independent.

Examples include:

- persistence;
- publication;
- layout;
- presentation;
- external integration.

### Implication

Layout computation shall remain independent from rendering,
database persistence, and user interface concerns.

---

## AP-007 — Published Contracts

Subsystems collaborate only through documented public contracts.

### Implication

The Layout Engine shall expose well-defined interfaces.

Internal algorithms and implementation techniques remain private.

---

## AP-008 — Information Hiding

Algorithms, data structures, implementation techniques, and external
libraries remain internal to the owning subsystem.

### Implication

The choice of graph libraries, layout algorithms, routing algorithms,
or other implementation details shall not become part of the public
contract of the Layout Engine.

---

## AP-009 — Stable Public Interfaces

Public interfaces are architectural commitments.

### Implication

The interfaces between the Layout Engine and the Database, Theme,
and Publication subsystems should be designed for long-term stability.

---

## AP-010 — Incremental Development

Development proceeds in small, independently understandable and
verifiable increments.

### Implication

The Layout Engine shall be designed, implemented, and verified
incrementally.

---

## AP-011 — Immediate Verification

Every completed implementation increment shall be verified before
development continues.

### Implication

Verification requirements should be designed together with the
architecture, not after implementation.

---

## AP-012 — Architectural Stability

Architecture changes only through deliberate review.

Implementation evolves within the established architecture.

### Implication

The FB-7000 series should strengthen the existing architecture rather
than redefine it.

---

# Preliminary Observation

The first three chapters of FB-0000 establish the engineering philosophy
of the entire Family Book project.

No contradictions have been identified between FB-0000 and FB-6990.

On the contrary, FB-6990 formalizes, for the Layout Engine, principles
already established by the project architecture.

# Phase 0 — P0.1
## Pass 2 — System Architecture

### Source

FB-0000 — Family Book Architecture

Part II — System Architecture

---

# Architectural Observations

The Layout Engine is one of the principal architectural subsystems of
the Family Book project.

Its responsibilities are intentionally defined
at a high level.

The detailed design is delegated to the FB-7000 series.

---

# AC-001 — Family Book is a Collection of Cooperating Subsystems

The project is not a monolithic application.

Instead, it is composed of independent subsystems that collaborate
through well-defined architectural contracts.

The principal subsystems are:

- Importer
- Database
- Publisher
- Layout
- Theme

### Implication

The Layout Engine must remain an independent subsystem with clearly
defined responsibilities and interfaces.

---

# AC-002 — Every Subsystem Exists to Solve One Architectural Concern

Each subsystem owns one primary responsibility.

The Layout subsystem is responsible for:

> Organizing the physical structure of the publication.

The Theme subsystem is responsible for:

> Defining the visual appearance of the publication.

The Publisher subsystem is responsible for:

> Generating the final publication.

### Implication

The FB-7000 series shall further refine these responsibilities without
changing their ownership.

---

# AC-003 — High-Level Independence

Subsystems cooperate but remain independent of each other's internal
implementation.

Only public contracts are shared.

### Implication

The Layout Engine shall not depend upon the internal implementation of:

- Importer
- Theme
- Publication
- Database

Only their published interfaces.

---

# AC-004 — Layered Architecture

The Family Book architecture follows a layered model.

Presentation

↓

Application Services

↓

Database Subsystem

↓

Persistent Storage

No layer may bypass another layer.

### Implication

The Layout Engine should operate within the application services layer
and should not access storage directly.

Database access shall occur through the database subsystem.

---

# AC-005 — High Cohesion

Every subsystem should solve one well-defined problem.

### Implication

The Layout Engine should not absorb responsibilities that belong to
publication, theme management, or data persistence.

---

# AC-006 — Low Coupling

Subsystems communicate through stable contracts.

Internal implementation details remain hidden.

### Implication

The Layout Engine should be replaceable without requiring changes to
other subsystems, provided its public contract remains unchanged.

---

# AC-007 — Stable Ownership

Ownership boundaries remain stable over the lifetime of the project.

Responsibilities migrate only through architectural revision.

### Implication

Questions such as:

- Who computes layout?
- Who renders?
- Who defines theme policy?
- Who persists layout data?

must be answered architecturally before implementation begins.

---

# Preliminary Architectural Clarifications

The architecture described by FB-0000 remains valid.

However, the project has gained additional understanding during the
Importer phase.

The FB-7000 series will clarify—but not redefine—the following areas.

## Clarification 1

The Layout Engine computes a logical spatial model.

It is not responsible for rendering.

---

## Clarification 2

The Theme subsystem supplies layout policies in addition to visual
styling.

The Layout Engine interprets those policies.

The Theme subsystem does not compute layout.

---

## Clarification 3

The Publication subsystem consumes the logical layout and renders the
finished publication.

Rendering is not part of layout computation.

---

## Clarification 4

The frozen database schema is now an architectural contract that did not
exist when FB-0000 was originally authored.

The Layout Engine must conform to that schema.

---

# Observation

This pass confirms that the overall architecture established in
FB-0000 remains sound.

The FB-7000 series is not creating a new architecture.

Its purpose is to elaborate the Layout subsystem while preserving the
architectural principles and subsystem boundaries already established.

# Phase 0 — P0.1
## Pass 3 — Subsystem Contracts and Data Flow

### Source

FB-0000 — Family Book Architecture

Part II — System Architecture

Subsystem Interactions

---

# Architectural Objective

The purpose of this analysis is to identify every architectural contract
that governs communication between the Layout Engine and the other
Family Book subsystems.

The Layout Engine does not operate independently.

It forms part of a larger publication pipeline.

---

# SC-001 — Sequential Processing Pipeline

The Family Book architecture defines a sequential flow of information.

GEDCOM

↓

Importer

↓

Database

↓

Layout

↓

Publisher

↓

Printed Publication

### Implication

Each subsystem consumes the output produced by the previous subsystem.

The Layout Engine shall never duplicate the responsibilities of either
the Importer or the Publisher.

---

# SC-002 — Database as the Shared Source of Truth

Subsystems exchange persistent information through the database.

The Importer populates the database.

The Layout Engine consumes genealogical information from the database.

The Publication subsystem consumes layout information produced by the
Layout Engine.

### Implication

The database represents the architectural boundary between the Importer,
Layout Engine, and Publication subsystem.

---

# SC-003 — No Direct Importer Dependency

The Layout Engine has no dependency on GEDCOM files.

It has no dependency on the GEDCOM parser.

It has no dependency on the Importer implementation.

Its only concern is the genealogical model available through the
database.

### Implication

Any genealogical information required by the Layout Engine must already
exist within the frozen database schema.

---

# SC-004 — Theme as Configuration

The Theme subsystem provides configuration used during publication.

The Layout Engine consumes only the theme information relevant to layout
computation.

Examples include:

- spacing;
- orientation;
- layout policies;
- routing preferences;
- configurable constraints.

### Implication

Theme information influences layout computation but does not perform
layout computation.

---

# SC-005 — Publisher Consumes Layout

The Publication subsystem does not determine layout.

Instead, it renders the layout computed by the Layout Engine.

### Implication

The Layout Engine becomes the authoritative producer of publication
geometry.

The Publisher becomes the authoritative producer of publication output.

---

# SC-006 — Deterministic Processing

The architecture assumes deterministic subsystem behaviour.

Given identical inputs and identical configuration,
identical outputs shall be produced.

### Implication

The Layout Engine should produce reproducible layouts.

The same family and the same theme should always generate the same
publication layout.

---

# SC-007 — Independent Evolution

Subsystems evolve independently provided their public contracts remain
stable.

### Implication

Internal improvements to the Layout Engine shall not require changes to:

- Importer;
- Theme;
- Publisher;
- Database interfaces.

---

# Emerging Architectural Contract

During the Importer project, an additional architectural contract has
emerged.

The frozen database schema now forms part of the public architecture.

Therefore the Layout Engine shall treat the schema as a stable contract
rather than an implementation detail.

---

# Preliminary Integration Model

The Layout Engine occupies the central computational position within the
publication pipeline.

Importer

↓

Genealogical Database

↓

Layout Engine

↓

Publication Model

↓

Publisher

↓

Book

The Theme subsystem supplies configuration throughout layout
computation but remains independent of the computational process.

---

# Observation

This pass identifies the Layout Engine as the subsystem responsible for
transforming genealogical information into a publication model.

It neither imports genealogical data nor renders publication output.

Its architectural responsibility is the computation of publication
geometry.

# Phase 0 — P0.1
## Pass 4 — Layout Subsystem Analysis

### Source

FB-0000 — Family Book Architecture

Layout, Theme, and Publication sections

---

# Objective

The purpose of this analysis is to extract every architectural statement
that defines or constrains the Layout subsystem.

The goal is not to redesign the subsystem, but to understand the
architectural intentions already established by the project.

---

# LS-001 — Layout is a Distinct Architectural Subsystem

The Layout subsystem exists as an independent subsystem within the
Family Book architecture.

It owns a unique architectural responsibility that is separate from:

- Importing
- Database management
- Theme management
- Publication rendering

### Implication

The Layout Engine shall remain an independent computational subsystem.

---

# LS-002 — Responsibility for Publication Structure

FB-0000 assigns responsibility for organizing the physical structure of
the publication to the Layout subsystem.

This includes determining how genealogical information is spatially
organized before rendering.

### Implication

The Layout Engine owns publication geometry.

It does not own publication appearance.

---

# LS-003 — Theme and Layout are Independent

The Theme subsystem determines how the publication should appear.

The Layout subsystem determines how the publication is organized.

### Implication

Visual appearance and spatial organization remain separate concerns.

The Layout Engine interprets theme policies but does not define visual
style.

---

# LS-004 — Publisher Depends on Layout

The Publication subsystem consumes the work performed by the Layout
subsystem.

Rendering occurs after layout has been completed.

### Implication

The Layout Engine must produce a complete logical description of the
publication before rendering begins.

---

# LS-005 — Layout is Independent of Rendering Technology

Nothing within the architectural description couples the Layout
subsystem to any particular rendering technology.

### Implication

The Layout Engine shall remain independent of:

- PDF libraries
- SVG libraries
- graphics frameworks
- printer technology

Its output shall be rendering-independent.

---

# LS-006 — Layout Operates on Logical Information

The Layout subsystem operates on genealogical information rather than on
drawing primitives.

It reasons about:

- individuals;
- families;
- relationships;
- generations;
- publication organization.

### Implication

The internal model of the Layout Engine should remain semantic rather
than graphical.

Geometry is computed from genealogy rather than from drawing objects.

---

# LS-007 — Layout Supports Publication

The objective of the Layout subsystem is not simply to arrange nodes.

Its objective is to support the production of a readable published
family book.

### Implication

Publication quality is an architectural requirement rather than a
rendering concern.

Layout decisions should therefore prioritize readability and usability
over purely mathematical optimization.

---

# Architectural Clarifications

The following concepts have become clearer during the Importer project
and should be incorporated into the FB-7000 series.

---

## Clarification A

The Layout subsystem will be referred to as the **Layout Engine**
throughout the FB-7000 series.

The term "Engine" emphasizes that this subsystem performs computation
rather than storage or rendering.

---

## Clarification B

The output of the Layout Engine is a **logical publication model**.

It is not a PDF.

It is not graphics.

It is not drawing commands.

It is a complete spatial description that can be consumed by the
Publication subsystem.

---

## Clarification C

Theme data influences layout through configuration and policy.

The Theme subsystem does not compute layout.

The Layout Engine remains solely responsible for layout computation.

---

## Clarification D

The frozen database schema is now an architectural dependency of the
Layout Engine.

The schema is therefore part of the subsystem's public environment.

---

# Observation

The architecture described by FB-0000 deliberately leaves the internal
design of the Layout subsystem undefined.

This is intentional.

The purpose of the FB-7000 series is to complete that design while
remaining fully consistent with the architectural vision established by
FB-0000.

# Phase 0 — P0.1
## Pass 5 — Consolidation

### Objective

The purpose of this pass is to consolidate the architectural principles,
contracts, responsibilities, and constraints identified during the review
of FB-0000.

The consolidated results form the architectural foundation of the
Family Tree Layout Engine and become the basis for
**FB-7000 — Architectural Context**.

No new architecture is introduced during this pass.

---

# Summary of Findings

The review of FB-0000 confirms that the Family Book architecture already
defines the role of the Layout subsystem at a high level while
deliberately leaving its internal design unspecified.

The FB-7000 series therefore extends the existing architecture rather
than replacing or redefining it.

---

# Architectural Foundation

The Layout Engine inherits the following architectural principles.

## Architecture before implementation

Implementation follows an approved architecture.

The Layout Engine shall therefore be fully specified before production
implementation begins.

---

## Single responsibility

The Layout Engine owns publication layout.

It does not own:

- importing;
- persistence;
- theme management;
- rendering.

---

## Separation of concerns

Layout computation remains independent from:

- rendering;
- storage;
- user interface;
- external data sources.

---

## Stable subsystem contracts

The Layout Engine collaborates with other subsystems only through
published interfaces.

Internal implementation remains private.

---

## Incremental development

The subsystem shall be developed in small,
independently verifiable increments.

---

## Deterministic behaviour

Given identical genealogy and identical configuration,
the Layout Engine should always produce identical layout.

---

# Architectural Position

The Layout Engine occupies the computational centre of the publication
pipeline.

GEDCOM

↓

Importer

↓

Frozen Database Schema

↓

Layout Engine

↓

Publication Model

↓

Publication Subsystem

↓

Printed Family Book

The Theme subsystem provides layout policy throughout the computation.

---

# Primary Architectural Contracts

The Layout Engine operates under three principal architectural
contracts.

## Database Contract

The frozen database schema is the authoritative source of genealogical
information.

The Layout Engine shall conform to the schema.

---

## Theme Contract

The Theme subsystem supplies configurable layout policies.

The Layout Engine interprets those policies.

---

## Publication Contract

The Publication subsystem consumes the logical publication model
produced by the Layout Engine.

Rendering remains outside the responsibility of the Layout Engine.

---

# Architectural Clarifications

During the review, several concepts became clearer than when
FB-0000 was originally authored.

These clarifications shall guide the FB-7000 series.

- The Layout subsystem is fundamentally a computational engine.
- The Layout Engine computes a logical publication model.
- The Publication subsystem performs rendering.
- Theme influences layout through policy rather than computation.
- The frozen database schema is now a permanent architectural contract.

These clarify the existing architecture but do not alter it.

---

# Boundaries of the FB-7000 Series

The FB-7000 series is responsible for defining:

- graph representation;
- layout algorithms;
- coordinate systems;
- routing;
- pagination;
- optimization;
- verification.

The FB-7000 series is not responsible for defining:

- project architecture;
- database schema;
- theme architecture;
- rendering architecture.

Those remain governed by their respective specifications.

---

# Conclusion

The review of FB-0000 confirms that the Family Book project already
provides a stable architectural foundation for the Layout Engine.

The purpose of the FB-7000 series is therefore not to invent a new
architecture but to design the internal structure of the Layout Engine
while remaining fully consistent with the architectural vision of the
Family Book project.

Phase 0 Activity P0.1 is therefore complete.

# Phase 0 — P0.2
## Frozen Database Schema Review

### Authoritative Source

```
resources/database/schema.sql
```

---

# Objective

Review the frozen database schema from the perspective of the Family Tree
Layout Engine.

The purpose of this review is **not** to analyse SQL syntax or database
implementation details.

Instead, the objective is to understand the architectural data contract
that already exists between the Layout Engine and the remainder of the
Family Book system.

The frozen schema is considered the authoritative contract governing all
future Layout Engine design and implementation.

---

# Review Methodology

Each table within the schema shall be analysed from an architectural
perspective.

The review will answer the following questions for every table.

## Ownership

- Which subsystem owns this table?
- Is the table part of the Layout Engine?
- Is it owned by another subsystem?

---

## Purpose

- Why does this table exist?
- What architectural responsibility does it support?

---

## Producer

- Which subsystem populates the table?
- Is it created by the Importer?
- Is it maintained by the Layout Engine?
- Is it managed by the Theme subsystem?
- Is it generated by the Publication subsystem?

---

## Consumer

- Which subsystem reads the table?
- Is it an input to the Layout Engine?
- Is it consumed by the Publication subsystem?
- Is it shared between multiple subsystems?

---

## Layout Engine Relationship

For every table determine whether the Layout Engine:

- reads it;
- writes it;
- both reads and writes it;
- ignores it completely.

---

## Architectural Classification

Determine whether the table represents:

- genealogical data;
- layout data;
- publication data;
- theme configuration;
- metadata;
- runtime information;
- implementation detail.

---

## Contract Classification

Determine whether the table forms part of a public architectural contract
or whether it exists solely as an internal implementation detail.

---

# Expected Deliverables

At the completion of this review the following shall be identified.

- All Layout Engine input tables.
- All Layout Engine output tables.
- All Theme-related tables.
- All Publication-related tables.
- All shared architectural contracts.
- All subsystem ownership boundaries.

---

# Expected Outcome

This review will establish the complete data contract inherited by the
Layout Engine.

The findings will become one of the primary inputs to:

**FB-7000 — Architectural Context**

---

# Engineering Principle

The frozen database schema is the authoritative data contract for the
Layout Engine.

Design decisions shall be based upon the frozen schema rather than
historical design documents or implementation history.

# Phase 0 — P0.2
## Review Plan

The frozen database schema shall be reviewed in a series of structured
passes.

Each pass focuses on one architectural aspect of the schema.

The objective is to understand the schema as a subsystem contract rather
than as a SQL implementation.

---

# Pass 1 — Global Schema Architecture

## Objective

Obtain a high-level understanding of the schema.

Identify:

- major functional areas;
- table groups;
- subsystem ownership;
- naming conventions;
- architectural boundaries.

### Deliverable

Overall architectural map of the database.

---

# Pass 2 — Genealogical Data Contract

## Objective

Identify every table that provides genealogical information to the
Layout Engine.

For each table determine:

- ownership;
- purpose;
- relationships;
- primary consumers.

### Deliverable

Layout Engine genealogical input model.

---

# Pass 3 — Layout Data Contract

## Objective

Identify every table intended to support the Layout Engine.

Determine:

- generated information;
- persistent layout state;
- ownership;
- interaction with publication.

### Deliverable

Layout Engine persistent data model.

---

# Pass 4 — Theme Contract

## Objective

Identify every table related to themes.

Determine:

- visual configuration;
- layout policy;
- ownership;
- interaction with the Layout Engine.

### Deliverable

Theme integration model.

---

# Pass 5 — Publication Contract

## Objective

Identify every table supporting publication.

Determine:

- publication ownership;
- rendering inputs;
- publication metadata;
- interaction with the Layout Engine.

### Deliverable

Publication integration model.

---

# Pass 6 — Cross-Subsystem Analysis

## Objective

Analyse the complete interaction between:

- Importer;
- Database;
- Layout Engine;
- Theme;
- Publication.

Identify:

- ownership boundaries;
- shared contracts;
- subsystem interfaces;
- architectural dependencies.

### Deliverable

Complete subsystem interaction model.

---

# Pass 7 — Consolidation

## Objective

Consolidate the findings of all previous passes.

Produce:

- Layout Engine input tables;
- Layout Engine output tables;
- subsystem ownership matrix;
- architectural contracts;
- data-flow summary.

### Deliverable

Database Contract section for
**FB-7000 — Architectural Context**.

# Phase 0 — P0.2
## Pass 1 — Global Schema Architecture

### Source

```
resources/database/schema.sql
```

---

# Objective

The objective of this pass is to understand the overall architectural
organization of the frozen database schema.

This review is performed from the perspective of the Layout Engine.

No attempt is made to analyse individual columns or SQL implementation
details.

Instead, this review identifies the major architectural domains, subsystem
ownership, and high-level organization of the schema.

---

# Review Activities

## 1. Identify Architectural Domains

Identify the major functional areas represented within the schema.

Examples may include:

- Project
- Genealogy
- Layout
- Publication
- Theme
- Indexing
- Configuration
- Metadata

The objective is to understand how the database has been partitioned
architecturally.

---

## 2. Identify Table Groups

Group related tables into logical architectural units.

Each group should represent a coherent responsibility rather than a
collection of unrelated tables.

Examples include:

- Person Model
- Family Model
- Event Model
- Citation Model
- Layout Model
- Theme Model
- Publication Model

---

## 3. Identify Subsystem Ownership

For every architectural group determine the owning subsystem.

Possible owners include:

- Importer
- Layout Engine
- Theme
- Publication
- Shared Infrastructure

---

## 4. Identify Architectural Dependencies

Determine how the architectural groups depend upon one another.

Questions include:

- Which groups provide input to others?
- Which groups consume generated information?
- Which groups remain independent?

---

## 5. Identify Public Contracts

Determine which architectural groups represent public subsystem
interfaces.

These groups will form the data contracts inherited by the Layout
Engine.

---

# Deliverables

This pass shall produce:

- High-level architectural map of the database.
- Architectural grouping of tables.
- Preliminary subsystem ownership.
- Preliminary dependency map.
- Preliminary public data contracts.

---

# Expected Outcome

At the completion of Pass 1 the database should be understood as a
collection of architectural domains rather than a collection of SQL
tables.

This understanding provides the foundation for all remaining schema
analysis performed during Phase 0.

# Phase 0 — P0.2
## Pass 1 — Global Schema Architecture
### Working Notes

**Source**

```
resources/database/schema.sql
```

---

# Purpose

The purpose of this review is to understand the frozen database schema as
an architectural model rather than as a SQL implementation.

The review identifies the major architectural domains represented by the
schema and establishes the context in which the Family Tree Layout Engine
will operate.

No attempt is made to analyse individual tables or columns during this
pass.

---

# Questions

The review seeks to answer the following questions.

## Q1

How has the database been partitioned into architectural domains?

---

## Q2

Which domains represent the public contracts between subsystems?

---

## Q3

Which domains belong to the Importer?

---

## Q4

Which domains will eventually belong to the Layout Engine?

---

## Q5

Which domains belong to the Theme subsystem?

---

## Q6

Which domains belong to the Publication subsystem?

---

## Q7

Which domains are shared infrastructure?

---

# Architectural Domains

The following architectural domains will be identified during the review.

- Project
- Genealogy
- Family
- Events
- Sources
- Media
- Layout
- Theme
- Publication
- Indexing
- Configuration
- Metadata

Additional domains may be identified during the review.

---

# Expected Output

At the completion of this pass the following information shall be known.

- Architectural domains.
- Logical grouping of tables.
- Preliminary ownership.
- High-level subsystem boundaries.
- Preliminary dependency map.

---

# Review Notes

This section will be completed during the schema review.

---

# Preliminary Conclusions

This section intentionally remains empty until the review has been
completed.

---

# Next Pass

Pass 2 — Genealogical Data Contract

# Phase 0 — P0.2
## Pass 1 — Global Schema Architecture
### Working Notes

**Source**

```
resources/database/schema.sql
```

---

# Purpose

The purpose of this review is to understand the frozen database schema as
an architectural model rather than as a SQL implementation.

The review identifies the major architectural domains represented by the
schema and establishes the context in which the Family Tree Layout Engine
will operate.

No attempt is made to analyse individual tables or columns during this
pass.

---

# Questions

The review seeks to answer the following questions.

## Q1

How has the database been partitioned into architectural domains?

---

## Q2

Which domains represent the public contracts between subsystems?

---

## Q3

Which domains belong to the Importer?

---

## Q4

Which domains will eventually belong to the Layout Engine?

---

## Q5

Which domains belong to the Theme subsystem?

---

## Q6

Which domains belong to the Publication subsystem?

---

## Q7

Which domains are shared infrastructure?

---

# Architectural Domains

The following architectural domains will be identified during the review.

- Project
- Genealogy
- Family
- Events
- Sources
- Media
- Layout
- Theme
- Publication
- Indexing
- Configuration
- Metadata

Additional domains may be identified during the review.

---

# Expected Output

At the completion of this pass the following information shall be known.

- Architectural domains.
- Logical grouping of tables.
- Preliminary ownership.
- High-level subsystem boundaries.
- Preliminary dependency map.

---

# Review Notes

This section will be completed during the schema review.

---

# Preliminary Conclusions

This section intentionally remains empty until the review has been
completed.

---

# Next Pass

Pass 2 — Genealogical Data Contract

# Phase 0 — P0.2
## Pass 1 — Global Schema Architecture
### Initial Architectural Inventory

**Source**

```
resources/database/schema.sql
```

---

# Observation

The frozen schema consists of a relatively small number of tables that
naturally group into architectural domains.

The schema emphasizes clear subsystem boundaries rather than excessive
normalization.

---

# Architectural Domains Identified

## 1. Genealogical Domain

Purpose

Stores the normalized genealogical model imported from GEDCOM.

Current tables

- person
- family
- family_child

Primary Owner

Importer

Primary Consumer

Layout Engine

---

## 2. Import Domain

Purpose

Stores import metadata.

Current tables

- import

Primary Owner

Importer

Primary Consumer

Administrative and diagnostic processes.

The Layout Engine is not expected to depend on this domain during normal
layout computation.

---

## 3. Publication Domain

Purpose

Defines publications and their logical content.

Current tables

- publication
- publication_content

Primary Owner

Publication Subsystem

Primary Consumers

Layout Engine

Publication Renderer

---

## 4. Theme Domain

Purpose

Stores configurable publication and layout properties.

Current tables

- theme_property

Primary Owner

Theme Subsystem

Primary Consumer

Layout Engine

Publication Subsystem

---

## 5. Production Domain

Purpose

Supports production execution and artifact generation.

Current tables

- production_profile
- production_profile_value
- production_artifact
- production_finding

Primary Owner

Production / Publication Pipeline

Primary Consumers

Publication workflow

Administrative processes

---

# Initial Architectural View

Importer

↓

Genealogical Domain

↓

Layout Engine

↓

Publication Domain

↓

Publication Renderer

Theme Domain

↓

Layout Engine

↓

Publication Renderer

Production Domain

↓

Publication Process

---

# Preliminary Observations

## Observation 1

The schema contains no table explicitly named "layout".

---

## Observation 2

The schema contains no table that appears to store coordinates,
routing, page positions, or drawing geometry.

---

## Observation 3

The schema clearly separates:

- genealogy,
- publication,
- theme,
- production.

This is consistent with the architectural principles established in
FB-0000.

---

## Observation 4

The Layout Engine appears to function primarily as a computational
subsystem rather than a persistence subsystem.

This observation will require confirmation during later passes.

---

# Questions Raised

The initial review raises several architectural questions.

1. Does the Layout Engine intentionally avoid persisting intermediate
   layout information?

2. Is the publication model generated entirely in memory?

3. Which information, if any, is expected to be written back to the
   database?

4. Is publication_content the contractual output of the Layout Engine,
   or merely one of its inputs?

These questions will be answered during subsequent passes.

---

# Next Pass

Pass 2 — Genealogical Data Contract

# Phase 0 — P0.2
## Pass 2 — Genealogical Data Contract

**Source**

```
resources/database/schema.sql
```

---

# Purpose

The purpose of this pass is to identify the genealogical data made
available to the Family Tree Layout Engine through the frozen database
schema.

The review is performed from the perspective of the Layout Engine rather
than the Importer.

The objective is to determine what information is available for layout
computation and what architectural assumptions the Layout Engine may
reasonably make.

---

# Genealogical Domain

The frozen schema currently defines the following genealogical tables.

- person
- family
- family_child

These tables constitute the primary genealogical contract inherited by
the Layout Engine.

---

# Table Group — Person

## Architectural Responsibility

Represents an individual person within the genealogical model.

## Owner

Importer

## Producer

Importer

## Primary Consumer

Layout Engine

## Layout Relationship

Read Only

## Notes

The Layout Engine shall treat the person table as the authoritative
source of individual identity and personal attributes.

No layout information shall be stored within this table.

---

# Table Group — Family

## Architectural Responsibility

Represents a family unit.

## Owner

Importer

## Producer

Importer

## Primary Consumer

Layout Engine

## Layout Relationship

Read Only

## Notes

The Layout Engine shall treat the family table as the authoritative
representation of family relationships.

The Layout Engine shall not redefine family structure internally.

---

# Table Group — Family Child

## Architectural Responsibility

Represents parent-child relationships.

## Owner

Importer

## Producer

Importer

## Primary Consumer

Layout Engine

## Layout Relationship

Read Only

## Notes

This table defines the structural connections that ultimately determine
the topology of the family graph.

---

# Architectural Observations

## Observation 1

The genealogical model is intentionally independent of publication.

No publication information is stored within the genealogical tables.

---

## Observation 2

The genealogical model is intentionally independent of layout.

No coordinates, routing information, page assignments, or drawing
information appear within the genealogical tables.

---

## Observation 3

The genealogical model is intentionally independent of themes.

Theme configuration is stored separately.

---

## Observation 4

The genealogical tables describe facts rather than presentation.

The Layout Engine transforms those facts into a publication structure.

---

# Preliminary Analysis

The frozen schema establishes a clean separation between genealogy and
presentation.

The Layout Engine therefore becomes responsible for introducing every
spatial concept required for publication.

Examples include:

- generations;
- coordinates;
- spacing;
- routing;
- pagination;
- chart organization.

None of these concepts are persisted within the genealogical model.

---

# Preliminary Conclusions

The Layout Engine receives a normalized genealogical model as input.

It is responsible for deriving a publication-oriented representation
without modifying the underlying genealogical facts.

The genealogical tables therefore constitute a read-only architectural
contract between the Importer and the Layout Engine.

---

# Implications for FB-7000

The FB-7000 series shall define:

- the internal graph model used by the Layout Engine;
- the transformation from genealogical data to graph structures;
- the algorithms that compute publication geometry.

Those concepts are intentionally absent from the frozen schema and
therefore belong entirely to the Layout Engine.

---

# Next Pass

Pass 3 — Publication Data Contract

# Phase 0 — P0.2
## Pass 3 — Publication Data Contract

**Source**

```
resources/database/schema.sql
```

---

# Purpose

The purpose of this pass is to identify the contractual relationship
between the Layout Engine and the Publication subsystem.

The objective is to determine what publication information already
exists within the frozen schema and how the Layout Engine is expected
to interact with it.

This review does not define the internal algorithms of either subsystem.

It identifies only the architectural contract established by the
database.

---

# Publication Domain

The frozen schema defines the following publication tables.

- publication
- publication_content

These tables form the publication contract shared between the Layout
Engine and the Publication subsystem.

---

# Table Group — Publication

## Architectural Responsibility

Represents a publication project.

A publication defines the context within which one or more family books
are produced.

## Owner

Publication Subsystem

## Producer

Publication Management

## Primary Consumers

- Layout Engine
- Publication Subsystem

## Layout Relationship

Read

The Layout Engine shall use the publication definition as the execution
context for layout generation.

The Layout Engine does not own the publication itself.

---

# Table Group — Publication Content

## Architectural Responsibility

Represents the logical content that belongs to a publication.

This table identifies **what** is included in a publication.

It does not describe **how** the content is laid out.

## Owner

Publication Subsystem

## Producer

Publication Management

## Primary Consumers

- Layout Engine
- Publication Renderer

## Layout Relationship

Read

The Layout Engine uses the publication content as the input describing
the material that must be organized into publication layouts.

---

# Architectural Observations

## Observation 1

The publication tables define publication membership rather than
publication geometry.

---

## Observation 2

The publication tables contain no explicit coordinate system.

---

## Observation 3

The publication tables contain no routing information.

---

## Observation 4

The publication tables contain no page layout information.

---

## Observation 5

The publication tables define **publication scope**, not
**publication presentation**.

---

# Preliminary Analysis

The Publication subsystem determines:

- what publication is being produced;
- what content belongs to that publication.

The Layout Engine determines:

- how that content is organized;
- where each element is placed;
- how relationships are routed;
- how the publication is partitioned into charts and pages.

The Publication subsystem subsequently renders the resulting layout.

---

# Preliminary Conclusions

The publication tables provide execution context for the Layout Engine.

They do not replace the Layout Engine.

The responsibility for computing publication organization remains
entirely within the Layout Engine.

---

# Implications for FB-7000

The FB-7000 series shall define:

- the logical publication model;
- chart organization;
- page organization;
- spatial relationships;
- routing;
- layout metadata required by the renderer.

These concepts are intentionally absent from the frozen schema and
therefore belong to the Layout Engine specification.

---

# Open Questions

The schema intentionally leaves several implementation questions open.

These will be addressed during the FB-7000 series.

Examples include:

- What is the internal representation of a chart?
- What is the logical output model of the Layout Engine?
- How are charts related to publication content?
- Which layout information, if any, should be persisted?

---

# Next Pass

Pass 4 — Theme Data Contract

# Phase 0 — P0.2
## Pass 4 — Theme Data Contract

**Source**

```
resources/database/schema.sql
```

Supporting Architectural Specification

```
FB-0700 — Theme Specification
```

---

# Purpose

The purpose of this pass is to identify the contractual relationship
between the Layout Engine and the Theme subsystem.

The objective is to determine how theme information influences layout
computation while preserving the architectural separation between
configuration and computation.

The review is performed from the perspective of the Layout Engine.

---

# Theme Domain

The frozen schema defines the following theme-related table.

- theme_property

This table represents the contractual interface between the Theme
subsystem and the Layout Engine.

---

# Table Group — Theme Property

## Architectural Responsibility

Stores configurable publication properties.

These properties define configurable policies that influence publication
appearance and, where appropriate, layout behaviour.

---

## Owner

Theme Subsystem

---

## Producer

Theme Management

---

## Primary Consumers

- Layout Engine
- Publication Subsystem

---

## Layout Relationship

Read Only

The Layout Engine shall consume theme properties during layout
computation.

The Layout Engine shall not modify theme definitions.

---

# Architectural Observations

## Observation 1

The Theme subsystem supplies configuration.

It does not perform layout computation.

---

## Observation 2

The Layout Engine consumes theme information but remains solely
responsible for computing publication geometry.

---

## Observation 3

The Theme subsystem remains independent of genealogy.

Theme definitions describe publication policies rather than genealogical
relationships.

---

## Observation 4

Theme information represents configuration rather than execution state.

The Layout Engine interprets the configuration during computation.

---

# Theme Property Classification

Theme properties naturally fall into two categories.

## Visual Properties

Examples include:

- fonts;
- colours;
- borders;
- decorative elements;
- line styles.

These primarily influence rendering.

---

## Layout Policies

Examples include:

- generation spacing;
- sibling spacing;
- spouse spacing;
- preferred orientation;
- routing preferences;
- layout constraints;
- page margins;
- connector attachment policies.

These influence layout computation.

The Theme subsystem defines these policies.

The Layout Engine applies them.

---

# Preliminary Analysis

The Theme subsystem supplies policy.

The Layout Engine supplies computation.

The Publication subsystem supplies rendering.

This separation preserves the architectural independence of the three
subsystems.

---

# Preliminary Conclusions

Theme information forms an input contract to the Layout Engine.

The Layout Engine remains deterministic.

Given:

- identical genealogy;
- identical publication;
- identical theme;

the Layout Engine should always produce identical layout.

---

# Implications for FB-7000

The FB-7000 series shall define:

- how theme properties are interpreted;
- how layout policies influence algorithms;
- which layout decisions are configurable;
- which layout decisions remain intrinsic to the Layout Engine.

The Theme subsystem shall not contain layout algorithms.

The Layout Engine shall not contain hard-coded publication styles when
those styles can be expressed as theme policies.

---

# Design Principle

The Theme subsystem defines **policy**.

The Layout Engine performs **computation**.

The Publication subsystem performs **rendering**.

These responsibilities shall remain distinct throughout the Family Book
architecture.

---

# Next Pass

Pass 5 — Cross-Subsystem Contract Analysis

# Phase 0 — P0.2
## Pass 5 — Cross-Subsystem Contract Analysis

**Source**

```
resources/database/schema.sql
```

Supporting Architectural Specifications

```
FB-0000 — Family Book Architecture
FB-0400 — Publication Model
FB-0700 — Theme Specification
```

---

# Purpose

The purpose of this pass is to analyse how the database supports
communication between the major Family Book subsystems.

Rather than examining individual tables, this pass examines the
architectural contracts established between the subsystems.

The objective is to verify that subsystem responsibilities remain
clearly separated while allowing efficient collaboration.

---

# Architectural Participants

The database supports interaction between the following principal
subsystems.

- Importer
- Layout Engine
- Theme
- Publication
- Production

Each subsystem owns a distinct architectural responsibility.

---

# Importer → Layout Engine

## Contract

The Importer produces the normalized genealogical model.

The Layout Engine consumes that model.

---

## Shared Data

- person
- family
- family_child

---

## Ownership

Importer

---

## Access

Importer

- Read
- Write

Layout Engine

- Read Only

---

## Architectural Principle

Genealogical facts are immutable from the perspective of the Layout
Engine.

The Layout Engine computes presentation without modifying genealogy.

---

# Theme → Layout Engine

## Contract

The Theme subsystem supplies publication policies.

The Layout Engine interprets those policies during computation.

---

## Shared Data

- theme_property

---

## Ownership

Theme

---

## Access

Theme

- Read
- Write

Layout Engine

- Read Only

---

## Architectural Principle

Configuration is external to computation.

---

# Publication → Layout Engine

## Contract

The Publication subsystem defines publication context.

The Layout Engine organizes publication content.

---

## Shared Data

- publication
- publication_content

---

## Ownership

Publication

---

## Access

Publication

- Read
- Write

Layout Engine

- Read

---

## Architectural Principle

Publication defines scope.

Layout determines organization.

---

# Layout Engine → Publication Renderer

## Contract

The Layout Engine computes the logical publication model.

The Publication subsystem renders that model.

---

## Shared Data

The frozen schema intentionally does not define renderer-specific
geometry.

This indicates that rendering remains independent of database storage.

---

## Architectural Principle

Computation precedes rendering.

Rendering shall not determine layout.

---

# Production Domain

The production tables support execution, artifact management, and
diagnostics.

They are not part of the computational responsibilities of the Layout
Engine.

The Layout Engine may participate in production workflows but does not
own production management.

---

# Cross-Subsystem Matrix

| Producer | Shared Contract | Consumer |
|-----------|-----------------|----------|
| Importer | Genealogical Model | Layout Engine |
| Theme | Theme Policies | Layout Engine |
| Publication | Publication Context | Layout Engine |
| Layout Engine | Logical Publication Model | Publication Subsystem |
| Publication | Production Artifacts | Production |

---

# Architectural Observations

## Observation 1

The frozen schema maintains strict ownership boundaries.

No table appears to have multiple architectural owners.

---

## Observation 2

The Layout Engine primarily consumes information.

Very little persistent information appears to belong exclusively to the
Layout Engine.

---

## Observation 3

The schema reinforces the principle that computation is transient while
facts and configuration are persistent.

---

## Observation 4

The database is used to exchange architectural information between
subsystems rather than to expose implementation details.

---

# Preliminary Conclusions

The frozen schema successfully enforces the subsystem boundaries defined
by FB-0000.

The Layout Engine occupies the central computational position within the
publication pipeline while remaining independent of:

- genealogy management;
- theme management;
- publication rendering;
- production management.

---

# Implications for FB-7000

The FB-7000 series shall preserve these architectural contracts.

The internal algorithms, graph structures, coordinate systems, routing
strategies, and optimization techniques remain private to the Layout
Engine.

Only the subsystem contracts inherited from the frozen schema shall be
considered public.

---

# P0.2 Summary

The review of the frozen schema confirms that the database has been
designed around clear subsystem ownership and stable architectural
contracts.

The Layout Engine inherits these contracts rather than redefining them.

The database therefore provides a stable and well-defined foundation
upon which the FB-7000 series can be developed.

