# FB-0000 — Family Book Architecture

**Status:** Draft

**Version:** 1.0

---

# Part I — Foundation

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to define the software architecture of the Family Book system.

This document establishes the architectural vision, engineering principles, subsystem organization, component responsibilities, ownership boundaries, communication model, dependency rules, and development methodology that govern the implementation, verification, maintenance, and long-term evolution of the Family Book software.

Unlike subsystem specifications, which define the architecture and implementation of individual components, this document defines the architectural framework within which every Family Book subsystem shall be designed, implemented, verified, and maintained.

This document serves as the supreme architectural reference for the Family Book project. Every architectural decision, subsystem specification, and software implementation shall conform to the principles established herein.

---

## 1.2 Scope

This document defines the software architecture of the Family Book system.

It establishes:

- the architectural vision of the project;
- the engineering philosophy that guides software development;
- the organization of the software into cooperating subsystems;
- the responsibilities and ownership of every subsystem;
- the communication model governing subsystem collaboration;
- the dependency rules that preserve subsystem independence;
- the methodology governing implementation and verification;
- the integration strategy for external software components; and
- the architectural constraints that preserve long-term maintainability.

Implementation details of individual subsystems are intentionally outside the scope of this document and are specified in their respective subsystem specifications.

---

## 1.3 Intended Audience

This document is intended for:

- software architects;
- software developers;
- project maintainers;
- future contributors; and
- reviewers responsible for architectural compliance.

Every contributor shall understand the principles established in this document before implementing, modifying, or extending any Family Book subsystem.

---

## 1.4 Relationship to Other Specifications

This document defines the architectural foundation upon which every Family Book specification is built.

Subsystem specifications inherit their architectural direction from this document and shall not redefine architectural principles already established herein.

Whenever a subsystem specification conflicts with this document, the architecture defined by this document shall prevail unless superseded by an approved architectural revision.

---

# 2. Architectural Vision

## 2.1 Vision Statement

The vision of the Family Book architecture is to establish a software platform whose long-term evolution is governed by architectural discipline rather than implementation complexity.

Family Book shall be developed as a collection of independent, cooperating subsystems, each responsible for one clearly defined architectural concern.

The architecture shall provide a stable foundation upon which new capabilities may be introduced without compromising the integrity of existing subsystems.

Every architectural decision shall strengthen subsystem independence, preserve clear ownership boundaries, and maintain the long-term consistency of the software.

---

## 2.2 Engineering Philosophy

The Family Book project adopts an architecture-first engineering philosophy.

Architectural design shall always precede implementation.

Responsibilities, ownership, subsystem boundaries, communication mechanisms, and verification strategies shall be established before software implementation begins.

Implementation is therefore regarded as the realization of an approved architectural design rather than the process through which the architecture is discovered.

Whenever implementation exposes architectural uncertainty, implementation shall pause until the uncertainty has been resolved through architectural review.

This philosophy ensures that implementation continuously follows the architecture instead of gradually redefining it.

---

## 2.3 Architectural Objectives

The Family Book architecture has been designed to achieve the following objectives.

- Establish clear architectural boundaries.
- Assign exclusive ownership to every architectural responsibility.
- Minimize coupling between subsystems.
- Maximize subsystem cohesion.
- Support incremental implementation.
- Support incremental verification.
- Preserve long-term maintainability.
- Isolate external software dependencies.
- Permit independent subsystem evolution.
- Provide a stable architectural foundation for future expansion.

---

## 2.4 Architectural Characteristics

The Family Book architecture is characterized by the following qualities.

### Clarity

Every subsystem has a clearly defined purpose and a well-defined architectural boundary.

### Simplicity

Architectural simplicity shall always be preferred over implementation convenience.

### Independence

Subsystems remain independent of each other's internal implementation.

### Stability

Public architectural interfaces are expected to remain stable throughout the lifetime of the project.

### Extensibility

New functionality shall be introduced by extending the architecture rather than modifying existing subsystem responsibilities.

### Verifiability

Every implementation increment shall be independently verifiable before further development proceeds.

---

## 2.5 Architectural Success Criteria

The architecture shall be considered successful when it satisfies the following conditions.

- Every architectural responsibility has one clearly defined owner.
- Every subsystem can be understood independently.
- Subsystems collaborate without exposing internal implementation details.
- External software dependencies remain isolated from the Family Book domain.
- New capabilities can be added without introducing architectural instability.
- Architectural consistency is preserved throughout the lifetime of the project.

---

# 3. Architectural Principles

The Family Book architecture is governed by a set of fundamental principles.

These principles define the rules upon which the architecture has been designed and against which every future architectural decision shall be evaluated.

Compliance with these principles is mandatory for every subsystem within the Family Book software.

---

## 3.1 Single Responsibility

Every subsystem shall own one clearly defined primary architectural responsibility.

A subsystem shall not assume responsibilities that belong to another subsystem, nor shall multiple subsystems share ownership of the same architectural concern.

This principle establishes clear subsystem boundaries and minimizes architectural ambiguity.

---

## 3.2 Exclusive Ownership

Every architectural responsibility shall have exactly one owner.

Ownership shall remain explicit throughout the software architecture.

Whenever uncertainty exists regarding ownership, implementation shall pause until ownership has been determined through architectural review.

Clear ownership eliminates duplicated responsibilities and prevents architectural erosion as the software evolves.

---

## 3.3 Separation of Concerns

Each subsystem shall address one specific concern within the overall software architecture.

Business responsibilities, persistence, presentation, publication, document layout, and external integration shall remain independent architectural concerns.

Implementation shall preserve this separation at all times.

---

## 3.4 Published Contracts

Subsystems shall collaborate exclusively through published contracts.

Contracts define the public language through which architectural collaboration occurs.

Internal implementation details shall never become part of a subsystem's public interface.

This principle enables independent subsystem evolution while maintaining architectural stability.

---

## 3.5 Information Hiding

Implementation details are private to the subsystem that owns them.

Algorithms, data structures, storage mechanisms, third-party libraries, and implementation techniques shall remain invisible outside their owning subsystem.

Subsystem collaboration shall depend only upon published interfaces and documented contracts.

---

## 3.6 Stable Public Interfaces

Every subsystem shall expose a stable public interface.

Public interfaces are considered architectural commitments and therefore evolve only through deliberate architectural review.

Internal implementation may evolve continuously without affecting collaborating subsystems.

---

## 3.7 Incremental Development

The Family Book software shall be developed incrementally.

Each implementation increment shall introduce one complete architectural improvement that can be independently understood, implemented, and verified.

Large-scale implementation without intermediate validation is inconsistent with the engineering methodology of the project.

---

## 3.8 Immediate Verification

Every implementation increment shall be verified immediately following its completion.

Verification is considered part of implementation rather than a separate development phase.

Development shall not continue until the current implementation increment has been successfully verified.

This principle ensures that architectural correctness is continuously maintained throughout the lifetime of the project.

---

## 3.9 Architectural Stability

Architectural principles shall remain stable throughout the lifetime of the Family Book project.

Implementation is expected to evolve.

Architecture shall evolve only through deliberate review supported by documented engineering justification.

This principle preserves long-term consistency while allowing controlled architectural evolution when genuinely required.

---

# 4. Architectural Laws

The Family Book architecture is governed by a set of mandatory architectural laws.

Unlike architectural principles, which describe the philosophy of the architecture, architectural laws define mandatory rules that every subsystem shall obey.

Violation of an architectural law constitutes an architectural defect and shall be corrected before implementation proceeds.

These laws exist to preserve the integrity, consistency, and long-term maintainability of the Family Book software.

---

## Law 1 — Single Ownership

Every architectural responsibility shall have exactly one owner.

Ownership shall never be shared between multiple subsystems.

---

## Law 2 — Defined Responsibilities

Every subsystem shall have one clearly defined primary responsibility.

Subsystems shall neither duplicate nor inherit the responsibilities of other subsystems.

---

## Law 3 — Published Collaboration

Subsystems shall collaborate exclusively through published interfaces and communication contracts.

Internal implementation details shall never be exposed outside the owning subsystem.

---

## Law 4 — Information Hiding

Implementation details belong exclusively to the subsystem that owns them.

Other subsystems shall depend only upon published behavior and never upon implementation.

---

## Law 5 — Architectural Isolation

Subsystems shall remain architecturally independent.

