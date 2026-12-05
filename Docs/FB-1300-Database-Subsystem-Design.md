# FB-1300 — Database Subsystem Design

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to define the internal design of the Family Book Database Subsystem.

This document decomposes the Database Subsystem defined in FB-1200 into its major functional domains and software components. It defines their responsibilities, collaboration, and architectural boundaries.

This document serves as the bridge between the architectural specification and the implementation of the Database Subsystem.

---

## 1.2 Relationship to Other Documents

This document does not redefine the database architecture.

The responsibilities and boundaries of the Database Subsystem are defined in **FB-1200 — Database Implementation Architecture**.

This document defines the internal organization of that subsystem in preparation for implementation.

---

# 2. Mission

## 2.1 Mission Statement

The Database Subsystem is responsible for managing the persistent state of a Family Book project throughout its entire lifecycle.

The subsystem provides the infrastructure required to create, access, protect, maintain, and evolve the project's persistent information while remaining independent of application business functionality.

---

# 3. Design Principles

The Database Subsystem shall be designed according to the following principles:

* Responsibilities shall be clearly separated.
* Components shall collaborate through well-defined services.
* Components shall not assume responsibilities assigned to other components.
* Business functionality shall remain outside the Database Subsystem.
* The subsystem shall remain independent of implementation technology wherever practical.
* The subsystem shall provide infrastructure services to the remainder of the Family Book application.

---

# 4. Functional Domains

## 4.1 Overview

The Database Subsystem is organized into four functional domains.

Each domain represents a distinct area of responsibility within the subsystem.

These domains define the conceptual organization of the subsystem independently of implementation.

---

## 4.2 Project Domain

The Project Domain is responsible for managing the lifecycle of Family Book projects.

Its responsibilities include:

* Creating projects.
* Opening projects.
* Validating projects.
* Closing projects.

The Project Domain manages projects rather than persistent data.

---

## 4.3 Persistence Domain

The Persistence Domain is responsible for providing controlled access to persistent project information.

Its responsibilities include:

* Reading persistent information.
* Creating persistent information.
* Updating persistent information.
* Removing persistent information where permitted.

The Persistence Domain is the authoritative gateway to the project database.

---

## 4.4 Stewardship Domain

The Stewardship Domain is responsible for maintaining the long-term health of the project database.

Its responsibilities include:

* Schema migration.
* Integrity verification.
* Database maintenance.

The Stewardship Domain preserves the operational integrity of the project throughout its lifetime.

---

## 4.5 Operations Domain

The Operations Domain is responsible for ensuring that database operations execute safely and consistently.

Its responsibilities include:

* Coordinating protected database operations.
* Supporting successful completion of operations.
* Supporting recovery from failed operations.

The Operations Domain protects the integrity of project data during execution.

---

# 5. Component Responsibilities

## 5.1 Overview

Each functional domain is implemented by one primary subsystem component.

Each component owns a clearly defined responsibility.

No responsibility shall be owned by more than one component.

---

## 5.2 Project Component

The Project Component implements the Project Domain.

It is responsible for managing the lifecycle of Family Book projects.

The Project Component does not directly manage persistent project data.

---

## 5.3 Persistence Component

The Persistence Component implements the Persistence Domain.

It is responsible for all interaction with the project database.

Application subsystems obtain and modify persistent information through this component.

---

## 5.4 Stewardship Component

The Stewardship Component implements the Stewardship Domain.

It is responsible for preserving the structural and operational health of the project database.

---

## 5.5 Operations Component

The Operations Component implements the Operations Domain.

It is responsible for coordinating safe execution of database operations and protecting project consistency during database modification.

---

# 6. Component Collaboration

## 6.1 Collaboration Principles

Components collaborate by requesting services from one another.

A component shall never assume or duplicate the responsibility of another component.

Collaboration shall preserve clear architectural boundaries.

---

## 6.2 Typical Collaboration

Project creation follows the conceptual sequence below:

```text
Project Component
        │
        ▼
Persistence Component
        │
        ▼
Operations Component
        │
        ▼
Stewardship Component
```

Each component contributes its own responsibility while remaining independent of the internal implementation of the other components.

---

## 6.3 Collaboration Examples

| Operation            | Project | Persistence | Stewardship | Operations |
| -------------------- | :-----: | :---------: | :---------: | :--------: |
| Create Project       |    ✓    |      ✓      |      ✓      |      ✓     |
| Open Project         |    ✓    |      ✓      |      ✓      |  Optional  |
| Import GEDCOM        |    —    |      ✓      |   Optional  |      ✓     |
| Read Information     |    —    |      ✓      |      —      |      —     |
| Generate Publication |    —    |      ✓      |      —      |      —     |
| Database Migration   |    —    |      ✓      |      ✓      |      ✓     |

---

# 7. Architectural Boundaries

The Database Subsystem does not implement:

