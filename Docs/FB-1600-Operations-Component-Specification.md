# 1. Purpose

## 1.1 Objective

The Operations Component is responsible for executing all database operations on behalf of the Family Book application.

It provides a controlled operational layer between the application services and the Persistence Component.

The Operations Component performs database activities without owning project lifecycle, database connectivity, or database schema management.

Its primary objective is to execute well-defined database operations while preserving the architectural integrity of the Database Subsystem.

# 2. Scope

The Operations Component provides operational access to the Family Book project database.

Its responsibilities include executing data operations required by higher-level application services.

The Operations Component does not determine business rules, manage project sessions, or maintain database infrastructure.

Those responsibilities belong to other Database Subsystem components.

# 3. Architectural Position

## 3.1 Overview

The Operations Component occupies the operational layer of the Family Book Database Subsystem.

It provides the controlled execution environment for all database activities performed by the Family Book application.

The Operations Component receives business requests from higher-level application components and executes those requests through the Persistence Component.

It does not communicate directly with the database management system.

---

## 3.2 Architectural Layer

The Database Subsystem is organized into distinct architectural layers.

Each layer has a single primary responsibility.

```text
                Family Book Application
                         │
                         ▼
                 Project Component
                         │
                         ▼
               Operations Component
                         │
                         ▼
               Persistence Component
                         │
                         ▼
                 SQLite Database
```

---

## 3.3 Component Relationships

The Operations Component communicates with both higher and lower architectural layers.

### Upstream

The Operations Component receives business requests from:

- Project Component
- Import Subsystem
- Publication Subsystem
- Theme Management
- Future application services

### Downstream

The Operations Component requests persistence services from:

- Persistence Component

The Operations Component shall not communicate directly with the database engine.

---

## 3.4 Architectural Responsibilities

The Operations Component is responsible for:

- Executing business operations.
- Coordinating database activities.
- Preserving business rules.
- Requesting persistence services.

The Operations Component is not responsible for:

- Project lifecycle management.
- Database connection management.
- Schema management.
- Database implementation details.

## 3.5 Design Principles

The Operations Component shall observe the following architectural principles.

### Business-Oriented

Operations shall represent complete business activities rather than individual database commands.

### Technology Independent

Operations shall remain independent of the underlying persistence technology.

### Controlled Access

All interaction with persistent storage shall occur through the Persistence Component.

### Single Responsibility

The Operations Component shall execute business operations only.

Responsibilities assigned to the Project Component or the Persistence Component shall not be duplicated.

# 4. Responsibilities

The Operations Component is responsible for executing all approved business operations against a Family Book project.

Each operation shall represent a complete business activity rather than a database command.

The Operations Component translates business requests into persistence activities while preserving the integrity of the Family Book project.

# 5. Operational Services

## 5.1 Overview

The Operations Component provides a collection of operational services to higher-level application components.

Each service represents a complete business operation performed against a Family Book project.

Operational services are independent of the underlying database technology and shall communicate with persistent storage exclusively through the Persistence Component.

Operations shall expose business services rather than database commands.

## 5.2 Operational Service Categories

Operational services are organized according to their business intent.

The initial service categories are:

### Acquisition Services

Acquire information from authoritative external sources.

### Synchronization Services

Maintain consistency between authoritative sources and the project database.

### Retrieval Services

Retrieve information from the project database.

### Publication Services

Prepare information for publication generation.

### Administration Services

Manage Family Book application-owned information.


## 5.3 Import Services

Import Services receive genealogical information from authoritative external sources and populate the Family Book project database.

Initial import services include:

- Import GEDCOM
- Validate GEDCOM
- Preview Import
- Commit Import
- Cancel Import

## 5.4 Synchronization Services

Synchronization Services maintain consistency between the Family Book database and its authoritative genealogical source.

Initial synchronization services include:

- Detect Changes
- Synchronize Database
- Synchronization Preview
- Conflict Detection

## 5.5 Query Services

Query Services provide controlled retrieval of Family Book information.

Typical query services include:

- Retrieve Individual
- Retrieve Family
- Retrieve Source
- Search Individuals
- Search Families
- Search Places
- Search Events

## 5.6 Publication Services

Publication Services prepare database information for publication generation.

Typical services include:

- Retrieve Publication Data
- Retrieve Chart Data
- Retrieve Index Data
- Retrieve Theme Information

## 5.7 Maintenance Services

Maintenance Services support the management of application-owned information.

Typical services include:

- Create Theme
- Update Theme
- Delete Theme
- Create Publication
- Update Publication
- Delete Publication

## 5.8 Service Characteristics

All operational services shall satisfy the following characteristics.

- Business-oriented.
- Deterministic.
- Transaction-safe.
- Database independent.
- Independently verifiable.
- Exception based.