Changes within one subsystem shall not require modifications to unrelated subsystems.

Whenever such dependencies appear, the architecture shall be reviewed before implementation continues.

---

## Law 6 — Controlled Dependencies

Subsystem dependencies shall always follow the architectural dependency model defined by this document.

Circular dependencies between subsystems are prohibited.

Subsystems shall never bypass established architectural layers.

---

## Law 7 — Exclusive Persistence

Persistent project data shall be accessed exclusively through the Database Subsystem.

No subsystem outside the Database Subsystem shall directly manipulate the project database.

---

## Law 8 — External Software Isolation

External software libraries, frameworks, and services shall be isolated behind dedicated adapter components.

Knowledge of external software shall not propagate beyond the subsystem responsible for that integration.

This law preserves the independence of the Family Book architecture from third-party software.

---

## Law 9 — Incremental Verification

Every implementation increment shall be immediately verified.

Verification shall demonstrate that the implementation satisfies both its subsystem specification and the architectural laws defined by this document.

Implementation shall not continue until verification has been successfully completed.

---

## Law 10 — Architectural Compliance

Every subsystem specification shall demonstrate compliance with the architectural principles and architectural laws established by this document.

Architectural compliance shall be verified before implementation begins.

Whenever implementation reveals a conflict with the architecture, the conflict shall be resolved through architectural review rather than implementation compromise.

---

# Part II — System Architecture

---

# 5. Architectural Overview

## 5.1 Overview

The Family Book software is organized as a collection of independent architectural subsystems that cooperate to transform genealogical information into a professionally published family book.

Each subsystem performs one clearly defined architectural responsibility and collaborates with other subsystems exclusively through published interfaces and communication contracts.

The architecture intentionally separates business responsibilities from implementation responsibilities, allowing each subsystem to evolve independently while preserving the stability of the software as a whole.

This organization provides a clear architectural structure that is easy to understand, straightforward to verify, and capable of supporting long-term software evolution.

---

## 5.2 Architectural Composition

The Family Book architecture is composed of cooperating subsystems rather than a single monolithic application.

Each subsystem exists to solve one architectural concern.

Collectively, these subsystems provide all functionality required to import genealogical information, manage project data, generate publications, and produce professionally formatted family books.

The principal architectural subsystems are:

| Subsystem | Primary Responsibility |
|-----------|------------------------|
| Importer | Acquire and interpret external genealogical information. |
| Database | Store, validate, and manage Family Book project data. |
| Publisher | Generate the final family book publication. |
| Layout | Organize the physical structure of the publication. |
| Theme | Define the visual appearance of the publication. |

Future versions of the software may introduce additional subsystems.

Every new subsystem shall conform to the architectural principles and laws established by this document.

---

## 5.3 High-Level System Architecture

```mermaid
graph TD

    FB["Family Book"]

    FB --> Importer
    FB --> Database
    FB --> Publisher
    FB --> Layout
    FB --> Theme

    Database --> Project
    Database --> Operations
    Database --> Contracts
    Database --> Persistence

    Persistence --> SQLite["Project Database"]
```

**Figure 5-1 — High-Level Family Book Architecture**

Figure 5-1 illustrates the primary architectural organization of the Family Book software.

Each major subsystem performs one specialized responsibility while remaining independent of the internal implementation of every other subsystem.

This separation of responsibilities establishes the architectural foundation upon which the remainder of the software is constructed.

---

## 5.4 Architectural Layering

Although implemented as cooperating subsystems, the Family Book architecture naturally forms a layered software system.

Each architectural layer depends only upon the services provided by the layer immediately beneath it.

No layer is permitted to bypass another architectural layer.

This restriction preserves subsystem independence and prevents architectural coupling.

```mermaid
graph TD

    Presentation["Presentation Layer"]

    Services["Application Services"]

    Database["Database Subsystem"]

    Storage["Persistent Storage"]

    Presentation --> Services
    Services --> Database
    Database --> Storage
```

**Figure 5-2 — Architectural Layers**

The layered organization ensures that implementation details remain localized within the subsystem that owns them.

Higher architectural layers remain independent of storage implementation, while lower layers remain independent of presentation concerns.

---

## 5.5 Architectural Characteristics

The Family Book architecture exhibits the following fundamental characteristics.

- High cohesion within every subsystem.
- Low coupling between cooperating subsystems.
- Clearly defined ownership boundaries.
- Stable public interfaces.
- Explicit communication contracts.
- Independent subsystem implementation.
- Independent subsystem verification.
- Long-term architectural stability.
- Incremental extensibility.

These characteristics are intentional architectural objectives and shall be preserved throughout the lifetime of the project.

---

# 6. Architectural Subsystems

## 6.1 Introduction

The Family Book architecture is composed of a set of independent architectural subsystems.

Each subsystem is responsible for one specific architectural concern and collaborates with the remainder of the software through well-defined interfaces and published contracts.

No subsystem exists in isolation. Together, the subsystems form a complete software system while preserving their individual architectural independence.

The following sections introduce each subsystem and summarize its primary architectural responsibility.

Detailed subsystem specifications are provided in their respective architecture documents.

---

## 6.2 Project Subsystem

The Project Subsystem is responsible for the lifecycle management of Family Book projects.

Its responsibilities include creating, opening, closing, and deleting Family Book projects.

The Project Subsystem does not manage genealogy, persistence, publication, or business logic.

Its sole responsibility is the management of project lifecycle and project sessions.

---

## 6.3 Database Subsystem

The Database Subsystem is responsible for managing the persistent information contained within a Family Book project.

Rather than exposing a database directly, the subsystem provides a collection of architectural services through which the remainder of the software accesses persistent information.

The Database Subsystem owns the persistence architecture, the communication contracts, the execution of persistence operations, and the physical project database.

No subsystem outside the Database Subsystem shall directly manipulate persistent project data.

---

## 6.4 Import Subsystem

The Import Subsystem is responsible for acquiring genealogical information from external sources and translating that information into the architectural model used by Family Book.

The Import Subsystem owns the interpretation of external genealogy formats and the interaction with external genealogy libraries.

The subsystem does not own persistent storage.

Instead, it collaborates with the Database Subsystem through published contracts and architectural services.

---

## 6.5 Publisher Subsystem

The Publisher Subsystem is responsible for transforming stored Family Book information into the final publication.

It owns publication generation, publication sequencing, and the coordination of publication content.

The Publisher Subsystem remains independent of genealogy import, project management, and database implementation.

---

## 6.6 Layout Subsystem

The Layout Subsystem is responsible for the physical organization of the publication.

It determines the arrangement of publication elements, pagination, spacing, and page composition.

Layout decisions are independent of publication content and visual styling.

---

## 6.7 Theme Subsystem

The Theme Subsystem is responsible for the visual appearance of the publication.

Its responsibilities include typography, colors, decorative elements, graphical styling, and overall presentation.

The Theme Subsystem does not influence publication structure or publication content.

---

## 6.8 Subsystem Collaboration

Although each subsystem owns one primary architectural responsibility, no subsystem operates independently of the remainder of the software.

Subsystem collaboration occurs exclusively through published interfaces and communication contracts.

Implementation details remain private to the owning subsystem.

This collaboration model preserves subsystem independence while allowing the software to operate as a unified architectural system.

---

## 6.9 Subsystem Evolution

The Family Book architecture is designed to accommodate future subsystem expansion.

New capabilities shall normally be introduced through new subsystems rather than by expanding the responsibilities of existing ones.

Every new subsystem shall:

- define one primary architectural responsibility;
- establish explicit ownership boundaries;
- expose stable public interfaces;
- communicate through published contracts; and
- comply with the architectural principles and laws established by this document.

This strategy preserves the long-term clarity and maintainability of the Family Book architecture.

---

# 7. Component Architecture

## 7.1 Overview

Each Family Book subsystem is internally organized as a collection of cooperating components.

Components provide a finer level of architectural decomposition while preserving the responsibility and ownership established by their parent subsystem.

Like subsystems, every component owns one clearly defined responsibility and collaborates with other components exclusively through published interfaces.

Component decomposition exists to improve clarity, maintainability, independent verification, and long-term extensibility.

---

## 7.2 Component Responsibilities

Each component shall satisfy the following architectural requirements.

- Own one clearly defined responsibility.
- Expose a stable public interface.
- Hide all implementation details.
- Collaborate only through published interfaces.
- Remain independently understandable.
- Remain independently verifiable.

