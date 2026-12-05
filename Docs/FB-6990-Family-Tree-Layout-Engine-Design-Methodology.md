# FB-6990 — Family Tree Layout Engine Design Methodology

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This document defines the engineering methodology that will govern the design and research of the Family Tree Layout Engine.

Unlike the FB-7000 series, which specifies the architecture and technical design of the subsystem itself, this document establishes the principles, process, and development strategy that will be followed throughout the entire design effort.

Its purpose is to ensure that all architectural and implementation decisions are made in a disciplined, traceable, and repeatable manner.

---

## 1.2 Scope

This document applies to every document, research activity, architectural decision, experiment, and implementation related to the Family Tree Layout Engine.

It remains applicable until the Layout Engine reaches production implementation.

---

# 2. Relationship to the Family Book Project

The Layout Engine is a major subsystem of the Family Book Publishing project.

This document complements, but does not replace, the existing project architecture defined by **FB-0000**.

All subsequent FB-7000 documents shall conform to both:

- the overall project architecture defined in FB-0000; and
- the engineering methodology defined in this document.

---

# 3. Development Philosophy

The Layout Engine shall be developed using the same disciplined methodology that successfully guided the development of the Importer subsystem.

The project follows four fundamental principles:

- Architecture precedes implementation.
- Research precedes architectural decisions.
- Specifications drive implementation.
- Implementation validates the design.

Implementation is not the process by which the architecture is discovered.

Instead, implementation is the final verification that the documented design is correct.

---

# 4. Scope of the Current Phase

The project is currently in the **Research and Design Phase**.

During this phase, the following activities are permitted:

- architectural analysis;
- requirements definition;
- subsystem decomposition;
- algorithm research;
- data structure design;
- interface definition;
- evaluation of existing technologies;
- controlled experimentation;
- preparation of design specifications.

The following activities are outside the scope of this phase:

- production implementation;
- user interface development;
- rendering implementation;
- performance optimization;
- production integration.

---

# 5. Architectural Context

The Layout Engine shall never be designed in isolation.

Its design shall always respect the existing Family Book architecture and the responsibilities assigned to the surrounding subsystems.

The Layout Engine exists within the following architectural flow:

GEDCOM

↓

Importer

↓

Frozen Database Schema

↓

Family Tree Layout Engine

↓

Publication Subsystem

↓

Printed Family Book

The Theme subsystem provides configuration and policy information that influences layout computation.

---

# 6. Architectural Contracts

The Layout Engine shall respect the following architectural contracts.

## 6.1 Database Contract

The database schema is considered frozen.

The Layout Engine shall adapt to the schema rather than redefine it.

Existing database structures represent contractual interfaces and shall not be modified solely for implementation convenience.

---

## 6.2 Theme Contract

The Theme subsystem supplies configuration and publication policies used during layout computation.

The Layout Engine interprets these policies but does not define them.

The Theme subsystem determines configuration.

The Layout Engine determines geometry.

---

## 6.3 Publication Contract

The Publication subsystem is responsible for rendering.

The Layout Engine produces logical spatial information only.

Drawing, typography, colors, graphics, and page rendering remain responsibilities of the Publication subsystem.

---

# 7. Separation of Responsibilities

The Family Book architecture follows strict subsystem ownership.

Importer

- imports genealogical data.

Database

- stores genealogical and publication data.

Theme

- provides configurable publication policies.

Layout Engine

- computes publication layout.

Publication

- renders the final publication.

Subsystem responsibilities shall remain clearly separated throughout development.

---

# 8. Research Before Design

Before architectural decisions are made, sufficient research shall be conducted.

Research activities may include:

- literature review;
- evaluation of genealogy software;
- evaluation of graph-layout algorithms;
- evaluation of open-source libraries;
- prototype development;
- controlled experiments;
- comparative analysis.

Research findings shall be documented before architectural decisions are finalized.

---

# 9. Use of Existing Technologies

The Family Book project recognizes that many technical problems have already been solved by mature open-source software.

Whenever appropriate, the project shall evaluate existing technologies before considering custom implementation.

The successful adoption of an established GEDCOM parsing library during development of the Importer subsystem establishes this principle.

Potential future candidates include:

- graph libraries;
- routing libraries;
- graph algorithms;
- constraint solvers;
- PDF generation;
- SVG generation.

The adoption of any external component shall be supported by documented evaluation and experimentation.

---

# 10. Ownership of Core Intellectual Property

While mature technologies may be adopted for generic technical problems, the Family Book project retains ownership of its publication intelligence.

Examples include:

- genealogy graph construction;
- publication-oriented layout;
- routing strategy;
- pagination;
- theme interpretation;
- publication optimization;
- deterministic layout behaviour;
- cross-reference generation.

These represent the unique value of the Family Book project and shall remain under project control.

---

# 11. Development Roadmap

Development of the Layout Engine shall proceed through the following stages.

## Phase 0

Architectural Context

- review FB-0000;
- review the frozen database schema;
- review Theme subsystem;
- review Publication subsystem;
- identify architectural contracts.

---

## Phase 1

Research

- investigate existing algorithms;
- investigate existing software;
- evaluate external libraries;
- perform experiments;
- document findings.

---

## Phase 2

Architecture

- define subsystem architecture;
- define responsibilities;
- define interfaces;
- define data flow.

---

## Phase 3

Detailed Design

Prepare detailed specifications for:

- graph construction;
- coordinate assignment;
- routing;
- pagination;
- optimization;
- verification.

---

## Phase 4

Implementation

Production implementation begins only after the architecture and detailed specifications have been approved.

---

# 12. Documentation Strategy

The Layout Engine documentation shall be maintained in only two document series.

---

## 12.1 FB-7000 Series

The FB-7000 series contains the authoritative architectural and technical specifications of the Layout Engine.

These documents define the subsystem and serve as the primary reference for future implementation and maintenance.

The FB-7000 series includes, where appropriate:

- architectural definitions;
- subsystem responsibilities;
- interfaces;
- data structures;
- algorithms;
- design principles;
- implementation constraints;
- rationale for significant design decisions;
- references to supporting research.

The FB-7000 series represents the official design of the subsystem.

---

## 12.2 FB-R Series

The FB-R series contains supporting research conducted during the design phase.

These documents may include:

- literature reviews;
- evaluation of existing software;
- evaluation of open-source libraries;
- prototype experiments;
- benchmark results;
- comparative studies;
- rejected alternatives;
- technical observations.

Research documents support the architectural specifications but do not replace them.

Where appropriate, FB-7000 documents shall reference the relevant research documents that justify major architectural decisions.

---

## 12.3 Documentation Principle

The Layout Engine documentation shall be intentionally maintained as a small and coherent collection of documents.

No additional documentation series shall be introduced unless a future project phase demonstrates a clear and compelling need.

The objective is to maximize maintainability, traceability, and ease of navigation while minimizing documentation fragmentation.
---

# 13. Guiding Principles

The following principles govern all work related to the Layout Engine.

- Respect the frozen database schema.
- Respect subsystem boundaries.
- Keep the Layout Engine independent of rendering.
- Prefer simple and testable designs.
- Research before implementation.
- Reuse mature technologies whenever appropriate.
- Preserve deterministic behaviour.
- Maintain traceability between architecture, research, and implementation.

---

# 14. Immediate Next Step

The first activity of the Layout Engine project shall be an architectural analysis of **FB-0000**.

The objective is to extract every architectural constraint, responsibility, dependency, and interface relevant to the Layout Engine.

The resulting document will establish the architectural foundation for the FB-7000 series and ensure that future design work remains consistent with the overall Family Book architecture.