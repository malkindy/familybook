# FB-4000 — Import Subsystem Architecture

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of the Import Subsystem is to construct a valid Family Book project from genealogical information obtained from external sources.

The subsystem is responsible for acquiring external genealogical information, interpreting that information, translating it into the Family Book architectural model, and collaborating with the Database Subsystem to construct a complete and consistent Family Book project.

The Import Subsystem serves as the architectural bridge between external genealogy systems and the Family Book architecture.

It isolates external genealogy technologies from the remainder of the Family Book software, ensuring that the internal architecture remains independent of external data formats, software libraries, and implementation details.

---

## 1.2 Scope

The Import Subsystem is responsible for:

- acquiring genealogical information from external sources;
- interpreting externally supplied genealogy data;
- translating external genealogy concepts into the Family Book architectural model;
- validating imported information before it enters the Family Book project;
- coordinating the construction of a Family Book project through collaboration with the Database Subsystem; and
- reporting the progress and outcome of import operations.

The Import Subsystem is not responsible for:

- managing the project lifecycle;
- storing persistent project information;
- executing database operations;
- generating publications;
- determining document layout;
- applying publication themes; or
- exposing external genealogy implementation details to other Family Book subsystems.

---

## 1.3 Relationship to Other Specifications

This document defines the architecture of the Import Subsystem.

The subsystem collaborates with the Database Subsystem defined by the following specifications:

- FB-1300 — Project Component
- FB-1450 — Persistence Component
- FB-1500 — Contracts
- FB-1600 — Operations Component

The Import Subsystem shall communicate with the Database Subsystem exclusively through its published architectural interfaces and communication contracts.

The Import Subsystem shall remain independent of the internal implementation of the Database Subsystem.

Similarly, the Database Subsystem shall remain independent of the implementation details of external genealogy sources.

Together, these specifications establish the complete architectural pathway by which external genealogical information becomes a Family Book project.

# 2. Architectural Responsibility

## 2.1 Primary Responsibility

The Import Subsystem owns the transformation of externally supplied genealogical information into a valid Family Book project.

This responsibility begins when an external genealogy source is presented to the subsystem and ends when the information has been successfully incorporated into a Family Book project through the services provided by the Database Subsystem.

The Import Subsystem owns the transformation process.

It does not own the external source, nor does it own the persistent storage of the resulting project.

---

## 2.2 Responsibilities

The Import Subsystem is responsible for:

- acquiring genealogical information from supported external sources;
- validating that the supplied source can be processed;
- interpreting external genealogy information;
- translating external genealogy concepts into their Family Book equivalents;
- preserving genealogical information during translation;
- coordinating the creation of Family Book project information through the Database Subsystem;
- detecting and reporting import errors; and
- producing a complete and internally consistent Family Book project.

---

## 2.3 Non-Responsibilities

The Import Subsystem shall not be responsible for:

- defining the Family Book data model;
- managing project lifecycle;
- creating or maintaining database schemas;
- executing SQL statements;
- managing database transactions;
- generating publications;
- determining publication layout;
- applying visual themes;
- performing data presentation; or
- exposing external genealogy implementation details outside the subsystem.

These responsibilities belong to other architectural subsystems and shall remain outside the scope of the Import Subsystem.

---

## 2.4 Architectural Ownership

The Import Subsystem owns the translation between external genealogy models and the Family Book architectural model.

Translation includes the interpretation of external genealogy concepts, the preservation of genealogical meaning, and the construction of equivalent Family Book information.

Persistent storage of that information is explicitly owned by the Database Subsystem.

Accordingly, the Import Subsystem shall never perform persistence operations directly.

Instead, it shall collaborate with the Database Subsystem through its published interfaces and communication contracts.

---

## 2.5 Architectural Boundary

The Import Subsystem establishes the architectural boundary between external genealogy systems and the Family Book software.

External genealogy formats, parser libraries, and source-specific implementation details terminate at this boundary.

Beyond this boundary, all information shall be represented exclusively using Family Book architectural concepts and communication contracts.

This principle ensures that the remainder of the Family Book software remains completely independent of any specific genealogy source, file format, or third-party software library.