These requirements apply uniformly to every component within the Family Book architecture.

---

## 7.3 Component Collaboration

Components within the same subsystem collaborate to accomplish the responsibilities of that subsystem.

Component collaboration shall remain internal to the subsystem.

Communication with components belonging to other subsystems is prohibited.

Subsystem collaboration shall always occur through the subsystem's published public interface rather than through its internal components.

This distinction preserves subsystem encapsulation and prevents architectural coupling.

---

## 7.4 Component Ownership

Every component owns one architectural responsibility.

Responsibility ownership shall be explicit and exclusive.

A component shall neither duplicate nor assume the responsibilities of another component.

Whenever uncertainty exists regarding component ownership, implementation shall pause until ownership has been established through architectural review.

---

## 7.5 Database Subsystem Components

The Database Subsystem illustrates the architectural decomposition adopted throughout the Family Book software.

It consists of a collection of cooperating components, each responsible for one specific architectural concern.

```mermaid
graph TD

    Database["Database Subsystem"]

    Database --> Project
    Database --> Operations
    Database --> Contracts
    Database --> Persistence

    Project --> Persistence
    Operations --> Persistence
    Operations --> Contracts
```

**Figure 7-1 — Database Subsystem Components**

The Database Subsystem demonstrates the architectural principles established by this document.

Each component owns one clearly defined responsibility while collaborating through stable interfaces.

No component assumes the responsibilities of another component.

---

## 7.6 Component Independence

Component independence is achieved by limiting component knowledge to published interfaces.

A component shall never depend upon the internal implementation of another component.

Instead, every dependency shall terminate at a stable public interface.

This approach allows components to evolve independently while preserving the stability of the subsystem as a whole.

---

## 7.7 Component Evolution

Components may evolve throughout the lifetime of the software.

Internal implementation may change without affecting collaborating components provided that published interfaces remain stable.

When additional responsibilities become necessary, new components should normally be introduced rather than expanding the responsibilities of existing components.

This strategy preserves architectural clarity while supporting controlled software evolution.

---

# 8. Component Communication

## 8.1 Overview

The Family Book architecture is founded upon controlled communication between independent architectural components.

Components do not collaborate through shared implementation.

Instead, collaboration occurs through well-defined public interfaces and published communication contracts.

This communication model minimizes coupling, preserves subsystem independence, and allows components to evolve without affecting the remainder of the software.

---

## 8.2 Communication Principles

Component communication shall comply with the following principles.

- Communication shall occur only through published interfaces.
- Components shall never expose internal implementation details.
- Communication shall be explicit rather than implicit.
- Components shall remain independent of the internal implementation of collaborating components.
- Every communication path shall be intentional and architecturally justified.

These principles apply uniformly throughout the Family Book architecture.

---

## 8.3 Communication Through Services

Components provide services.

Collaborating components request those services through the component's published public interface.

A component shall never manipulate another component's internal state directly.

This service-oriented communication model preserves encapsulation while encouraging subsystem collaboration.

---

## 8.4 Communication Through Contracts

Whenever information must pass between architectural components, that information shall be represented by published communication contracts.

Contracts define the structure, meaning, and intent of the information being exchanged.

Contracts represent the official communication language of the Family Book architecture.

Because contracts are independent of implementation, both communicating components remain free to evolve independently provided that the contract itself remains stable.

---

## 8.5 Communication Flow

The following diagram illustrates the general communication model adopted throughout the Family Book software.

```mermaid
sequenceDiagram

    participant Client
    participant Service
    participant Contracts
    participant Implementation

    Client->>Service: Request
    Service->>Contracts: Validate Contract
    Service->>Implementation: Execute Operation
    Implementation-->>Service: Result
    Service-->>Client: Response
```

**Figure 8-1 — General Component Communication**

The client collaborates with a service through its published interface.

The service validates the communication contract before delegating implementation to the component responsible for the requested operation.

The client remains unaware of the implementation used to satisfy the request.

---

## 8.6 Database Communication Model

The Database Subsystem provides a practical example of the communication model adopted throughout the Family Book architecture.

```mermaid
sequenceDiagram

    participant Client
    participant Operations
    participant Persistence
    participant SQLite

    Client->>Operations: Persistence Request
    Operations->>Persistence: Execute Request
    Persistence->>SQLite: Database Operation
    SQLite-->>Persistence: Result
    Persistence-->>Operations: Operation Result
    Operations-->>Client: Operation Result
```

**Figure 8-2 — Database Communication Model**

The client communicates with the Database Subsystem through the Operations Component.

The Operations Component coordinates execution while the Persistence Component owns database interaction.

The client remains completely unaware of database implementation details.

---

## 8.7 Communication Boundaries

Communication boundaries shall be respected throughout the software.

A component shall never bypass another component in order to access implementation details directly.

Similarly, a subsystem shall never communicate directly with the internal components of another subsystem.

Respecting communication boundaries preserves subsystem independence and prevents architectural coupling.

---

## 8.8 Communication Evolution

Communication contracts are expected to remain significantly more stable than component implementations.

Whenever implementation evolves, existing contracts should remain unchanged whenever practical.

When contract evolution becomes necessary, it shall occur through deliberate architectural review to preserve compatibility between collaborating subsystems.

This approach enables long-term architectural stability while allowing implementation to evolve continuously.

---

# 9. Architectural Dependency Model

## 9.1 Overview

The Family Book architecture defines a controlled dependency model that governs the relationships between subsystems and components.

Dependencies establish how software elements collaborate while preserving architectural independence.

Every dependency shall be intentional, explicitly defined, and justified by the architectural responsibilities of the participating subsystems.

The dependency model exists to prevent uncontrolled coupling and preserve the long-term maintainability of the software.

---

## 9.2 Dependency Direction

Dependencies shall always point toward the subsystem that provides a service.

A subsystem may depend upon the published interface of another subsystem but shall never depend upon its internal implementation.

Dependency relationships shall remain unidirectional.

Circular dependencies are prohibited throughout the Family Book architecture.

---

## 9.3 Dependency Rules

Every architectural dependency shall satisfy the following rules.

- Dependencies shall exist only through published interfaces.
- Dependencies shall never expose implementation details.
- Dependencies shall be unidirectional.
- Dependencies shall remain minimal.
- Dependencies shall support independent subsystem evolution.
- Dependencies shall preserve architectural boundaries.

These rules apply equally to subsystem dependencies and component dependencies.

---

## 9.4 Dependency Ownership

The provider of a service owns the implementation.

The consumer of a service owns only the dependency upon the published interface.

This distinction is fundamental.

Ownership of a dependency shall never imply ownership of the implementation.

Consequently, implementation changes remain local to the subsystem that owns them.

---

## 9.5 Dependency Hierarchy

The Family Book architecture establishes a hierarchy of dependencies.

Higher architectural layers depend upon lower architectural layers through published interfaces.

Lower architectural layers shall never depend upon higher layers.

This dependency hierarchy preserves architectural stability and prevents cyclic relationships.

```mermaid
graph TD

    Presentation --> Publisher

    Publisher --> Database

    Importer --> Database

    Database --> SQLite

```

**Figure 9-1 — Simplified Architectural Dependency Hierarchy**

The dependency hierarchy illustrates the permitted direction of architectural dependencies.

Information flows downward through published interfaces while implementation details remain encapsulated within the subsystem that owns them.

---

## 9.6 External Dependencies

Dependencies upon third-party software shall be isolated within the subsystem responsible for external integration.

Knowledge of external libraries shall not propagate beyond the subsystem that owns the integration.

This rule protects the Family Book architecture from changes in external software while allowing external components to evolve independently.

The recent integration of the GEDCOM parser is an example of this architectural principle.

The Import Subsystem owns all interaction with the parser.

No other subsystem depends directly upon the parser or its implementation.

---

## 9.7 Dependency Verification

Architectural dependencies shall be verified during implementation.

Verification shall confirm that:

- dependencies follow the approved architectural hierarchy;
- subsystem boundaries remain intact;
- implementation details remain encapsulated;
- circular dependencies have not been introduced; and
- architectural ownership has been preserved.

Dependency verification forms part of the incremental verification methodology adopted throughout the Family Book project.

---

## 9.8 Architectural Integrity

The dependency model defined by this chapter is one of the primary mechanisms by which the Family Book architecture preserves its integrity.

