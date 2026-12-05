# FB-1450 — Persistence Component Specification

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to define the responsibilities, behaviour, published services, and operational boundaries of the Persistence Component within the Family Book Database Subsystem.

The Persistence Component provides the controlled interface through which persistent project information is created, accessed, modified, and removed where permitted.

This specification translates the architectural responsibilities established by the Database Subsystem Design into an implementation-ready software component.

---

## 1.2 Relationship to Other Documents

This specification derives directly from the approved engineering architecture of the Family Book Database Subsystem.

The subsystem architecture is defined by:

* FB-1200 — Database Implementation Architecture.
* FB-1300 — Database Subsystem Design.
* FB-1400 — Repository Design Specification.

This document defines the behaviour of the Persistence Component within those approved architectural boundaries.

It does not redefine subsystem architecture, repository organization, or implementation technology.

---

## 1.3 Scope

This document defines:

* The responsibilities of the Persistence Component.
* The published services provided by the Persistence Component.
* The operational behaviour of the Persistence Component.
* Collaboration with other Database Subsystem components.
* Internal ownership of persistence responsibilities.
* Component verification requirements.

This document does not define:

* Project lifecycle management.
* Database maintenance.
* Database integrity verification.
* Protected operation coordination.
* Application business rules.
* Genealogy processing.
* Publication generation.

Those responsibilities are assigned to other Family Book subsystems or Database Subsystem components.

# 2. Mission

## 2.1 Mission Statement

The Persistence Component is responsible for providing controlled access to the persistent information contained within a Family Book project.

The component provides the exclusive interface through which application subsystems create, retrieve, modify, and remove persistent information where permitted.

The Persistence Component preserves the independence of the Database Subsystem by isolating application software from the underlying persistence technology.

---

## 2.2 Architectural Mission

The mission of the Persistence Component is to ensure that all persistent information is accessed through a single, well-defined architectural boundary.

The component centralizes persistence responsibilities while preventing other components from depending upon database implementation details.

The Persistence Component shall provide persistence services without assuming responsibilities assigned to other Database Subsystem components.

---

## 2.3 Responsibility Boundaries

The Persistence Component is responsible for:

* Providing controlled access to persistent project information.
* Executing persistent information requests.
* Isolating persistence technology from the remainder of the application.
* Providing a stable persistence interface to application subsystems.

The Persistence Component is not responsible for:

* Project lifecycle management.
* Database integrity verification.
* Database maintenance.
* Schema migration.
* Protected operation coordination.
* Application business rules.
* Genealogy interpretation.
* Publication generation.

---

## 2.4 Design Philosophy

The Persistence Component exists to manage persistent information rather than application behaviour.

The component shall remain independent of the meaning, origin, or purpose of the information being stored.

Its responsibility is limited to providing reliable persistence services while preserving the architectural boundaries of the Database Subsystem.

---

## 2.5 Source Independence

The Persistence Component shall remain independent of the origin of persistent information.

Persistent information may originate from:

* Imported genealogy.
* User-maintained application information.
* Internal Family Book software components.
* Future Family Book subsystems.

The Persistence Component shall provide identical persistence services regardless of the source of the information.

The origin, ownership, or interpretation of the information remains the responsibility of the requesting subsystem.

## 2.6 Connection Ownership

The Persistence Component is the exclusive owner of the database connection associated with the currently active Family Book project.

The Project Component shall not directly establish, maintain, or release database connections.

Project lifecycle operations requiring access to persistent storage shall request the appropriate persistence services from the Persistence Component.

The Persistence Component is responsible for:

* Establishing database connections.
* Maintaining the active database connection.
* Releasing database connections.
* Providing controlled database access to other Database Subsystem components.

This ownership preserves the separation between project lifecycle management and persistent data access.

# 3. Responsibilities

## 3.1 Overview

The Persistence Component owns all responsibilities related to controlled access to persistent project information.

These responsibilities are exclusive.

No other Database Subsystem component shall directly perform responsibilities assigned to the Persistence Component.

---

## 3.2 Primary Responsibilities

The Persistence Component shall:

* Provide controlled access to persistent project information.
* Create persistent information.
* Retrieve persistent information.
* Update persistent information where permitted.
* Remove persistent information where permitted.
* Validate persistence requests before execution.
* Execute persistence requests.
* Return persistence results to the requesting component.

Whether a persistence operation is permitted is determined by the requesting subsystem and the architectural ownership of the information being accessed.

The Persistence Component performs only persistence-related validation and does not determine application business permissions.

---

## 3.3 Information Independence

The Persistence Component shall remain independent of the meaning of the information being stored.

The component shall not distinguish between genealogy information, publication information, configuration information, or other application information except where required by the approved database schema.

Interpretation of persistent information remains the responsibility of the requesting subsystem.

---

## 3.4 Responsibility Ownership

The Persistence Component owns:

* Persistent information access.
* Persistence request execution.
* Persistence request validation.
* Persistence result retrieval.
* Translation between application requests and persistent storage.

These responsibilities shall not be duplicated elsewhere within the Database Subsystem.

The Persistence Component owns the complete lifecycle of the active database connection.

Connection ownership includes establishing, maintaining, and releasing the active database connection required to provide persistence services.

---

## 3.5 Responsibility Exclusions

The Persistence Component shall not perform:

* Project lifecycle management.
* Database integrity verification.
* Database maintenance.
* Schema migration.
* Backup or restoration.
* Transaction coordination.
* Application business validation.
* Genealogy processing.
* Publication processing.
* User interface interaction.

These responsibilities belong to other Database Subsystem components or other Family Book subsystems.

---

## 3.6 Responsibility Principles

Responsibility ownership within the Persistence Component shall be governed by the following principles:

* Persistence responsibilities are exclusive.
* Persistence services remain independent of application business logic.
* Persistence requests shall be executed consistently.
* Internal persistence implementation shall remain encapsulated.
* Future implementation changes shall not alter published persistence responsibilities.

# 4. Design Principles

## 4.1 Overview

The Persistence Component shall be designed according to a set of architectural principles that preserve consistency, reliability, and independence throughout the lifetime of the Family Book application.

These principles govern the internal behaviour of the Persistence Component independently of implementation technology.

---

## 4.2 Exclusive Ownership

The Persistence Component is the exclusive owner of the active database connection.

No other Database Subsystem component shall establish, maintain, or release database connections.

All database access shall occur through the Persistence Component.

---

## 4.3 Controlled Access

Persistent project information shall be accessed only through the published services of the Persistence Component.

Consumers of the Persistence Component shall not depend upon database implementation details or direct database access.

---

## 4.4 Information Neutrality

The Persistence Component shall remain independent of the meaning or purpose of persistent information.

The component shall provide identical persistence behaviour regardless of whether the information represents imported genealogy, publication data, application configuration, or future application information.

Interpretation of persistent information remains outside the responsibilities of the Persistence Component.

---

## 4.5 Connection Independence

The Persistence Component shall encapsulate all database connection management.

Consumers of the Persistence Component shall neither establish nor manipulate database connections directly.

Connection management remains an internal implementation responsibility of the Persistence Component.

---

## 4.6 Implementation Independence

The published behaviour of the Persistence Component shall remain independent of the underlying persistence technology.

Implementation changes shall not require changes to the published services of the component.

---

## 4.7 Consistent Behaviour

Equivalent persistence requests shall produce consistent behaviour regardless of the requesting subsystem.

The Persistence Component shall apply identical persistence rules to all application subsystems.

---

## 4.8 Architectural Stability

The internal implementation of the Persistence Component may evolve throughout the lifetime of the Family Book project.

Such evolution shall not alter:

* published services;
* architectural responsibilities;
* ownership boundaries;
* collaboration with other Database Subsystem components.

## 4.9 Incremental Responsibility

The Persistence Component shall ultimately own all responsibilities assigned to it by the approved Database Subsystem architecture.

During staged implementation, responsibilities assigned to Database Subsystem components that have not yet been implemented may be performed temporarily by the Persistence Component.

Such temporary responsibilities shall remain internal implementation details.

The published services, architectural responsibilities, and collaboration boundaries of the Persistence Component shall remain unchanged throughout this transition.

When the owning component becomes available, temporary responsibilities shall be transferred without altering the published interface of the Persistence Component.

# 5. Published Services

## 5.1 Overview

The Persistence Component publishes services that provide controlled access to persistent project information.

These published services represent the exclusive interface through which Database Subsystem components and Family Book application subsystems access persistent information.

Consumers of the Persistence Component shall depend only upon these published services.

---

## 5.2 Connection Services

The Persistence Component publishes services responsible for:

* Establishing access to a project database.
* Releasing access to a project database.
* Determining whether persistent storage is currently available.

These services manage the lifetime of the active database connection.

---

## 5.3 Persistence Services

The Persistence Component publishes services responsible for:

* Creating persistent information.
* Retrieving persistent information.
* Updating persistent information where permitted.
* Removing persistent information where permitted.

These services provide controlled access to persistent project information while preserving the architectural boundaries of the Database Subsystem.

---

## 5.4 Validation Services

The Persistence Component publishes services responsible for validating persistence requests before execution.

Validation performed by the Persistence Component is limited to persistence-related requirements.

Application business validation remains the responsibility of the requesting subsystem.

---

## 5.5 Service Stability

Published services shall remain stable throughout the lifetime of the Family Book project.

Internal implementation may evolve without altering the published behaviour of the Persistence Component.

# 6. Collaboration

## 6.1 Overview

The Persistence Component collaborates with other Database Subsystem components exclusively through their published services.