---

## 2.6 Architectural Goal

The architectural goal of the Import Subsystem is not merely to import genealogy data.

Its goal is to construct a complete, valid, and architecturally consistent Family Book project from externally supplied genealogical information while preserving the independence of both the Family Book architecture and the external genealogy technologies upon which the import process depends.

The successful completion of an import operation shall therefore be measured by the quality and consistency of the resulting Family Book project rather than by the successful parsing of an external genealogy file.

---

# 3. Architectural Collaboration

## 3.1 Overview

The Import Subsystem does not operate in isolation.

Its architectural purpose is fulfilled through collaboration with other Family Book subsystems while preserving clear ownership boundaries.

The Import Subsystem owns the interpretation and translation of external genealogical information.

The Database Subsystem owns the construction and persistence of the Family Book project.

This separation of responsibilities is fundamental to the Family Book architecture.

---

## 3.2 Collaboration with the Database Subsystem

The Import Subsystem collaborates with the Database Subsystem to construct a Family Book project.

The Import Subsystem supplies Family Book information through published communication contracts.

The Database Subsystem validates those requests, performs the required persistence operations, and maintains the integrity of the project database.

Neither subsystem assumes responsibilities owned by the other.

---

## 3.3 Communication Model

Communication between the Import Subsystem and the Database Subsystem shall occur exclusively through published architectural interfaces.

The Import Subsystem shall never access the project database directly.

Likewise, the Database Subsystem shall never interpret external genealogy information.

This communication model preserves the architectural independence of both subsystems.

```mermaid
graph LR

    External["External Genealogy Source"]

    Import["Import Subsystem"]

    Contracts["Database Contracts"]

    Operations["Operations"]

    Persistence["Persistence"]

    Database["Family Book Project"]

    External --> Import

    Import --> Contracts

    Contracts --> Operations

    Operations --> Persistence

    Persistence --> Database
```

**Figure 3-1 — Collaboration Between the Import and Database Subsystems**

The Import Subsystem collaborates with the Database Subsystem exclusively through published communication contracts.

The project database remains completely encapsulated within the Database Subsystem.

---

## 3.4 Collaboration Principles

The collaboration between the Import Subsystem and the Database Subsystem shall satisfy the following principles.

- Each subsystem owns one clearly defined architectural responsibility.
- Communication shall occur exclusively through published interfaces.
- Neither subsystem shall expose its internal implementation.
- Neither subsystem shall depend upon the implementation details of the other.
- Collaboration shall preserve subsystem independence.
- Architectural ownership shall remain explicit throughout every import operation.

These principles ensure that both subsystems may evolve independently without affecting the architectural stability of the Family Book software.

---

## 3.5 Collaboration with Future Subsystems

The Import Subsystem has no direct collaboration with the Publisher, Layout, or Theme subsystems.

Its sole architectural product is a complete and valid Family Book project.

Once project construction has been completed successfully, responsibility for subsequent processing passes to the appropriate Family Book subsystems.

This separation preserves the single responsibility of the Import Subsystem while allowing future subsystems to operate independently upon the completed project.

---

## 3.6 Architectural Independence

The Import Subsystem has been intentionally designed so that changes to external genealogy technologies have minimal impact upon the remainder of the Family Book architecture.

Similarly, changes to the Database Subsystem shall not require changes to external genealogy adapters provided that the published communication contracts remain stable.

This independence is one of the primary architectural objectives of the Family Book software and shall be preserved throughout its evolution.

## Architectural Principle — Independent Resource Lifecycles

The Family Book architecture distinguishes between internal resources and external resources.

Internal resources belong to the Family Book architecture and are managed by the subsystem that owns them.

External resources belong to external systems and are managed by the subsystem responsible for integrating those systems.

Accordingly:

- The Project Component owns the lifecycle of the Family Book project.
- The Import Subsystem owns the lifecycle of external genealogy sources.

These resource lifecycles are independent and shall remain independent throughout the architecture.

The Import Subsystem shall never manage the lifecycle of a Family Book project.

The Project Component shall never manage the lifecycle of an external genealogy source.

Each subsystem shall manage only the resources that fall within its architectural responsibility.