As the software evolves, new dependencies shall conform to the architectural rules established by this document.

Whenever a proposed dependency violates these rules, the architecture shall be reviewed before implementation proceeds.

Architectural integrity shall always take precedence over implementation convenience.

---

# 10. Architectural Communication Patterns

## 10.1 Overview

Architectural communication within the Family Book software follows a small number of well-defined communication patterns.

Standardizing communication improves consistency, simplifies subsystem integration, and reduces architectural complexity.

Every collaboration between subsystems shall follow one of the communication patterns defined by this chapter.

---

## 10.2 Service Request Pattern

The Service Request Pattern is the primary communication mechanism within the Family Book architecture.

A client requests a service from another subsystem through its published interface.

The receiving subsystem assumes complete responsibility for validating the request, coordinating execution, and returning the result.

The client remains unaware of the internal implementation used to satisfy the request.

```mermaid
sequenceDiagram

    participant Client
    participant Service

    Client->>Service: Service Request
    Service-->>Client: Service Result
```

**Figure 10-1 — Service Request Pattern**

This pattern forms the foundation of collaboration throughout the Family Book software.

---

## 10.3 Request–Contract Pattern

Whenever structured information is exchanged between subsystems, communication shall occur through published contracts.

A request contract defines the information required to perform an operation.

The receiving subsystem validates the contract before execution begins.

This pattern ensures that subsystem communication remains explicit, stable, and independent of implementation.

```mermaid
sequenceDiagram

    participant Client
    participant Contract
    participant Service

    Client->>Contract: Populate Request
    Client->>Service: Submit Request
    Service->>Contract: Validate
    Service-->>Client: Result
```

**Figure 10-2 — Request–Contract Pattern**

---

## 10.4 Delegation Pattern

Subsystems may internally delegate responsibilities to specialized architectural components.

Delegation occurs entirely within subsystem boundaries.

The client remains unaware that delegation has taken place.

This pattern allows subsystem implementations to remain modular while presenting a single public interface to collaborating subsystems.

---

## 10.5 Verification Pattern

The Family Book architecture adopts immediate verification as an integral part of implementation.

Every implementation increment shall be accompanied by an independent verification program that exercises the newly implemented capability.

Verification programs simulate collaboration with architectural elements that have not yet been implemented.

This approach permits architectural progress while maintaining continuous confidence in software correctness.

---

## 10.6 External Adapter Pattern

Communication with external software shall always occur through dedicated adapter components.

Adapter components translate between external software models and the internal architectural model of the Family Book software.

External software shall never become visible outside the subsystem responsible for the integration.

This pattern protects the architecture from changes in third-party software while preserving subsystem independence.

The integration of the GEDCOM parser follows this architectural pattern.

---

## 10.7 Architectural Pattern Selection

The communication patterns defined by this chapter are intended to cover the majority of interactions within the Family Book software.

Whenever new communication requirements arise, existing patterns should be reused whenever possible.

New communication patterns shall be introduced only when existing patterns cannot adequately satisfy the architectural requirement.

This approach preserves consistency throughout the architecture and reduces unnecessary architectural variation.

---

# 11. Architectural Development Methodology

## 11.1 Overview

The Family Book project adopts an architecture-driven development methodology.

Implementation is guided by approved architectural specifications rather than by exploratory programming.

Every implementation activity shall be traceable to an architectural decision documented within the Family Book specification set.

This methodology ensures that software development remains disciplined, predictable, and consistent throughout the lifetime of the project.

---

## 11.2 Specification Before Implementation

No implementation shall begin without an approved specification.

Every subsystem, component, communication contract, and architectural service shall first be described by an appropriate specification document.

Implementation is regarded as the realization of an approved design rather than the process through which the design is created.

This approach significantly reduces architectural rework and preserves consistency across the software.

---

## 11.3 Incremental Development

Implementation shall proceed in small, independently verifiable increments.

Each increment shall introduce one complete architectural capability.

An increment shall never leave the software in a partially implemented or architecturally inconsistent state.

Whenever practical, each increment should represent a meaningful architectural milestone that can be understood independently of future work.

---

## 11.4 Immediate Verification

Every implementation increment shall be accompanied by an independent verification program.

Verification shall demonstrate that the newly implemented capability behaves according to its specification and integrates correctly with the existing architecture.

Verification programs may simulate architectural components that have not yet been implemented.

This methodology permits architectural progress without requiring the entire software system to be complete.

---

## 11.5 Increment Completion Criteria

An implementation increment shall not be considered complete until all of the following conditions have been satisfied.

- The implementation conforms to its specification.
- The implementation satisfies the architectural principles established by this document.
- Verification has been successfully completed.
- No architectural violations have been identified.
- The software remains in a stable and executable state.

Only after these conditions have been satisfied may implementation proceed to the next architectural increment.

---

## 11.6 Architectural Review

Architectural review is performed whenever implementation reveals uncertainty regarding architectural ownership, subsystem responsibilities, communication patterns, or dependency relationships.

Architectural review exists to preserve the integrity of the software rather than to evaluate implementation quality.

Whenever uncertainty exists, architectural clarification shall always precede implementation.

---

## 11.7 Evolution Through Refinement

The Family Book architecture is expected to evolve throughout the lifetime of the project.

Architectural evolution shall occur through refinement rather than replacement.

Existing architectural principles shall remain stable whenever practical.

New capabilities shall normally be introduced through additional architectural elements rather than by redefining established responsibilities.

This approach minimizes architectural disruption while supporting continuous software growth.

---

## 11.8 Documentation Synchronization

Architectural documentation and implementation shall remain synchronized throughout the development process.

Whenever an approved architectural decision changes, the corresponding specification shall be updated before implementation proceeds.

Similarly, implementation shall never intentionally diverge from the approved architectural specifications.

Maintaining synchronization between documentation and implementation ensures that the Family Book specification set remains the authoritative description of the software architecture.

---

# 12. Architectural Governance

## 12.1 Overview

Architectural governance defines the processes by which the Family Book architecture is preserved throughout the lifetime of the project.

Its purpose is to ensure that architectural consistency is maintained as the software evolves and that implementation continues to conform to the approved architectural specifications.

Architectural governance applies equally to new development, architectural enhancements, and maintenance activities.

---

## 12.2 Architectural Authority

The Family Book specification set constitutes the authoritative definition of the software architecture.

Implementation shall conform to the approved specifications.

Whenever implementation and documentation differ, the discrepancy shall be resolved through architectural review before implementation proceeds.

Architectural decisions shall never be established solely through implementation.

---

## 12.3 Responsibility for Architectural Integrity

Architectural integrity is the responsibility of every contributor to the Family Book project.

Every contributor shall:

- understand the architectural principles established by this document;
- preserve subsystem boundaries;
- respect architectural ownership;
- avoid unnecessary coupling;
- report architectural inconsistencies when discovered; and
- participate in maintaining the long-term consistency of the software.

Architectural quality is therefore regarded as a shared engineering responsibility.

---

## 12.4 Architectural Compliance

Every architectural contribution shall be evaluated for compliance with this document.

Compliance includes, but is not limited to, verification that:

- subsystem responsibilities remain clearly defined;
- ownership boundaries have been preserved;
- communication follows published interfaces;
- dependency rules have not been violated;
- implementation details remain encapsulated; and
- new functionality integrates consistently with the existing architecture.

Architectural compliance shall be established before implementation is considered complete.

---

## 12.5 Architectural Change Management

Architectural change shall be performed deliberately and systematically.

Every proposed architectural change shall identify:

- the motivation for the change;
- the architectural elements affected;
- the expected benefits;
- the potential architectural risks; and
- the impact upon existing subsystem specifications.

Architectural changes shall preserve compatibility with existing architectural principles whenever practical.

---

## 12.6 Long-Term Architectural Stability

The Family Book architecture has been designed with the expectation that it will evolve over many years.

For this reason, architectural stability shall be considered a primary engineering objective.

Implementation techniques, programming languages, external libraries, and supporting technologies may evolve over time.

The architectural principles, ownership model, communication philosophy, and subsystem organization established by this document are intended to remain substantially stable throughout the lifetime of the project.

---

## 12.7 Concluding Statement

The Family Book architecture establishes the engineering foundation upon which every subsystem, component, and future capability of the software is built.