* Genealogy processing.
* Publication generation.
* User interface behaviour.
* Application business rules.

These responsibilities belong to other Family Book subsystems.

The Database Subsystem provides persistence infrastructure that supports those subsystems.

---

# 8. Transition to Implementation

This document completes the conceptual decomposition of the Database Subsystem.

Implementation shall derive repository structure and source code from the subsystem design defined herein.

Implementation shall not redefine the responsibilities, domains, components, or collaboration established by this document.

# 9. Physical Design Overview

## 9.1 Purpose

The physical design defines how the conceptual components of the Database Subsystem are realized as software construction units.

The physical design preserves the responsibilities, boundaries, and collaboration established by the conceptual design while providing the foundation from which the repository structure and implementation will be derived.

The physical design does not redefine the conceptual architecture. It translates that architecture into a physically organized subsystem suitable for implementation.

---

## 9.2 Design Objectives

The physical design shall:

* Preserve the responsibilities defined by the conceptual components.
* Preserve the architectural boundaries established by FB-1200.
* Minimize coupling between components.
* Maximize cohesion within each component.
* Provide a stable foundation for repository organization.
* Remain understandable independently of the implementation language.

---

## 9.3 Physical Construction Principles

Each conceptual component shall be realized as one physical construction unit.

Each physical construction unit shall own all software elements required to implement its assigned responsibilities.

No responsibility shall be implemented by more than one physical construction unit.

Collaboration between physical construction units shall occur only through their published services.

Implementation details shall remain internal to the owning construction unit.

# 10. Physical Construction Units

## 10.1 Overview

A Physical Construction Unit is the implementation realization of a conceptual component within the Database Subsystem.

Each Physical Construction Unit provides a cohesive implementation of a single conceptual responsibility while preserving the architectural boundaries defined by the conceptual subsystem design.

Physical Construction Units are the primary building blocks from which the Database Subsystem is constructed.

---

## 10.2 Characteristics

Every Physical Construction Unit shall:

* Implement one conceptual component.
* Own its internal implementation.
* Expose a well-defined set of services.
* Hide its internal implementation details.
* Collaborate with other construction units only through published services.
* Remain independent of the internal implementation of other construction units.

---

## 10.3 Internal Organization

Each Physical Construction Unit may contain multiple internal software elements required to perform its responsibilities.

These internal elements remain private to the owning construction unit and are not visible to other construction units.

The internal organization of a construction unit may evolve without affecting the remainder of the Database Subsystem, provided its published services remain unchanged.

---

## 10.4 Ownership

Each Physical Construction Unit owns:

* Its implementation logic.
* Its internal supporting elements.
* Its validation rules.
* Its coordination of assigned responsibilities.

Responsibilities shall not be divided between multiple construction units.

Ownership of a responsibility is exclusive.

---

## 10.5 Encapsulation

Construction Units shall encapsulate their internal behavior.

Other construction units shall not depend upon internal implementation details.

Only published services may be used for collaboration between construction units.

---

## 10.6 Independence

Construction Units shall remain as independent as practical.

A change to one construction unit should not require modification of unrelated construction units.

This independence promotes maintainability, testability, and long-term evolution of the Database Subsystem.

---

## 10.7 Construction Units within the Database Subsystem

The Database Subsystem consists of the following Physical Construction Units:

* Project Construction Unit
* Persistence Construction Unit
* Stewardship Construction Unit
* Operations Construction Unit

Each Construction Unit implements the corresponding conceptual component defined in Chapter 5.

# 11. Component Collaboration

## 11.1 Overview

The physical components of the Database Subsystem collaborate to provide the persistence services required by the Family Book application.

Each component owns a distinct responsibility and collaborates with other components only when additional services are required.

No component shall assume or duplicate the responsibilities of another component.

---

## 11.2 Collaboration Principles

Component collaboration shall be governed by the following principles:

* Each component owns its assigned responsibilities.
* Components collaborate by requesting published services.
* Components shall not access the internal implementation of other components.
* Collaboration shall preserve the architectural boundaries defined by the conceptual design.
* Collaboration shall remain independent of implementation technology.

---

## 11.3 Collaboration Model

The Project Component coordinates project lifecycle activities.

When project lifecycle operations require persistent storage, the Project Component requests services from the Persistence Component.

The Persistence Component provides controlled access to the project database.

The Stewardship Component provides services related to database integrity, migration, and maintenance.

The Operations Component provides services that ensure database operations execute safely and consistently.

---

## 11.4 Collaboration Relationships

The principal collaboration relationships within the Database Subsystem are:

* The Project Component collaborates with the Persistence Component.
* The Persistence Component collaborates with the Operations Component when protected database operations are required.
* The Stewardship Component collaborates with the Persistence Component to perform integrity verification, migration, and maintenance.
* Components collaborate through published services rather than through direct knowledge of internal implementation.

---

## 11.5 Architectural Constraints