## 3.7 Resource Ownership

The Import Subsystem and the Database Subsystem each own the lifecycle of different resources.

The Database Subsystem owns the lifecycle of the Family Book project.

This includes the creation, opening, closing, and deletion of the project database, together with the management of its persistent information.

The Import Subsystem owns the lifecycle of external genealogy sources.

This includes locating, opening, validating, reading, and closing supported genealogy sources.

The ownership of these resources is completely independent.

The Database Subsystem shall remain unaware of external genealogy sources.

Similarly, the Import Subsystem shall remain unaware of the internal implementation of the Family Book project database.

This separation ensures that each subsystem manages only the resources for which it is architecturally responsible while collaborating through published interfaces.

---

# 4. Import Lifecycle

## 4.1 Overview

The Import Subsystem performs the controlled transformation of externally supplied genealogical information into a Family Book project.

This transformation follows a well-defined lifecycle consisting of successive architectural stages.

Each stage has one clearly defined objective and one architectural owner.

The completion of one stage provides the input for the next.

---

## 4.2 Import Lifecycle

The lifecycle of an import operation consists of the following stages.

1. Source Acquisition
2. Source Validation
3. Genealogy Interpretation
4. Architectural Translation
5. Project Construction
6. Import Verification
7. Import Completion

Each stage shall complete successfully before the next stage begins.

If any stage fails, the import operation shall terminate in a controlled manner.

---

## 4.3 Import Sequence

The architectural lifecycle of an import operation is illustrated below.

```mermaid
flowchart LR

    A["External Source"]

    B["Acquire"]

    C["Validate"]

    D["Interpret"]

    E["Translate"]

    F["Construct Project"]

    G["Verify"]

    H["Completed Project"]

    A --> B

    B --> C

    C --> D

    D --> E

    E --> F

    F --> G

    G --> H
```

**Figure 4-1 — Import Lifecycle**

The lifecycle illustrates the progressive transformation from external genealogy information into a completed Family Book project.

---

## 4.4 Stage Responsibilities

Each lifecycle stage owns one architectural responsibility.

| Stage | Responsibility |
|--------|----------------|
| Source Acquisition | Obtain genealogical information from an external source. |
| Source Validation | Verify that the source can be processed. |
| Genealogy Interpretation | Understand the genealogical meaning of the source information. |
| Architectural Translation | Convert genealogy concepts into the Family Book architectural model. |
| Project Construction | Collaborate with the Database Subsystem to build the project. |
| Import Verification | Verify that the resulting project is complete and internally consistent. |
| Import Completion | Report successful completion of the import operation. |

---

## 4.5 Failure Handling

Import operations shall fail in a controlled and predictable manner.

Whenever an error occurs:

- the current lifecycle stage shall terminate;
- the error shall be reported;
- no further lifecycle stages shall execute; and
- the Family Book project shall remain in a consistent state.

Failure handling shall preserve the integrity of both the Import Subsystem and the Database Subsystem.

---

## 4.6 Recovery

Recovery procedures are determined by the stage at which the import operation terminates.

Whenever practical, recovery shall allow the user to correct the identified problem and repeat the import operation without requiring architectural changes.

Recovery mechanisms shall never compromise the consistency of an existing Family Book project.

---

## 4.7 Completion Criteria

An import operation shall be considered complete only when all of the following conditions have been satisfied.

- The external genealogy source has been successfully interpreted.
- Genealogical information has been translated into the Family Book architectural model.
- The Database Subsystem has successfully constructed the Family Book project.
- Import verification has completed successfully.
- No architectural inconsistencies have been detected.

Successful completion therefore represents the construction of a valid Family Book project rather than merely the successful processing of an external genealogy source.

---

# 5. External Source Integration

## 5.1 Overview

The Import Subsystem acquires genealogical information from external sources.

External genealogy systems are not part of the Family Book architecture.

Accordingly, the Import Subsystem shall isolate all external technologies from the remainder of the Family Book software.

This isolation preserves the independence of the Family Book architecture while permitting support for multiple genealogy sources.

---

## 5.2 Architectural Boundary