By defining clear ownership, stable communication, disciplined implementation practices, and controlled architectural evolution, the architecture provides a framework within which the software may continue to grow without sacrificing clarity, maintainability, or engineering quality.

The principles and rules established by this document shall guide every future architectural decision and shall remain the reference against which the software architecture is evaluated throughout the lifetime of the Family Book project.

---

# Appendix A — Architectural Terminology

This appendix defines the architectural terminology used throughout the Family Book specification set.

The definitions provided herein establish a common architectural vocabulary and shall be used consistently across all Family Book specifications.

---

## A.1 Architecture

The overall organization of the Family Book software, including its subsystems, components, responsibilities, ownership model, communication mechanisms, dependency relationships, and governing principles.

Architecture defines how the software is organized rather than how individual features are implemented.

---

## A.2 Subsystem

A major architectural unit responsible for one primary functional area within the Family Book software.

A subsystem owns one clearly defined architectural responsibility and collaborates with other subsystems exclusively through published interfaces.

Examples include the Import Subsystem, Database Subsystem, Publisher Subsystem, Layout Subsystem, and Theme Subsystem.

---

## A.3 Component

A logical architectural unit that exists within a subsystem.

Components divide the responsibilities of a subsystem into smaller, cooperating architectural elements while preserving the subsystem's external interface.

Components are internal implementation units and are not directly visible outside their owning subsystem.

---

## A.4 Responsibility

A well-defined architectural concern assigned exclusively to one subsystem or component.

Responsibilities define what an architectural element owns and what it is expected to accomplish.

---

## A.5 Ownership

The exclusive authority and accountability for an architectural responsibility.

Ownership implies that only the owning subsystem or component may implement, modify, or manage that responsibility.

---

## A.6 Contract

A published definition describing the information exchanged between collaborating architectural elements.

Contracts represent the official communication language of the Family Book architecture.

Contracts are independent of implementation.

---

## A.7 Public Interface

The collection of services intentionally exposed by a subsystem or component for use by collaborating architectural elements.

Public interfaces define what a subsystem offers without revealing how those services are implemented.

---

## A.8 Dependency

A relationship in which one architectural element relies upon the published services of another.

Dependencies shall always terminate at published interfaces and shall never expose implementation details.

---

## A.9 Verification

The process of demonstrating that an implementation satisfies both its specification and the architectural rules established by the Family Book architecture.

Verification is performed immediately after every implementation increment.

---

## A.10 Increment

A complete, independently verifiable implementation step that introduces one coherent architectural capability.

An increment is considered complete only after successful verification.

---

# Appendix B — Document Relationships

This document establishes the architectural foundation for the Family Book specification set.

The specifications derived from this document include, but are not limited to:

| Specification | Purpose |
|--------------|---------|
| FB-1300 | Project Component Architecture |
| FB-1450 | Persistence Component Architecture |
| FB-1500 | Contracts Architecture |
| FB-1600 | Operations Component Architecture |
| FB-18xx Series | Operation Catalog Specifications |
| Future Subsystem Specifications | Architectural realization of additional Family Book subsystems |

Every specification within the Family Book project shall conform to the architectural principles established by this document.

---

# End of Document

# Appendix A — Architectural Terminology

## A.1 Purpose

This appendix establishes the official architectural vocabulary used throughout the Family Book specification set.

The purpose of these definitions is to ensure that architectural terminology is interpreted consistently across all specifications, implementation documents, verification programs, and future project discussions.

Unless explicitly stated otherwise, the definitions contained in this appendix shall apply to every Family Book specification.

---

## A.2 Architecture

The complete structural organization of the Family Book software.

Architecture defines how the software is organized into cooperating subsystems, how responsibilities are assigned, how communication occurs, and how long-term software evolution is controlled.

Architecture is independent of programming language, implementation techniques, and external technologies.

---

## A.3 Subsystem

A major architectural unit responsible for one primary concern within the Family Book software.

A subsystem owns one clearly defined responsibility and collaborates with other subsystems exclusively through published interfaces.

Examples include the Import Subsystem, Database Subsystem, Publisher Subsystem, Layout Subsystem, and Theme Subsystem.

---

## A.4 Component

A logical architectural element contained within a subsystem.

Components divide subsystem responsibilities into smaller, cooperating units while preserving the public interface presented by the subsystem.

Components are implementation-level architectural elements and are not directly visible outside their owning subsystem.

---

## A.5 Responsibility

A specific architectural concern assigned exclusively to one subsystem or component.

Responsibilities define both ownership and accountability.

Responsibilities shall neither overlap nor remain undefined.

---

## A.6 Ownership

The exclusive authority and accountability assigned to a subsystem or component for a particular architectural responsibility.

Ownership implies that only the owning architectural element may implement, modify, or manage that responsibility.

---

## A.7 Contract

A published definition describing the information exchanged between collaborating architectural elements.

Contracts define communication independently of implementation.

Contracts constitute the official communication language of the Family Book architecture.

---

## A.8 Public Interface

The collection of services intentionally exposed by a subsystem or component for use by collaborating architectural elements.

Public interfaces define what a subsystem offers without revealing how those services are implemented.

---

## A.9 Dependency

A relationship in which one architectural element relies upon the published services of another.

Dependencies terminate at published interfaces and shall never expose implementation details.

---

## A.10 Verification

The process of demonstrating that an implementation conforms to its specification and to the architectural principles established by the Family Book architecture.

Verification is performed immediately after every implementation increment.

---

## A.11 Implementation Increment

A complete, independently verifiable implementation step introducing one coherent architectural capability.

An implementation increment is complete only after successful verification.

---

## A.12 Adapter

A specialized architectural component responsible for isolating external software from the Family Book architecture.

Adapters translate between external software models and the internal architectural model while preventing external implementation details from propagating throughout the software.

---

## A.13 Persistence Request

A communication contract submitted to the Database Subsystem requesting a persistence operation.

Persistence requests describe *what* operation shall be performed without prescribing *how* that operation is implemented.

---

## A.14 Verification Program

A standalone executable developed to validate one implementation increment.

Verification programs simulate architectural elements that have not yet been implemented, allowing incremental development to proceed while preserving architectural confidence.

---

# Appendix B — Specification Hierarchy

## B.1 Purpose

This appendix illustrates the hierarchical organization of the Family Book specification set.

The hierarchy establishes the dependency relationships between specifications and defines the order in which specifications should be read, understood, and implemented.

Higher-level specifications establish architectural direction.

Lower-level specifications progressively refine that architecture into implementable software components.

---

## B.2 Specification Hierarchy

```mermaid
graph TD

    FB0000["FB-0000<br/>Family Book Architecture"]

    FB0000 --> FB1300["FB-1300<br/>Project Component"]

    FB0000 --> FB1450["FB-1450<br/>Persistence Component"]

    FB0000 --> FB1500["FB-1500<br/>Contracts"]

    FB0000 --> FB1600["FB-1600<br/>Operations Component"]

    FB1600 --> FB1850["FB-1850<br/>Operation Catalog"]

    FB1850 --> VERIFY["Incremental Verification Programs"]

    VERIFY --> IMPLEMENTATION["Software Implementation"]
```

**Figure B-1 — Family Book Specification Hierarchy**

---

## B.3 Hierarchical Responsibilities

Each specification occupies a specific level within the architectural hierarchy.

Higher-level specifications establish architectural policy.

Lower-level specifications define progressively more detailed implementation guidance.

No lower-level specification shall redefine architectural principles established by a higher-level specification.

---

## B.4 Specification Dependencies

The specification hierarchy shall satisfy the following dependency rules.

- Every specification shall derive its architectural authority from a higher-level specification.
- Architectural principles shall be defined only once.
- Responsibilities shall be refined, not redefined.
- Lower-level specifications shall never contradict higher-level specifications.
- Implementation shall follow the specification hierarchy.

These rules preserve consistency throughout the Family Book specification set.

---

## B.5 Reading Order

Contributors joining the Family Book project should study the specifications in the following order.

| Order | Specification | Purpose |
|-------:|---------------|---------|
| 1 | FB-0000 | Understand the overall software architecture. |
| 2 | FB-1300 | Understand project lifecycle management. |
| 3 | FB-1450 | Understand persistence architecture. |
| 4 | FB-1500 | Understand architectural communication contracts. |
| 5 | FB-1600 | Understand operation coordination. |
| 6 | FB-1850 | Understand the operation catalog. |
| 7 | Verification Programs | Understand the implementation methodology. |