## 5.9 Service Responsibilities

The Operations Component organizes its business capabilities into service groups.

Each service group has a clearly defined responsibility within the Family Book Database Subsystem.

Operational services shall remain independent while collaborating through the common operational behaviour defined by this specification.

### Acquisition Service

The Acquisition Service is responsible for importing genealogical information from approved authoritative sources into a Family Book project.

Its responsibilities include:

- Reading approved external genealogical sources.
- Validating imported information.
- Transforming external information into the Family Book data model.
- Requesting persistence services required to populate the project database.

The Acquisition Service shall not:

- Manage project lifecycle.
- Manage database connectivity.
- Generate publications.
- Modify application-owned configuration.

---

### Synchronization Service

The Synchronization Service is responsible for maintaining consistency between the authoritative genealogical source and the Family Book project database.

Its responsibilities include:

- Detecting additions.
- Detecting modifications.
- Detecting deletions.
- Determining synchronization actions.
- Requesting persistence updates.

The Synchronization Service shall preserve the authoritative ownership of imported genealogical information.

---

### Retrieval Service

The Retrieval Service is responsible for providing controlled access to genealogical information stored within the Family Book project.

Its responsibilities include:

- Retrieving individuals.
- Retrieving families.
- Retrieving places.
- Retrieving events.
- Performing controlled searches.
- Preparing operational results for higher-level application services.

The Retrieval Service shall not modify project information.

---

### Publication Service

The Publication Service is responsible for preparing operational data required by publication generation.

Its responsibilities include:

- Retrieving publication information.
- Retrieving chart information.
- Retrieving index information.
- Retrieving theme information.

The Publication Service prepares publication data only.

Publication document generation remains the responsibility of higher-level publication components.

---

### Administration Service

The Administration Service is responsible for managing application-owned information maintained within a Family Book project.

Its responsibilities include:

- Managing publication definitions.
- Managing themes.
- Managing application metadata.
- Managing other application-owned configuration information.

The Administration Service shall not modify authoritative genealogical information.

# 6. Operational Behaviour

## 6.1 Overview

The Operations Component shall execute all business operations according to a common operational behaviour.

This behaviour provides a consistent execution model for all operational services, regardless of their individual purpose.

Each operation shall execute as a complete business activity while preserving the integrity of the Family Book project.

## 6.2 Standard Operational Sequence

Unless otherwise specified, every operational service shall execute the following sequence.

1. Receive the operational request.
2. Validate the request.
3. Verify operational preconditions.
4. Request persistence services.
5. Verify successful completion.
6. Return the operational result.

Operations shall terminate immediately when an unrecoverable error occurs.

## 6.3 Validation

Operations shall validate all supplied information before requesting persistence services.

Validation responsibilities include, but are not limited to:

- Required information.
- Value consistency.
- Operational preconditions.
- Business rule compliance.

Operations shall not request persistence services when validation fails.

## 6.4 Persistence Interaction

The Operations Component shall obtain all persistent storage services exclusively through the Persistence Component.

The Operations Component shall not establish database connections.

The Operations Component shall not communicate directly with the database management system.

The Operations Component shall remain independent of the underlying persistence technology.

## 6.5 Operational Integrity

Each operational service shall execute as a complete business activity.

Partial completion shall not be reported as successful.

Operations shall preserve the integrity of the Family Book project throughout execution.

## 6.6 Exception Behaviour

Operations shall report exceptional conditions using defined exception types.

Operational services shall not communicate failure by returning status values.

Exceptions shall accurately describe the operational condition encountered.

## 6.7 Deterministic Behaviour

Given identical project data and identical operational requests, an operational service shall produce identical results.

Operational behaviour shall not depend upon undefined or unpredictable execution order.

## 6.8 Operational Independence

Each operational service shall perform a single business activity.

Operational services shall remain independent of one another except where explicit sequencing is defined by higher-level application components.

## 6.9 Completion

Upon successful completion an operational service shall leave the Family Book project in a valid and consistent state.

The completion of one operation shall not invalidate subsequent operations.

# 7. Component Relationships

## 7.1 Overview

The Operations Component collaborates with other Database Subsystem components through well-defined architectural relationships.

Each relationship shall preserve the separation of responsibilities established by the Family Book architecture.

Operations shall neither assume nor duplicate responsibilities assigned to other components.

## 7.2 Relationship with the Project Component

The Project Component is responsible for project lifecycle management.

The Operations Component shall not create, open, close or delete Family Book projects.

The Project Component may invoke operational services when business activities require access to project data.

The Operations Component shall assume that an active project session already exists.

## 7.3 Relationship with the Persistence Component

The Persistence Component provides all persistent storage services required by Operations.