Component collaboration shall satisfy the following constraints:

* Responsibilities shall remain clearly separated.
* Collaboration shall not introduce circular dependencies.
* Internal implementation details shall remain encapsulated.
* Components shall remain independently maintainable.
* Changes within one component should not require changes to unrelated components.

---

## 11.6 Summary

The collaboration model provides the physical organization required to implement the Database Subsystem while preserving the conceptual architecture established earlier in this document.

The collaboration model serves as the foundation for defining component interfaces and the subsequent repository organization.

# 12. Published Services

## 12.1 Overview

Each physical component of the Database Subsystem provides a defined set of services to the remainder of the subsystem.

Published services represent the only approved means by which one component may request work from another component.

The internal implementation of a component shall remain hidden from all other components.

---

## 12.2 Service Publication Principles

Published services shall satisfy the following principles:

* Each service shall have a single owning component.
* Services shall reflect the responsibilities of the owning component.
* Components shall collaborate only through published services.
* Internal implementation details shall not be exposed.
* Services shall remain stable as implementation evolves.

---

## 12.3 Project Component Services

The Project Component publishes services related to project lifecycle management.

These services include:

* Create a project.
* Open a project.
* Validate a project.
* Close a project.

No other component shall perform project lifecycle management.

---

## 12.4 Persistence Component Services

The Persistence Component publishes services that provide controlled access to persistent project information.

These services include:

* Read persistent information.
* Create persistent information.
* Update persistent information.
* Remove persistent information where permitted.

The Persistence Component is the exclusive provider of database access services.

---

## 12.5 Stewardship Component Services

The Stewardship Component publishes services related to the long-term health of the project database.

These services include:

* Verify database integrity.
* Perform schema migration.
* Perform database maintenance.

No other component shall perform these responsibilities.

---

## 12.6 Operations Component Services

The Operations Component publishes services that coordinate safe execution of database operations.

These services include:

* Execute protected database operations.
* Coordinate successful completion of operations.
* Coordinate recovery following failed operations.

These services preserve the consistency of the project database during modification.

---

## 12.7 Service Ownership

Each published service belongs exclusively to one physical component.

A published service shall not be duplicated by another component.

Requests for a service shall always be directed to its owning component.

---

## 12.8 Architectural Principles

Published services are governed by the following principles:

* Services represent the public capabilities of a component.
* Components collaborate exclusively through published services.
* Internal implementation remains encapsulated.
* Service ownership is exclusive.
* Service definitions remain independent of implementation technology.

# 13. Software Construction

## 13.1 Overview

Software Construction defines how the conceptual design of the Database Subsystem is translated into software suitable for implementation.

The objective of Software Construction is to preserve the conceptual architecture, component responsibilities, and collaboration model while organizing the subsystem into maintainable software elements.

Software Construction represents the final stage of subsystem design before implementation begins.

---

## 13.2 Construction Principles

Software Construction shall be governed by the following principles:

* The software shall preserve the conceptual architecture.
* Each physical component shall be implemented independently.
* Responsibilities shall remain unchanged during implementation.
* Collaboration shall occur only through published services.
* Internal implementation details shall remain encapsulated.
* Software organization shall promote maintainability and future evolution.

---

## 13.3 Software Organization

The Database Subsystem shall be organized according to its physical components.

Each physical component shall be realized as an independent software element.

The internal organization of each software element is determined by the responsibilities assigned to the corresponding physical component.

Software organization shall reflect subsystem responsibilities rather than implementation convenience.

---

## 13.4 Internal Organization

Each software element may contain the internal implementation required to fulfill its responsibilities.

Examples of internal implementation include:

* Supporting logic.
* Internal data structures.
* Validation mechanisms.
* Coordination of internal activities.

These implementation details remain private to the owning software element.

Other software elements shall depend only upon published services.

---

## 13.5 Component Independence

Each software element shall be independently understandable, maintainable, and testable.

Changes to the internal implementation of one software element should not require modification of unrelated software elements.

Component independence preserves the long-term maintainability of the Database Subsystem.

---

## 13.6 Transition to Repository Structure

The repository structure shall be derived directly from the software organization defined by this document.

Repository organization is an implementation activity.

The repository shall faithfully represent the software construction defined by the conceptual and physical subsystem design.

The repository structure shall not redefine the subsystem architecture.

---

## 13.7 Transition to Implementation

Implementation begins after the Software Construction design has been completed and approved.

Implementation shall translate each software element into source code while preserving:

* Component responsibilities.
* Component boundaries.
* Published services.
* Collaboration model.
* Architectural constraints.

Implementation shall not introduce new architectural concepts without revising the subsystem design.

---

## 13.8 Architectural Principles

Software Construction is governed by the following principles:

* Software reflects architecture.
* Architecture precedes implementation.
* Construction preserves conceptual design.
* Components remain cohesive and independent.
* Implementation follows the approved subsystem design.