Following this sequence provides a progressive understanding of the architecture before implementation details are introduced.

---

# Appendix C — Subsystem Responsibility Matrix

## C.1 Purpose

This appendix summarizes the architectural responsibilities assigned to each Family Book subsystem.

The responsibility matrix provides a concise architectural reference that identifies ownership boundaries throughout the software.

Whenever uncertainty exists regarding subsystem ownership, this matrix shall be consulted before implementation proceeds.

---

## C.2 Responsibility Matrix

| Responsibility | Project | Import | Database | Publisher | Layout | Theme |
|----------------|:------:|:------:|:--------:|:---------:|:------:|:-----:|
| Project lifecycle | ✓ | | | | | |
| External genealogy acquisition | | ✓ | | | | |
| GEDCOM interpretation | | ✓ | | | | |
| External library integration | | ✓ | | | | |
| Persistent project storage | | | ✓ | | | |
| Database schema management | | | ✓ | | | |
| Communication contracts | | | ✓ | | | |
| Persistence operations | | | ✓ | | | |
| Publication generation | | | | ✓ | | |
| Publication sequencing | | | | ✓ | | |
| Page composition | | | | | ✓ | |
| Typography | | | | | | ✓ |
| Color schemes | | | | | | ✓ |
| Visual styling | | | | | | ✓ |

The matrix establishes exclusive ownership for every architectural responsibility.

No responsibility shall be assigned to more than one subsystem.

---

## C.3 Responsibility Boundaries

Subsystem ownership defines what a subsystem is responsible for and, equally important, what it is not responsible for.

Examples include:

- The Project Subsystem manages project lifecycle but does not manage project data.
- The Import Subsystem interprets external genealogy data but does not store it.
- The Database Subsystem manages persistence but does not interpret genealogy.
- The Publisher Subsystem generates publications but does not determine visual style.
- The Layout Subsystem determines physical organization but not publication content.
- The Theme Subsystem controls visual appearance but not document structure.

These boundaries are fundamental to preserving subsystem independence.

---

## C.4 Architectural Ownership

Every responsibility identified within this appendix has one architectural owner.

Whenever new functionality is introduced, ownership shall be determined before implementation begins.

If a proposed capability appears to belong to multiple subsystems, architectural review shall establish ownership before development proceeds.

Architectural ownership shall never be determined by implementation convenience.

---

## C.5 Responsibility Evolution

As the Family Book software evolves, new responsibilities may be introduced.

Whenever this occurs:

- an architectural owner shall be assigned;
- the responsibility matrix shall be updated;
- subsystem specifications shall be revised where necessary; and
- ownership consistency shall be verified before implementation proceeds.

Maintaining this matrix throughout the lifetime of the project preserves one of the most important architectural characteristics of the Family Book software: explicit ownership.

---

# Appendix D — Database Subsystem Responsibility Matrix

## D.1 Purpose

This appendix defines the architectural responsibilities of the components that comprise the Family Book Database Subsystem.

Unlike Appendix C, which assigns responsibilities at the subsystem level, this appendix identifies ownership within the Database Subsystem itself.

The matrix provides a concise architectural reference that establishes which component owns each database responsibility.

---

## D.2 Database Component Responsibility Matrix

| Responsibility | Project | Operations | Contracts | Persistence |
|----------------|:-------:|:----------:|:---------:|:-----------:|
| Project lifecycle | ✓ | | | |
| Project session management | ✓ | | | |
| Project creation | ✓ | | | |
| Project opening | ✓ | | | |
| Project closing | ✓ | | | |
| Project deletion | ✓ | | | |
| Request coordination | | ✓ | | |
| Request validation | | ✓ | | |
| Request dispatching | | ✓ | | |
| Persistence request definitions | | | ✓ | |
| Operation result definitions | | | ✓ | |
| Communication contracts | | | ✓ | |
| Database connection management | | | | ✓ |
| Schema installation | | | | ✓ |
| Schema verification | | | | ✓ |
| SQL execution | | | | ✓ |
| Transaction management | | | | ✓ |
| Persistent storage | | | | ✓ |

Each responsibility has one and only one architectural owner.

---

## D.3 Component Collaboration

The components of the Database Subsystem collaborate according to the following model.

```mermaid
graph LR

    Client --> Project

    Client --> Operations

    Operations --> Contracts

    Operations --> Persistence

    Project --> Persistence

    Persistence --> SQLite[(SQLite)]
```

**Figure D-1 — Database Component Collaboration**

The collaboration model illustrates the architectural relationships between the database components.

Project manages project lifecycle.

Operations coordinates persistence activities.

Contracts define subsystem communication.

Persistence owns all database interaction.

---

## D.4 Architectural Boundaries

The following architectural boundaries shall be preserved.

### Project

The Project Component owns project lifecycle management.

It shall not execute SQL.

It shall not understand database schema implementation.

It shall not process persistence requests.

---

### Operations

The Operations Component coordinates persistence operations.

It validates incoming requests and delegates execution to the Persistence Component.

It shall not execute SQL.

It shall not contain business logic unrelated to operation coordination.

---

### Contracts

The Contracts Component defines the communication language of the Database Subsystem.

It owns request contracts and response contracts.

It shall not coordinate operations.

It shall not access the database.

---

### Persistence

The Persistence Component owns all interaction with the project database.

It is the only component authorized to establish database connections, install or verify schemas, execute SQL statements, and manage transactions.

Persistence shall not own project lifecycle.

Persistence shall not interpret genealogy data.

Persistence shall not define communication contracts.

---

## D.5 Architectural Integrity

The Database Subsystem has been intentionally organized so that each component performs one architectural responsibility exceptionally well.

This decomposition provides several architectural advantages.

- Responsibilities remain explicit.
- Component ownership is unambiguous.
- SQL execution remains isolated.
- Communication contracts remain implementation independent.
- Components can be verified independently.
- Future extensions can be introduced without disturbing existing ownership boundaries.

These characteristics shall be preserved throughout the evolution of the Database Subsystem.

---

# Appendix E — Database Component Collaboration Scenarios

## E.1 Purpose

This appendix illustrates the collaboration between the components of the Database Subsystem during common architectural operations.

The purpose of these scenarios is not to describe implementation details, but to demonstrate how architectural responsibilities are exercised while preserving component ownership and subsystem boundaries.

Each scenario represents an application of the architectural principles established by this document.

---

## E.2 Project Creation

The following sequence illustrates the creation of a new Family Book project.

```mermaid
sequenceDiagram

    participant Client
    participant Project
    participant Persistence
    participant SQLite

    Client->>Project: Create Project
    Project->>Persistence: Connect
    Persistence->>SQLite: Open Database
    Persistence->>SQLite: Install Schema
    Persistence->>SQLite: Verify Schema
    Persistence-->>Project: Success
    Project-->>Client: Project Created
```

**Figure E-1 — Project Creation**

The Project Component owns the project lifecycle.

The Persistence Component owns all database interaction.

SQLite remains completely hidden from the client.

---

## E.3 Project Opening

```mermaid
sequenceDiagram

    participant Client
    participant Project
    participant Persistence
    participant SQLite

    Client->>Project: Open Project
    Project->>Persistence: Connect
    Persistence->>SQLite: Open Database
    Persistence->>SQLite: Verify Schema
    Persistence-->>Project: Success
    Project-->>Client: Project Opened
```

**Figure E-2 — Project Opening**

Project opening demonstrates the separation between project management and persistence.

The Project Component coordinates the operation while Persistence owns every interaction with the database.

---

## E.4 Persistence Operation

The following sequence illustrates the execution of a persistence request.

```mermaid
sequenceDiagram

    participant Client
    participant Operations
    participant Persistence
    participant SQLite

    Client->>Operations: Execute(Request)
    Operations->>Persistence: Execute(Request)
    Persistence->>SQLite: SQL
    SQLite-->>Persistence: Result
    Persistence-->>Operations: Success
    Operations-->>Client: Operation Result
```

**Figure E-3 — Persistence Operation**

The Operations Component coordinates execution.

The Persistence Component owns SQL execution.

The client remains unaware of database implementation details.

---

## E.5 Import Registration

The following sequence illustrates the registration of an imported GEDCOM file.