Operations shall obtain persistence services exclusively through the Persistence Component.

Operations shall not establish database connections.

Operations shall not access database implementation details.

## 7.4 Relationship with the Stewardship Component

The Stewardship Component is responsible for maintaining database integrity and long-term health.

Operational services may request stewardship services where required.

The Operations Component shall not duplicate stewardship responsibilities.

## 7.5 Relationship with Higher-Level Application Components

Operational services may be requested by higher-level application components including:

- Project Management
- GEDCOM Import
- Publication
- Theme Management

Additional application services may use the Operations Component provided that architectural boundaries are preserved.

## 7.6 Dependency Rules

The Operations Component shall observe the following dependency rules.

- Operations may depend upon Persistence.
- Operations may request Stewardship services where applicable.
- Operations shall not depend upon SQLite or any other storage technology.
- Operations shall not depend upon project lifecycle implementation.
- Operations shall remain independent of user interface components.

# 8. Operational Constraints

## 8.1 Overview

The Operations Component shall operate within the architectural constraints established by the Family Book Database Subsystem.

These constraints preserve component independence, maintain architectural integrity, and prevent responsibility duplication.

---

## 8.2 Project Independence

The Operations Component shall not manage the lifecycle of Family Book projects.

Operations shall not:

- Create projects.
- Open projects.
- Close projects.
- Delete projects.

Project lifecycle management remains the sole responsibility of the Project Component.

---

## 8.3 Persistence Independence

The Operations Component shall not perform persistence infrastructure activities.

Operations shall not:

- Establish database connections.
- Close database connections.
- Install database schemas.
- Verify database schemas.
- Access database implementation details.

These responsibilities belong exclusively to the Persistence Component.

---

## 8.4 Storage Independence

The Operations Component shall remain independent of the underlying storage technology.

Operational behaviour shall not depend upon:

- SQLite.
- SQL statements.
- Database file structure.
- Physical storage implementation.

---

## 8.5 Business Scope

Operational services shall execute approved Family Book business activities only.

Operations shall not perform activities outside the approved architectural scope.

---

## 8.6 Data Authority

Operational services shall respect the authoritative ownership of Family Book information.

Operations shall not perform unauthorised modification of authoritative genealogical data.

The handling of authoritative data sources is defined by the Family Book architectural principles.

# 9. Error Handling

## 9.1 Overview

The Operations Component shall report operational failures through defined exception types.

Error handling shall provide consistent, predictable, and informative reporting while preserving the integrity of the Family Book project.

---

## 9.2 Exception-Based Reporting

Operational services shall report exceptional conditions using exceptions.

Operations shall not indicate failure through return values or status codes.

---

## 9.3 Operational Integrity

An operation that cannot be completed successfully shall terminate immediately.

Incomplete operations shall not be reported as successful.

---

## 9.4 Error Propagation

Operational services may propagate exceptions originating from lower architectural layers where appropriate.

Operations may also translate lower-level exceptions into business-level operational exceptions when necessary to preserve architectural abstraction.

---

## 9.5 Diagnostic Information

Operational exceptions should provide sufficient information to identify the failed business operation.

Diagnostic information shall assist verification and debugging while remaining independent of implementation details.

# 10. Verification Requirements

## 10.1 Overview

The Operations Component shall be independently verifiable.

Verification shall demonstrate compliance with this specification independently of higher-level application components.

---

## 10.2 Service Verification

Each operational service shall have one or more verification procedures demonstrating correct behaviour.

Verification shall include both successful and exceptional execution.

---

## 10.3 Behaviour Verification

Verification shall confirm that operational services comply with the behavioural model defined by this specification.

---

## 10.4 Boundary Verification

Verification shall demonstrate that the Operations Component preserves its architectural boundaries.

Verification shall confirm that Operations does not assume responsibilities assigned to other Database Subsystem components.

---

## 10.5 Regression Verification

Verification procedures shall support regression testing following implementation changes.

Successful regression verification shall demonstrate that existing operational behaviour has been preserved.

# 11. Future Expansion

## 11.1 Overview

The Operations Component has been designed to support future expansion while preserving the architectural principles established by the Family Book Database Subsystem.

Future enhancements shall maintain compatibility with the responsibilities and constraints defined by this specification.

---

## 11.2 Additional Operational Services

Future versions may introduce additional operational services provided that they remain consistent with the architectural responsibilities defined by this specification.

---

## 11.3 Additional Consumers

Additional Family Book components may utilise the Operations Component provided that architectural boundaries are preserved.

---

## 11.4 Architectural Stability

Future expansion shall not alter the primary responsibilities of the Operations Component.

The Operations Component shall remain responsible for executing business operations on behalf of higher-level application components.