Direct access to internal component state is prohibited.

Collaboration shall preserve the architectural independence of every Database Subsystem component.

---

## 6.2 Collaboration with the Project Component

The Project Component is responsible for project lifecycle management.

When project lifecycle operations require access to persistent storage, the Project Component shall request the appropriate persistence services from the Persistence Component.

The Persistence Component shall not manage project lifecycle activities.

---

## 6.3 Collaboration with the Operations Component

The Operations Component is responsible for coordinating protected database operations.

The Persistence Component shall provide persistence services required by the Operations Component.

Until the Operations Component is implemented, responsibilities assigned to the Operations Component may be performed internally by the Persistence Component in accordance with the Incremental Responsibility principle.

---

## 6.4 Collaboration with the Stewardship Component

The Stewardship Component is responsible for maintaining the health and integrity of persistent storage.

The Persistence Component shall provide controlled database access required by the Stewardship Component.

The Persistence Component shall not perform stewardship responsibilities except where temporarily required during staged implementation.

---

## 6.5 Collaboration with Application Subsystems

Application subsystems shall obtain persistence services exclusively through the Persistence Component.

Application subsystems shall neither establish database connections nor access persistent storage directly.

The Persistence Component shall remain independent of the requesting subsystem.

---

## 6.6 Collaboration Principles

Collaboration with the Persistence Component shall observe the following principles:

* Collaboration occurs only through published services.
* Components remain independent.
* Internal implementation details remain encapsulated.
* Responsibilities shall not overlap.
* Collaboration shall remain stable throughout the lifetime of the Family Book project.

# 7. Internal State

## 7.1 Overview

The Persistence Component maintains the internal state required to provide continuous access to persistent project information.

Internal state remains private to the Persistence Component and shall not be directly accessible by other Database Subsystem components.

---

## 7.2 Connection State

The Persistence Component maintains the state of the active database connection associated with the current Family Book project.

Connection management is an internal responsibility of the Persistence Component.

The representation of the connection is an implementation detail and is not prescribed by this specification.

---

## 7.3 Persistence State

The Persistence Component maintains sufficient internal state to perform published persistence services.

The structure and representation of this state remain implementation decisions provided that the published behaviour defined by this specification is preserved.

---

## 7.4 Encapsulation

The internal state of the Persistence Component shall remain completely encapsulated.

Other Database Subsystem components shall interact with the Persistence Component exclusively through its published services.

Direct access to internal state is prohibited.

---

## 7.5 State Lifetime

The lifetime of the Persistence Component state shall correspond to the lifetime of the active project session.

When a project is opened, the Persistence Component establishes the internal state required to provide persistence services.

When the project is closed, the Persistence Component shall release all internally owned resources associated with that project.

---

## 7.6 State Consistency

The Persistence Component shall preserve a consistent internal state throughout its lifetime.

Persistence requests shall neither expose nor leave the component in a partially established persistence state.

Following unsuccessful persistence operations, the component shall remain capable of providing subsequent persistence services.

## 7.7 Persistence Invariant

At any point during execution, the Persistence Component shall satisfy exactly one of the following conditions:

* No active database connection exists.

or

* Exactly one active database connection exists and is associated with the currently active Family Book project.

No intermediate persistence state shall be externally observable.


# 8. Verification

## 8.1 Objective

Verification demonstrates that the Persistence Component conforms to the architectural responsibilities defined by this specification.

Verification shall confirm the externally observable behaviour of the component rather than its internal implementation.

---

## 8.2 Verification Requirements

Verification shall demonstrate:

* Establishment of a database connection.
* Release of a database connection.
* Preservation of the Persistence Component invariant.
* Successful execution of published persistence services.
* Preservation of component state following unsuccessful persistence operations.
* Correct collaboration with other Database Subsystem components.

---

## 8.3 Verification Principles

Verification shall be performed independently of application subsystems.

Verification shall confirm architectural behaviour without depending upon implementation details.

Successful verification is required before the Persistence Component is approved for operational use.

# 9. Transition to Implementation

## 9.1 Purpose

This specification defines the approved architectural behaviour of the Persistence Component.

Implementation shall preserve the responsibilities, ownership boundaries, collaboration model, and published services defined by this document.

---

## 9.2 Incremental Implementation

The Persistence Component may temporarily perform responsibilities assigned to Database Subsystem components that have not yet been implemented.

Such temporary responsibilities shall remain internal implementation details and shall not alter the published behaviour of the Persistence Component.

When the owning component becomes available, temporary responsibilities shall be transferred without changing the published interface of the Persistence Component.

---

## 9.3 Completion Criteria

The Persistence Component shall be considered complete when:

* All published services have been implemented.
* Component invariants are preserved.
* Verification requirements have been successfully satisfied.
* Temporary implementation responsibilities have been documented.
* The implemented behaviour conforms to this specification.