```mermaid
sequenceDiagram

    participant Importer
    participant Operations
    participant Persistence
    participant SQLite

    Importer->>Operations: RegisterImportRequest
    Operations->>Persistence: Execute
    Persistence->>SQLite: INSERT Import
    SQLite-->>Persistence: Success
    Persistence-->>Operations: Success
    Operations-->>Importer: Completed
```

**Figure E-4 — Import Registration**

The Import Subsystem communicates with the Database Subsystem through published contracts.

Neither subsystem depends upon the implementation details of the other.

---

## E.6 Person Registration

The following sequence illustrates the registration of an individual extracted from an imported genealogy.

```mermaid
sequenceDiagram

    participant Importer
    participant Operations
    participant Persistence
    participant SQLite

    Importer->>Operations: RegisterPersonRequest
    Operations->>Persistence: Execute
    Persistence->>SQLite: INSERT Person
    SQLite-->>Persistence: Success
    Persistence-->>Operations: Success
    Operations-->>Importer: Completed
```

**Figure E-5 — Person Registration**

This scenario demonstrates one of the primary architectural goals of the Database Subsystem.

The Import Subsystem understands genealogy.

The Persistence Component understands storage.

Neither understands the internal implementation of the other.

Communication occurs entirely through published contracts coordinated by the Operations Component.

---

## E.7 Architectural Observations

The scenarios presented in this appendix demonstrate several recurring architectural characteristics.

- Project lifecycle is isolated from persistence.
- SQL execution is isolated within the Persistence Component.
- Communication is coordinated by the Operations Component.
- Contracts define subsystem communication.
- External subsystems never access SQLite directly.
- Responsibilities remain clearly separated throughout every operation.

These collaboration scenarios provide practical confirmation that the architectural principles established by this document are consistently applied throughout the Database Subsystem.

---

# Appendix F — Incremental Development and Verification Methodology

## F.1 Purpose

This appendix documents the implementation methodology adopted throughout the Family Book project.

Unlike conventional software development methodologies that separate implementation and testing into distinct phases, the Family Book methodology integrates implementation, verification, and architectural review into a continuous incremental process.

This methodology has been successfully applied during the development of the Database Subsystem and forms an integral part of the Family Book engineering process.

---

## F.2 Methodology Overview

Software development proceeds as a sequence of small architectural increments.

Each increment introduces one complete architectural capability.

Immediately following implementation, an independent verification program is developed to validate the new capability.

Only after successful verification may implementation proceed to the next increment.

This methodology ensures that the software remains architecturally correct and operational throughout development.

```mermaid
flowchart LR

    A[Architecture] --> B[Specification]

    B --> C[Implementation]

    C --> D[Verification]

    D --> E{Successful?}

    E -- Yes --> F[Next Increment]

    E -- No --> C
```

**Figure F-1 — Incremental Development Cycle**

---

## F.3 Architectural Increment

An architectural increment shall satisfy the following requirements.

- Introduce one coherent architectural capability.
- Preserve architectural integrity.
- Leave the software in an operational state.
- Be independently understandable.
- Be independently verifiable.

Large implementation batches are intentionally avoided because they delay architectural feedback and complicate verification.

---

## F.4 Verification Programs

Each architectural increment shall have its own dedicated verification program.

Verification programs are independent executable programs developed specifically to validate one architectural capability.

Verification programs are not production software.

They exist solely to demonstrate that an implementation satisfies its specification before subsequent development begins.

Examples developed during implementation of the Database Subsystem include:

- `verify_project.py`
- `verify_persistence.py`
- `verify_contracts.py`
- `verify_operations.py`

Each verification program exercises one architectural component independently of the remainder of the software.

---

## F.5 Simulation of Future Subsystems

During incremental development, collaborating subsystems may not yet exist.

Rather than delaying implementation, verification programs simulate those missing architectural elements.

This approach allows implementation to continue while preserving subsystem independence.

Simulation is considered a temporary engineering technique used exclusively during incremental development.

Once the collaborating subsystem is implemented, simulated behavior is replaced by real subsystem collaboration.

---

## F.6 Architectural Investigation

Implementation occasionally reveals architectural uncertainty that cannot be resolved from the existing specifications.

When this occurs, implementation shall pause while the uncertainty is investigated.

The results of the investigation become architectural knowledge that guides subsequent implementation.

A significant example occurred during development of the Import Subsystem.

Implementation was intentionally suspended in order to investigate the capabilities of the GEDCOM parser before defining the communication contracts between the Import Subsystem and the Database Subsystem.

The investigation produced a precise understanding of the information available from the parser and prevented the architecture from being based upon assumptions.

---

## F.7 Benefits of the Methodology

The incremental development methodology provides several engineering advantages.

- Architectural errors are discovered early.
- Verification remains simple and focused.
- Every implementation increment is independently validated.
- Architectural confidence increases continuously.
- Software remains operational throughout development.
- Future implementation is guided by verified architectural knowledge rather than assumptions.

These advantages have been demonstrated throughout the implementation of the Database Subsystem.

---

## F.8 Methodology Summary

The Family Book implementation methodology is founded upon one fundamental principle:

> Every architectural increment shall be implemented, verified, and accepted before the next increment begins.

This principle has guided the development of the project from its inception and shall continue to govern future implementation throughout the lifetime of the Family Book software.

---

# Appendix G — Architectural Decision History

## G.1 Purpose

This appendix records the significant architectural decisions that have shaped the Family Book software.

Unlike implementation decisions, architectural decisions establish long-term direction and therefore deserve permanent documentation.

Recording these decisions preserves the engineering rationale behind the architecture and assists future contributors in understanding not only *what* decisions were made, but *why* they were made.

---

## G.2 ADR-001 — Architecture Before Implementation

**Decision**

Architectural specifications shall be completed before implementation begins.

**Rationale**

Experience demonstrates that implementation performed without a stable architectural foundation frequently results in redesign, duplicated effort, and inconsistent subsystem boundaries.

By defining the architecture first, implementation becomes the realization of an approved design rather than the discovery of one.

**Consequences**

- Clear implementation direction.
- Reduced architectural rework.
- Consistent subsystem boundaries.

---

## G.3 ADR-002 — Incremental Development

**Decision**

The software shall be implemented as a sequence of independently verifiable architectural increments.

**Rationale**

Small implementation increments simplify verification, reduce implementation risk, and preserve architectural confidence throughout development.

**Consequences**

- Continuous architectural validation.
- Simplified debugging.
- Stable software throughout development.

---

## G.4 ADR-003 — Independent Verification Programs

**Decision**

Every implementation increment shall have its own dedicated verification program.

**Rationale**

Verification performed immediately after implementation provides immediate architectural feedback and prevents implementation defects from propagating into subsequent increments.

**Consequences**

- Independent component validation.
- Rapid identification of implementation defects.
- Increased confidence before proceeding to the next increment.

---

## G.5 ADR-004 — Communication Through Contracts

**Decision**

Subsystems shall exchange information exclusively through published communication contracts.

**Rationale**

Contracts separate communication from implementation.

This separation allows both communicating subsystems to evolve independently while preserving compatibility.

**Consequences**

- Stable subsystem communication.
- Reduced coupling.
- Independent subsystem evolution.

---

## G.6 ADR-005 — SQL Ownership

**Decision**

Only the Persistence Component shall execute SQL statements.

**Rationale**

Database implementation is an architectural concern that belongs exclusively to the Persistence Component.

Concentrating SQL execution within a single component simplifies maintenance and preserves subsystem separation.

**Consequences**

- Centralized database implementation.
- Clear ownership of persistence.
- Simplified database maintenance.

---

## G.7 ADR-006 — Project Lifecycle Ownership

**Decision**

The Project Component shall own project lifecycle management.

**Rationale**

Project management is an architectural responsibility distinct from persistent storage.

Separating these concerns preserves the single responsibility of both the Project and Persistence Components.

**Consequences**

- Clear separation of responsibilities.
- Independent evolution of lifecycle management and persistence.
- Simplified implementation.

---

## G.8 ADR-007 — External Library Isolation

**Decision**

External software libraries shall be isolated behind dedicated architectural adapters.

**Rationale**

Third-party software evolves independently of the Family Book architecture.

Isolation prevents external implementation details from influencing subsystem design.

**Consequences**

- Stable internal architecture.
- Simplified replacement of external libraries.
- Reduced dependency on third-party implementation.

---

## G.9 ADR-008 — GEDCOM Parser Investigation