The architectural boundary between external genealogy systems and the Family Book software is established at the point where external information is translated into the Family Book architectural model.

Beyond this boundary, no external genealogy concepts, software libraries, parser objects, or source-specific implementation details shall be visible.

The remainder of the Family Book architecture shall operate exclusively upon Family Book concepts.

```mermaid
graph LR

    External["External Genealogy Source"]

    Adapter["Source Adapter"]

    Import["Import Subsystem"]

    Database["Database Subsystem"]

    External --> Adapter

    Adapter --> Import

    Import --> Database
```

**Figure 5-1 — External Source Boundary**

The Source Adapter forms the architectural boundary between external genealogy technologies and the Family Book architecture.

---

## 5.3 Source Adapter

Every supported genealogy source shall be integrated through a dedicated Source Adapter.

A Source Adapter is responsible for:

- communicating with one external genealogy source;
- interpreting the external representation;
- exposing information required by the Import Subsystem; and
- isolating source-specific implementation details.

The Source Adapter shall not perform database operations.

The Source Adapter shall not construct a Family Book project.

Those responsibilities belong to the Import Subsystem and the Database Subsystem respectively.

---

## 5.4 Supported Sources

The architecture of the Import Subsystem is independent of any particular genealogy source.

Individual genealogy sources are introduced by implementing additional Source Adapters.

The addition of a new source shall not require architectural changes to the Import Subsystem or the Database Subsystem.

This architectural approach supports future extensibility while preserving subsystem stability.

---

## 5.5 Source Independence

The Import Subsystem shall not depend upon the internal implementation of any external genealogy software.

Likewise, the remainder of the Family Book architecture shall remain unaware of:

- genealogy file formats;
- parser libraries;
- external object models;
- external APIs; or
- source-specific implementation details.

This principle ensures that external software may evolve independently without affecting the internal Family Book architecture.

---

## 5.6 Technology Neutrality

The architectural design of the Import Subsystem intentionally avoids dependence upon any specific genealogy technology.

Although the initial implementation may support a particular genealogy source, the architecture itself remains technology neutral.

Support for additional genealogy sources shall be achieved by introducing new Source Adapters rather than modifying the architectural responsibilities of the Import Subsystem.

This approach preserves one of the fundamental principles established by the Family Book architecture: implementation technologies shall adapt to the architecture, not the architecture to the implementation technologies.

---

# 6. Architectural Principles

## 6.1 Overview

The architectural principles defined by this chapter govern the design, implementation, verification, and future evolution of the Import Subsystem.

These principles preserve subsystem independence, maintain clear ownership boundaries, and ensure consistent collaboration with the remainder of the Family Book architecture.

Every implementation of the Import Subsystem shall conform to these principles.

---

## 6.2 Principle 1 — External Source Ownership

The Import Subsystem owns the lifecycle of external genealogy sources.

This includes locating, opening, validating, reading, and closing supported genealogy sources.

The lifecycle of external sources shall remain entirely independent of the lifecycle of Family Book projects.

---

## 6.3 Principle 2 — Translation Without Persistence

The Import Subsystem is responsible for interpreting and translating external genealogy information.

It shall never perform persistent storage operations directly.

Persistent storage remains the exclusive responsibility of the Database Subsystem.

---

## 6.4 Principle 3 — Communication Through Published Interfaces

The Import Subsystem shall collaborate with the Database Subsystem exclusively through published architectural interfaces and communication contracts.

Direct access to the project database is prohibited.

This principle preserves subsystem independence and implementation encapsulation.

---

## 6.5 Principle 4 — Technology Isolation

External genealogy technologies shall remain isolated within the Import Subsystem.

No external parser objects, file formats, libraries, or source-specific implementation details shall become visible outside the architectural boundary of the subsystem.

The remainder of the Family Book architecture shall operate exclusively upon Family Book concepts.

---

## 6.6 Principle 5 — Source Independence

The architecture of the Import Subsystem shall remain independent of any particular genealogy source.

Support for additional genealogy sources shall be achieved by introducing new Source Adapters rather than modifying the architectural responsibilities of the subsystem.

This principle ensures that the architecture remains stable while implementation evolves.

---

## 6.7 Principle 6 — Preservation of Genealogical Information

The Import Subsystem shall preserve the meaning of genealogical information during translation.

Translation may change representation but shall not alter genealogical meaning.

Whenever equivalent representation exists within the Family Book architectural model, the translated information shall remain semantically equivalent to the original source.

---

## 6.8 Principle 7 — Architectural Ownership

The Import Subsystem owns only the responsibilities explicitly assigned to it.

Responsibilities belonging to the Database Subsystem, Publisher Subsystem, Layout Subsystem, Theme Subsystem, or any future subsystem shall remain outside the scope of the Import Subsystem.

Architectural ownership shall remain explicit and exclusive throughout the import process.

---

## 6.9 Principle 8 — Verification Before Completion

An import operation shall not be considered complete until the resulting Family Book project has been successfully verified.

Successful parsing of an external genealogy source alone does not constitute successful import.

The architectural objective of the Import Subsystem is the creation of a valid and consistent Family Book project through collaboration with the Database Subsystem.

---

# Appendix A — Import Lifecycle Scenarios

## A.1 Purpose

This appendix illustrates the collaboration between the Import Subsystem and the Database Subsystem during representative import operations.

The scenarios described herein demonstrate the architectural interaction between subsystems without prescribing implementation details.

They are intended to clarify subsystem responsibilities and ownership throughout the import process.

---

## A.2 Successful Import

The following sequence illustrates the successful import of genealogical information into an existing Family Book project.

```mermaid
sequenceDiagram

    participant User
    participant Import
    participant Adapter
    participant Operations
    participant Persistence

    User->>Import: Import Source

    Import->>Adapter: Open Source

    Adapter-->>Import: Source Ready

    Import->>Adapter: Read Genealogy

    Adapter-->>Import: Genealogical Information

    Import->>Operations: Persistence Requests

    Operations->>Persistence: Execute Requests

    Persistence-->>Operations: Success

    Operations-->>Import: Operation Results

    Import->>Adapter: Close Source

    Import-->>User: Import Completed
```

**Figure A-1 — Successful Import**

The Import Subsystem owns the lifecycle of the external source.

The Database Subsystem owns the persistence of the resulting Family Book project.

---

## A.3 Invalid Source

```mermaid
sequenceDiagram

    participant User
    participant Import
    participant Adapter

    User->>Import: Import Source

    Import->>Adapter: Open Source

    Adapter-->>Import: Invalid Source

    Import-->>User: Import Failed
```

**Figure A-2 — Invalid Source**

If the external source cannot be opened or validated, the import operation terminates before any interaction with the Database Subsystem occurs.

The existing Family Book project remains unchanged.

---

## A.4 Translation Failure

```mermaid
sequenceDiagram

    participant User
    participant Import
    participant Adapter

    User->>Import: Import Source

    Import->>Adapter: Read Source

    Adapter-->>Import: Invalid Genealogical Data

    Import->>Adapter: Close Source

    Import-->>User: Translation Failed
```

**Figure A-3 — Translation Failure**

Translation failures terminate the import operation in a controlled manner.

The external source is closed before the operation completes.

---

## A.5 Persistence Failure

```mermaid
sequenceDiagram

    participant Import
    participant Operations
    participant Persistence

    Import->>Operations: Persistence Request

    Operations->>Persistence: Execute

    Persistence-->>Operations: Failure

    Operations-->>Import: Failure

    Import-->>Import: Terminate Import
```

**Figure A-4 — Persistence Failure**

Failures reported by the Database Subsystem terminate the import operation.

The Import Subsystem shall not attempt to recover by performing persistence operations directly.

---

## A.6 Architectural Observations

The scenarios presented in this appendix demonstrate several recurring architectural characteristics.

- The Import Subsystem owns the external source.
- The Source Adapter owns source interpretation.
- The Database Subsystem owns persistent storage.
- Communication occurs exclusively through published interfaces.
- External technologies remain isolated within the Import Subsystem.
- The Family Book project remains architecturally independent of external genealogy technologies.

These scenarios confirm that the architectural principles established by FB-4000 are consistently applied throughout the import process.

---