**Decision**

Implementation of the Import Subsystem was intentionally suspended to investigate the capabilities of the selected GEDCOM parser before defining the architectural communication model.

**Rationale**

The architecture of the Import Subsystem should be based upon verified knowledge rather than assumptions regarding parser capabilities.

The investigation resulted in extending the parser to support Hijri calendar dates before integration into the Family Book architecture.

**Consequences**

- Communication contracts were derived from actual parser capabilities.
- Architectural assumptions were eliminated.
- The Family Book project obtained a parser aligned with its architectural requirements.
- Future genealogy imports benefit from native Hijri calendar support.

---

## G.10 ADR-009 — Component Ownership Before Implementation

**Decision**

Architectural ownership shall always be established before implementation begins.

**Rationale**

Many implementation difficulties originate from unclear ownership rather than implementation complexity.

Explicit ownership simplifies implementation and preserves architectural consistency.

**Consequences**

- Reduced architectural ambiguity.
- Clear implementation responsibilities.
- Improved subsystem cohesion.

---

## G.11 Living Architectural Record

This appendix is intended to evolve throughout the lifetime of the Family Book project.

Every significant architectural decision shall be recorded here after approval.

Implementation decisions shall not be recorded unless they permanently influence the architecture of the software.

By preserving these decisions, the Family Book project maintains an institutional memory that will remain valuable long after the original implementation has evolved.

---

# Appendix H — Evolution of the Database Subsystem

## H.1 Purpose

This appendix records the architectural evolution of the Family Book Database Subsystem.

Unlike a traditional revision history, which records document changes, this appendix documents the evolution of the architecture itself.

Its purpose is to preserve the engineering rationale behind the implementation sequence and to provide future contributors with an understanding of how the Database Subsystem reached its current form.

---

## H.2 Initial Objective

The original objective of the Database Subsystem was to provide a reliable, maintainable, and extensible persistence architecture capable of supporting every other Family Book subsystem.

Rather than beginning with implementation, the subsystem was developed through successive architectural refinements.

Each refinement introduced one coherent architectural capability.

---

## H.3 Phase 1 — Project Management

The first implementation phase established the Project Component.

The Project Component became responsible for:

- project creation;
- project opening;
- project closing; and
- project deletion.

This phase deliberately excluded database implementation details.

Project lifecycle management was established as an independent architectural responsibility.

---

## H.4 Phase 2 — Persistence Architecture

The second phase introduced the Persistence Component.

The Persistence Component assumed ownership of:

- database connections;
- schema installation;
- schema verification;
- transaction management; and
- SQL execution.

This architectural separation isolated storage concerns from project lifecycle management.

---

## H.5 Phase 3 — Communication Contracts

Once persistence responsibilities had been established, the communication language of the Database Subsystem was introduced.

The Contracts Component defined the request and response objects exchanged between collaborating components.

This phase intentionally separated communication from implementation.

The resulting architecture allowed components to collaborate without exposing implementation details.

---

## H.6 Phase 4 — Operations Coordination

The Operations Component was introduced after communication contracts had been established.

Operations became responsible for:

- validating incoming requests;
- coordinating execution;
- delegating work to Persistence; and
- returning operation results.

Importantly, the Operations Component intentionally does not execute SQL.

This architectural decision preserves the separation between operation coordination and persistence implementation.

---

## H.7 Phase 5 — Incremental Verification

Following the implementation of each architectural component, an independent verification program was developed.

Examples include:

- `verify_project.py`
- `verify_persistence.py`
- `verify_contracts.py`
- `verify_operations.py`

These verification programs exercised each implementation increment independently before additional development proceeded.

This methodology became one of the defining engineering characteristics of the Family Book project.

---

## H.8 Phase 6 — Architectural Investigation

During implementation of the Import Subsystem, an important architectural uncertainty was identified.

At that time, the precise information available from the selected GEDCOM parser was unknown.

Rather than designing the Import Subsystem based upon assumptions, implementation was intentionally suspended.

An architectural investigation was conducted to determine the parser's capabilities.

This investigation represented an architectural activity rather than an implementation activity.

---

## H.9 Phase 7 — GEDCOM Parser Extension

The investigation demonstrated that the selected GEDCOM parser provided an excellent architectural foundation but lacked native support for the Hijri calendar required by the Family Book project.

Rather than replacing the parser or introducing architectural workarounds, the parser itself was extended.

The extension introduced native Hijri calendar support while preserving complete compatibility with the original parser architecture.

This decision produced a cleaner integration between the Import Subsystem and the Database Subsystem and eliminated unnecessary architectural complexity.

---

## H.10 Phase 8 — Return to Database Implementation

With the parser investigation complete, implementation returned to the Database Subsystem.

At this stage, communication between the future Import Subsystem and the Database Subsystem could be designed using verified knowledge rather than architectural assumptions.

This transition marked the completion of the architectural investigation phase and the beginning of full subsystem integration.

---

## H.11 Engineering Lessons

The evolution of the Database Subsystem illustrates several important engineering principles.

- Architecture should precede implementation.
- Architectural ownership should be established before coding.
- Communication contracts should be defined before subsystem integration.
- Verification should accompany every implementation increment.
- Architectural uncertainty should be investigated rather than ignored.
- External software should be adapted to the architecture rather than forcing the architecture to adapt to external limitations.

These lessons have become part of the engineering methodology of the Family Book project and shall continue to guide future subsystem development.

---

# Appendix I — Architectural Roadmap

## I.1 Purpose

This appendix presents the long-term architectural roadmap of the Family Book project.

The roadmap identifies the major architectural milestones planned for the software and illustrates how individual subsystems progressively contribute to the complete Family Book architecture.

Unlike an implementation schedule, the architectural roadmap emphasizes architectural maturity rather than calendar milestones.

---

## I.2 Architectural Growth Strategy

The Family Book architecture has been intentionally designed to grow incrementally.

Each completed subsystem provides a stable architectural foundation upon which subsequent subsystems may be developed.

This approach minimizes architectural risk and allows every subsystem to mature before additional architectural complexity is introduced.

---

## I.3 Architectural Progression

```mermaid
flowchart TD

    A[Architectural Foundation]

    A --> B[Database Subsystem]

    B --> C[Import Subsystem]

    C --> D[Publisher Subsystem]

    D --> E[Layout Subsystem]

    E --> F[Theme Subsystem]

    F --> G[Complete Family Book System]
```

**Figure I-1 — Architectural Growth Roadmap**

The sequence illustrated above reflects architectural dependency rather than implementation priority.

Each subsystem builds upon the stable architectural foundation established by the preceding milestones.

---

## I.4 Current Architectural Status

At the time of writing, the Database Subsystem represents the most mature subsystem within the Family Book architecture.

The following architectural capabilities have been established.

- Project lifecycle management.
- Persistent storage architecture.
- Communication contracts.
- Operation coordination.
- Incremental verification methodology.
- Stable subsystem boundaries.
- Architectural ownership model.

These capabilities provide the architectural foundation upon which the remaining subsystems will be developed.

---

## I.5 Next Architectural Milestone

The next major architectural objective is the implementation of the Import Subsystem.

Unlike many genealogy applications that directly manipulate imported data, the Family Book Import Subsystem shall function as a translator between external genealogy software and the internal Family Book architectural model.

The subsystem shall:

- isolate external genealogy libraries;
- interpret imported genealogy information;
- construct architectural communication contracts;
- collaborate with the Database Subsystem through published interfaces; and
- remain independent of database implementation.

The successful investigation and extension of the GEDCOM parser significantly reduces the architectural uncertainty associated with this milestone.

---

## I.6 Long-Term Vision

Upon completion of all planned architectural subsystems, the Family Book software will provide a complete end-to-end architecture capable of:

- importing genealogical information;
- validating imported data;
- storing persistent project information;
- generating publication structures;
- composing publication layouts;
- applying visual themes; and
- producing professional family books suitable for publication.

Each subsystem will continue to own one clearly defined architectural responsibility while collaborating through the architectural principles established by this document.

---

## I.7 Architectural Continuity

Future architectural development shall preserve the principles established by FB-0000.

New subsystems shall extend the architecture rather than redefine it.

Architectural consistency shall take precedence over implementation convenience.

This roadmap is therefore not merely a development plan.

It is a statement of the intended long-term evolution of the Family Book architecture.

---

# End of Document

