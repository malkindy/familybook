# FB-1200 — Database Implementation Architecture

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to define the architecture of the Family Book Database Subsystem.

This specification defines the architectural responsibilities, boundaries, and operational model of the Database Subsystem in conformance with **FB-2000 — Family Book System Architecture**.

It establishes the architectural decisions governing the management of persistent project data throughout the operational lifecycle of the Family Book application.

---

## 1.2 Relationship to Other Documents

This specification conforms to **FB-2000 — Family Book System Architecture**.

This document does not redefine the logical or physical database design.

The logical database structure is defined in **FB-0600 — Logical Database Design**.

The physical database schema is defined in **FB-1000 — Physical Database Schema**.

The SQLite implementation standard is defined in **FB-1100 — SQLite DDL Implementation Standard**.

The executable SQLite schema is implemented in:

```text
src/familybook/db/schema.sql
```

This document defines the architecture governing how the Family Book Database Subsystem manages and interacts with the approved database implementation.
---

## 1.3 Scope

This specification defines the architecture governing the following Database Subsystem responsibilities:

- Database lifecycle
- Database creation
- Schema initialization
- Database opening and closing
- Connection management
- Transaction management
- Schema version management
- Migration strategy
- Database integrity verification
- Backup and recovery
- Responsibilities of the Database Subsystem

This specification does **not** define:

- Logical database design
- Physical database schema
- SQLite DDL implementation
- Genealogy processing
- Publication generation
- User interface behaviour
- Application business rules
- Implementation details of individual components

---

## 1.4 Intended Audience

This specification is intended for architects, developers, maintainers, and future contributors responsible for designing, implementing, or maintaining the Family Book Database Subsystem.

It provides the architectural decisions governing the Database Subsystem while remaining independent of implementation technologies and source code organization.

---

## 1.5 Design Principles

The Database Subsystem architecture shall be governed by the following principles:

- The approved database schema is the single source of truth for persistent project data.
- Database implementation shall not modify or redefine the approved physical schema.
- Database access shall occur exclusively through the services provided by the Database Subsystem.
- The integrity of persistent project data shall take precedence over performance optimizations.
- Future schema evolution shall occur only through approved migration procedures.
- Each Family Book project shall own exactly one SQLite database.
---

# 2. Database Architecture Overview

## 2.1 Overview

The Family Book Database Subsystem is responsible for the creation, initialization, maintenance, and controlled access of the project's SQLite database.

The Database Subsystem provides the authoritative repository for all persistent project data required by the Family Book application.

It ensures that application subsystems interact with the database in a consistent, controlled, and reliable manner throughout the lifecycle of a project.

The Database Subsystem is an infrastructure subsystem within the Family Book architecture.

It provides persistence services to application subsystems but does not implement business responsibilities.
---

## 2.2 Architectural Objectives

The Database Subsystem shall:

- Create and initialize project databases.
- Provide controlled persistence services.
- Preserve the integrity of persistent project data.
- Support reliable operation throughout the project lifecycle.
- Support controlled schema evolution through approved database migrations.
- Protect existing project data during upgrades.
- Maintain compatibility with the approved database schema.
---

## 2.3 Architectural Boundaries

The Database Subsystem is responsible for:

- Project database creation.
- Project database initialization.
- Schema installation.
- Project database opening and closing.
- Database version management.
- Database migration.
- Transaction management.
- Integrity verification.
- Database maintenance operations.
- Database backup and recovery support.

The Database Subsystem is not responsible for:

- Genealogy import.
- Publication generation.
- Theme management.
- PDF generation.
- User interface behaviour.
- Application business rules.

These responsibilities belong to their respective application subsystems.

---

## 2.4 Database as the System of Record

The project database is the authoritative system of record for all persistent project data.

All application subsystems requiring persistent information shall obtain that information through the Database Subsystem.

Likewise, all persistent modifications performed by application subsystems shall be committed through the Database Subsystem.

Application subsystems shall not maintain independent persistent copies of project data outside the approved Database Subsystem architecture.
---

## 2.5 Separation of Responsibilities

The Database Subsystem is responsible for providing persistence services.

Application subsystems consume persistence services while implementing their respective business responsibilities.

This separation allows the Database Subsystem to evolve independently from application business subsystems while preserving stable architectural boundaries.

The Database Subsystem shall not implement application-specific business responsibilities.

Likewise, application subsystems shall not assume responsibility for database lifecycle management or other responsibilities owned by the Database Subsystem.
---

## 2.6 Architectural Principles

The Database Subsystem architecture shall be governed by the following principles:

- A single project database represents one Family Book project.
- The approved database schema is the only supported persistent schema.
- Database access shall occur exclusively through the services provided by the Database Subsystem.
- Schema evolution shall occur only through approved migration procedures.
- The integrity of persistent project data shall take precedence over performance optimizations.
- The Database Subsystem shall remain independent of application business responsibilities.
---

## 2.7 Relationship to Application Subsystems

The Database Subsystem provides persistence services to application subsystems.

Examples of application subsystems include:

- Genealogy Import
- Publication Management
- Theme Management
- Production Management
- Administrative and maintenance utilities

Each application subsystem consumes persistence services according to its own responsibilities.

The Database Subsystem remains responsible for the management of persistent project data and the database lifecycle.

# 3. Database Lifecycle

## 3.1 Overview

The Database Subsystem manages the complete lifecycle of every project database.

The database lifecycle begins when a new Family Book project is created and ends when the project is permanently retired.

Throughout its lifetime, the Database Subsystem is responsible for ensuring that the project database remains available, structurally consistent, and compatible with the approved database schema.

The database lifecycle is independent of application business workflows and is governed exclusively by the responsibilities of the Database Subsystem.
---

## 3.2 Lifecycle Stages

The lifecycle of a project database consists of the following stages:

1. **Creation** — A new project database is created for a Family Book project.
2. **Initialization** — The approved database schema is installed and verified.
3. **Operation** — The project database provides persistence services throughout the active project lifecycle.
4. **Migration** — The project database is upgraded to a newer approved schema version while preserving existing project data.
5. **Maintenance** — Integrity verification and maintenance operations are performed as required.
6. **Backup** — The project database is protected through approved backup procedures.
7. **Retirement** — The project database is permanently retired when the associated project is deleted.
---

## 3.3 Database Ownership

Each Family Book project shall own exactly one project database.

The project database shall remain exclusively associated with its owning project throughout its entire lifecycle.

A project database shall not be shared between multiple projects.

Deleting a project shall permanently retire its project database.

Copying or relocating a project shall preserve the complete project database together with all other project resources.

---

## 3.4 Database Lifetime

A project database is created once during the lifetime of a Family Book project.

Once created, the project database remains associated with its owning project throughout the entire project lifecycle.

The project database shall not be recreated during normal operation.

Schema evolution shall occur exclusively through approved database migration procedures.

The lifetime of the project database is independent of application business workflows and is governed solely by the responsibilities of the Database Subsystem.


---

## 3.5 Database States

Throughout its lifecycle, a project database shall exist in one of the following architectural states:

1. **Not Created** — The project database does not yet exist.
2. **Initializing** — The project database is being created, the approved database schema is being installed, and initialization is in progress.
3. **Ready** — The project database is fully initialized and available to provide persistence services.
4. **Migrating** — The project database is undergoing an approved schema migration.
5. **Maintenance** — The project database is temporarily unavailable while maintenance or integrity verification operations are being performed.
6. **Backup** — The project database is participating in an approved backup operation.
7. **Retired** — The project database has reached the end of its lifecycle and is no longer available for normal operation.

The Database Subsystem shall ensure that state transitions preserve the integrity and consistency of persistent project data.
---

## 3.6 Lifecycle Responsibilities

Throughout the lifecycle of a project database, the Database Subsystem shall be responsible for:

- Creating the project database.
- Initializing the approved database schema.
- Opening and closing the project database.
- Managing database connections.
- Verifying schema compatibility.
- Executing approved database migrations.
- Preserving the integrity of persistent project data.
- Supporting approved backup and recovery procedures.
- Retiring the project database at the end of its lifecycle.

These responsibilities remain exclusively owned by the Database Subsystem throughout the entire lifecycle of the project database.
---

## 3.7 Lifecycle Independence

The lifecycle of a project database is independent of application business workflows.

The Database Subsystem shall manage the complete lifecycle of the project database without requiring knowledge of the business responsibilities implemented by application subsystems.

Application subsystems shall not participate in database lifecycle management.

Likewise, the Database Subsystem shall not participate in application business workflows.

This separation preserves clear responsibility ownership, stable architectural boundaries, and the independent evolution of both the Database Subsystem and application subsystems.

---

# 4. Project Architecture

### 4.1 Overview

A Family Book project is the primary persistent unit managed by the Database Subsystem.

Each project encapsulates all persistent resources required to create, maintain, and publish a single Family Book publication.

The Database Subsystem is responsible for creating, opening, maintaining, and retiring projects throughout their lifecycle.

Each project owns its persistent resources, including its project database, and remains independent of every other project.

The project architecture provides portability, isolation, and long-term preservation of project data.

---

## 4.2 Project Identity

Each Family Book project represents a single independent publication.

A project is uniquely identified by its project database together with its associated persistent resources.

Projects shall remain completely independent of one another.

Each project shall maintain its own project database, imported source data, generated publication artifacts, and configuration information.

The identity of a project shall remain unchanged throughout its lifecycle unless explicitly modified by an approved project management operation.
---

## 4.3 Project Ownership

Each Family Book project shall exclusively own its persistent resources.

Project ownership includes, but is not limited to:

- The project database.
- Imported source data.
- Generated publication artifacts.
- Project configuration information.
- Additional persistent resources created on behalf of the project.

Persistent resources owned by one project shall not be shared with another project.

The Database Subsystem shall preserve project ownership throughout the entire lifecycle of every project.
---

## 4.4 Project Structure

Each Family Book project shall contain all persistent resources required for its complete lifecycle.

A project shall contain the following permanent resources:

- The project database.
- Imported source data.
- Generated publication artifacts.
- Project configuration information.
- Additional persistent resources required by future approved extensions.

The organization of these resources shall ensure that a project remains self-contained, portable, and independent of other projects.

The internal organization of project resources is an implementation detail and may evolve without affecting the architectural responsibilities defined by this specification.
---

## 4.5 Project Components

The Project is realized through a set of collaborating components that collectively manage the lifecycle of a Family Book project.

The Project architecture consists of the following components:

- **Project Component** — Manages the lifecycle of Family Book projects, including project creation, opening, closing, and deletion.
- **Persistence Component** — Provides controlled access to the project database and manages database connections.
- **Operations Component** — Executes database operations on behalf of higher-level application subsystems.
- **Stewardship Component** — Maintains the long-term integrity, consistency, and evolution of the project database.

Each component owns a distinct architectural responsibility.

Components collaborate exclusively through their publicly defined services.

The Project architecture remains stable even though the internal implementation of individual components may evolve independently.
---

## 4.6 Project Lifetime

The lifetime of a Family Book project begins when the project is created and ends when the project is permanently retired.

Throughout its lifetime, a project shall preserve its identity, ownership, and persistent resources.

The Database Subsystem shall ensure that project operations preserve the integrity and consistency of the associated project database.

A project shall remain independent of every other project throughout its lifetime.

The retirement of a project shall retire all persistent resources owned by that project in accordance with the architectural responsibilities defined by this specification.
---

## 4.7 Project Portability

Every Family Book project shall be self-contained.

All persistent resources required to use, maintain, back up, relocate, or archive a project shall remain under the ownership of that project.

A project shall be transferable between supported execution environments without requiring changes to its persistent data or project structure.

Project portability shall be preserved throughout the entire project lifecycle.

The Database Subsystem shall ensure that project portability is not compromised by database management operations.
---
## 4.8 Architectural Principles

The Project architecture shall be governed by the following principles:

- Every Family Book project shall be independent of every other project.
- Every project shall own exactly one project database.
- Every project shall exclusively own its persistent resources.
- Project resources shall remain self-contained and portable.
- Project identity shall remain stable throughout the project lifecycle.
- Project operations shall preserve the integrity and consistency of the associated project database.
- The Project architecture shall remain independent of application business responsibilities.
---

# 5. Project Initialization

## 5.1 Overview

Project initialization is the process by which a new Family Book project becomes operational.

During initialization, the Database Subsystem creates the project database, installs the approved database schema, verifies its structural integrity, and prepares the project for normal operation.

Project initialization is performed exactly once during the lifetime of a project.

Successful completion of project initialization establishes a project that is ready to provide persistence services to application subsystems.
---

## 5.2 Initialization Trigger

Project initialization shall occur immediately after a new Family Book project is created.

Initialization shall be performed exactly once during the lifetime of a project.

The Database Subsystem shall complete project initialization before the project is made available to application subsystems.

If project initialization cannot be completed successfully, the project shall not enter normal operation.

---

## 5.3 Initialization Sequence

Project initialization shall be performed in the following architectural sequence:

1. Create the project database.
2. Establish a database connection.
3. Install the approved database schema.
4. Verify the integrity and compatibility of the installed schema.
5. Prepare the project database for normal operation.
6. Complete project initialization.

Each stage shall complete successfully before the next stage begins.

If any stage fails, project initialization shall terminate immediately and the project shall not enter normal operation.

The Database Subsystem shall ensure that no partially initialized project database is presented to application subsystems.
---

## 5.4 Database Initialization

Database initialization shall establish a new project database in accordance with the approved database architecture.

During database initialization, the Database Subsystem shall:

- Establish a connection to the project database.
- Install the approved database schema.
- Initialize all required database structures.
- Record the approved schema version.
- Verify that the installed database schema is complete and valid.

Database initialization shall complete successfully before the project is made available for normal operation.

The Database Subsystem shall ensure that database initialization is performed exactly once for each project database.

---

## 5.5 Initialization Verification

Upon completion of database initialization, the Database Subsystem shall verify that the project database has been initialized successfully.

Initialization verification shall confirm that:

- The project database is accessible.
- The approved database schema has been installed correctly.
- All required database structures are present.
- The recorded schema version is valid.
- The project database is ready for normal operation.

If initialization verification fails, the project shall not enter normal operation.

The Database Subsystem shall ensure that only successfully verified project databases are made available to application subsystems.

---

## 5.6 Initialization Failure

If project initialization cannot be completed successfully, the Database Subsystem shall terminate the initialization process immediately.

A project that fails initialization shall not enter normal operation.

The Database Subsystem shall ensure that a failed initialization does not expose a partially initialized project database to application subsystems.

Any resources allocated during initialization shall be released or returned to a consistent state before the initialization process terminates.

Initialization failure shall preserve the integrity of persistent project data and shall not affect other existing projects.
---

## 5.7 Initialization Completion

Project initialization is complete when the Database Subsystem has successfully created, initialized, and verified the project database.

Upon successful completion of project initialization:

- The project database shall enter the **Ready** state.
- The project shall become available to application subsystems.
- Persistence services shall become available for normal operation.
- The approved database schema shall be fully installed and verified.
- The project database shall be prepared for future lifecycle operations, including opening, migration, backup, and maintenance.

Successful completion of project initialization establishes a valid Family Book project ready for operational use.
---

## 5.8 Architectural Principles

Project initialization shall be governed by the following principles:

- Project initialization shall occur exactly once during the lifetime of a project.
- The Database Subsystem shall own and control the complete initialization process.
- A project shall not enter normal operation until initialization has completed successfully.
- The approved database schema shall be installed and verified before persistence services become available.
- Initialization shall preserve the integrity and consistency of persistent project data.
- Failed initialization shall not expose a partially initialized project database to application subsystems.
- Project initialization shall establish a valid and operational project database ready for the complete project lifecycle.

# 6. Project Access

## 6.1 Overview

Project access is the process by which an existing Family Book project is opened and made available for normal operation.

During project access, the Database Subsystem locates the project database, establishes the required database connection, verifies schema compatibility, and prepares the project to provide persistence services.

Project access shall preserve the integrity of the project database while ensuring that only valid projects become available to application subsystems.

Project access applies only to previously initialized projects.

---

## 6.2 Access Trigger

Project access shall occur only after a Family Book project has been successfully initialized.

Project access is initiated whenever an existing project is opened for normal operation.

The Database Subsystem shall complete all project access procedures before the project is made available to application subsystems.

If project access cannot be completed successfully, the project shall not enter normal operation.

Project access shall not modify the persistent contents of the project database except where required for approved database maintenance operations.

---

## 6.3 Access Sequence

Project access shall be performed in the following architectural sequence:

1. Locate the requested project.
2. Establish a connection to the project database.
3. Verify the compatibility of the project database schema.
4. Validate the integrity of the project database.
5. Prepare the project database for normal operation.
6. Complete project access.

Each stage shall complete successfully before the next stage begins.

If any stage fails, project access shall terminate immediately and the project shall not enter normal operation.

The Database Subsystem shall ensure that only successfully validated projects are made available to application subsystems.
---

## 6.4 Project Validation

Before a project enters normal operation, the Database Subsystem shall validate the associated project database.

Project validation shall confirm that:

- The project database exists.
- A connection to the project database can be established.
- The approved database schema is present.
- The installed schema is compatible with the current Database Subsystem architecture.
- The project database is structurally valid and ready for normal operation.

If project validation fails, the project shall not enter normal operation.

The Database Subsystem shall ensure that only successfully validated projects are made available to application subsystems.
---

## 6.5 Schema Verification

During project access, the Database Subsystem shall verify that the project database conforms to the approved database schema.

Schema verification shall confirm that:

- The required database structures are present.
- The recorded schema version is supported.
- The installed schema is compatible with the current Database Subsystem architecture.
- No structural inconsistencies prevent normal operation.

If schema verification identifies an incompatible or unsupported schema, the project shall not enter normal operation until the required migration or corrective action has been completed.

The Database Subsystem shall ensure that only projects with verified schema compatibility are made available to application subsystems.
---

### 6.6 Access Failure

If project access cannot be completed successfully, the Database Subsystem shall terminate the access process immediately.

A project that fails access validation shall not enter normal operation.

The Database Subsystem shall ensure that no invalid or partially validated project is made available to application subsystems.

Any database connections established during project access shall be released before the access process terminates.

Project access failure shall preserve the integrity of the project database and shall not affect any other existing projects.

---

## 6.7 Access Completion

Project access is complete when the Database Subsystem has successfully located, connected to, validated, and prepared the project database for normal operation.

Upon successful completion of project access:

- The project database shall enter the **Ready** state.
- The project shall become available to application subsystems.
- Persistence services shall become available for normal operation.
- The approved database schema shall be verified as compatible with the current Database Subsystem architecture.
- The project database shall be prepared to support all subsequent database operations.

Successful completion of project access establishes a valid operational session for an existing Family Book project.

---

## 6.8 Architectural Principles

Project access shall be governed by the following principles:

- Project access shall apply only to previously initialized projects.
- The Database Subsystem shall own and control the complete project access process.
- A project shall not enter normal operation until project access has completed successfully.
- The project database shall be validated before persistence services become available.
- Schema compatibility shall be verified before the project is made available to application subsystems.
- Failed project access shall not expose an invalid or partially validated project.
- Successful project access shall establish a valid operational session for an existing Family Book project.
---

# 7. Database Access Architecture

## 7.1 Overview

The Database Subsystem provides controlled access to persistent project data through its defined architectural services.

Application subsystems do not access the project database directly. Instead, they interact with the Database Subsystem through the services provided by its collaborating components.

The Database Subsystem is responsible for establishing, managing, and terminating database access while preserving the integrity, consistency, and reliability of persistent project data.

Database access shall remain independent of application business responsibilities and shall be governed exclusively by the architectural responsibilities defined by this specification.
---

## 7.2 Access Principles

Database access shall be governed by the following principles:

- All access to persistent project data shall occur through the Database Subsystem.
- Application subsystems shall not establish direct access to the project database.
- Database access shall be provided exclusively through the publicly defined services of the Database Subsystem.
- Database access shall preserve the integrity and consistency of persistent project data.
- The Database Subsystem shall remain solely responsible for connection management, transaction management, and database integrity.
- Database access shall remain independent of application business responsibilities.
---

## 7.3 Access Model

The Database Subsystem provides access to persistent project data through a controlled service-based access model.

Application subsystems shall request database operations through the publicly defined services of the Database Subsystem.

The Database Subsystem shall determine how requested operations are executed, including connection management, transaction management, and integrity verification.

Application subsystems shall remain independent of the physical database implementation and shall not depend upon database-specific technologies or internal database structures.

This access model preserves clear responsibility ownership while allowing the internal implementation of the Database Subsystem to evolve without affecting application subsystems.
---

## 7.4 Connection Management

The Database Subsystem shall manage all connections to the project database.

Application subsystems shall neither establish nor manage database connections directly.

Connection management shall ensure that:

- Database connections are established only when required.
- Connections remain valid throughout the requested database operation.
- Connections are released when no longer required.
- Connection failures do not compromise the integrity or consistency of persistent project data.

The implementation of connection management is an internal responsibility of the Database Subsystem and shall remain transparent to application subsystems.
---

## 7.5 Database Operations

The Database Subsystem shall execute all database operations on behalf of application subsystems.

Application subsystems shall request database operations through the publicly defined services of the Database Subsystem without requiring knowledge of their internal implementation.

The Database Subsystem shall ensure that:

- Each requested operation is executed in accordance with the approved database architecture.
- Database operations preserve the integrity and consistency of persistent project data.
- Database operations are performed within an appropriate transactional context.
- The outcome of each operation is reported to the requesting application subsystem.

The internal implementation of database operations shall remain independent of application business responsibilities.

---

## 7.6 Database Operation Failure

If a database operation cannot be completed successfully, the Database Subsystem shall terminate the operation in a controlled manner.

A failed database operation shall not compromise the integrity or consistency of persistent project data.

The Database Subsystem shall ensure that any active transaction is completed in accordance with the approved transaction management strategy before the operation terminates.

Failure of one database operation shall not affect the correctness of other independent database operations.

The outcome of the failed operation shall be reported to the requesting application subsystem.

The internal handling of database operation failures is an implementation responsibility of the Database Subsystem.
---

## 7.7 Access Completion

Database access is complete when the Database Subsystem has successfully executed the requested database operation while preserving the integrity and consistency of the project database.

Upon successful completion of database access:

- The requested database operation shall be complete.
- The integrity and consistency of persistent project data shall be preserved.
- Any transaction associated with the operation shall be completed in accordance with the approved transaction management strategy.
- The result of the operation shall be returned to the requesting application subsystem.
- Database resources allocated for the operation shall be released or returned to their managed state.

Successful completion of database access establishes a consistent and reliable outcome for the requested database operation.

---
## 7.8 Architectural Principles

Database access shall be governed by the following principles:

- All access to persistent project data shall occur exclusively through the Database Subsystem.
- Application subsystems shall not establish direct access to the project database.
- Database operations shall be executed through the publicly defined services of the Database Subsystem.
- Database access shall preserve the integrity and consistency of persistent project data.
- Transaction management shall be applied whenever required to preserve database consistency.
- The internal implementation of database access shall remain transparent to application subsystems.
- Database access shall remain independent of application business responsibilities.
---

# 8. Transaction Management

### 8.1 Overview

Transaction management ensures that database operations affecting persistent project data are executed safely, consistently, and reliably.

The Database Subsystem is solely responsible for transaction management.

Application subsystems request database operations without requiring knowledge of transaction boundaries or transaction processing.

The Database Subsystem shall determine when transactional protection is required and shall manage the complete lifecycle of every transaction.

Transaction management preserves the integrity, consistency, and recoverability of persistent project data.
---

## 8.2 Transaction Principles

Transaction management shall be governed by the following principles:

- The Database Subsystem shall determine when transactional protection is required.
- Transaction management shall preserve the integrity and consistency of persistent project data.
- Application subsystems shall remain independent of transaction management responsibilities.
- Database operations requiring transactional protection shall be completed as a single controlled unit of work.
- Failed database operations shall not leave persistent project data in an inconsistent state.
- The internal implementation of transaction management shall remain transparent to application subsystems.
---

## 8.3 Transaction Model

The Database Subsystem shall manage database operations using a controlled transaction model.

Each database operation shall be evaluated to determine whether transactional protection is required.

When transactional protection is required, the Database Subsystem shall execute the complete operation as a single atomic unit of work.

Successful completion of a transaction shall preserve the integrity and consistency of persistent project data.

If a transaction cannot be completed successfully, the Database Subsystem shall ensure that the project database is returned to a consistent state before the transaction terminates.

The transaction model shall remain independent of application business responsibilities and database implementation technologies.
---

## 8.4 Transaction Scope

The Database Subsystem shall determine the appropriate scope of each transaction based on the requested database operation.

A transaction shall encompass all database modifications required to complete a single logical operation.

The scope of a transaction shall be sufficient to preserve the integrity and consistency of persistent project data.

Related database modifications shall be performed within the same transaction whenever required to maintain database consistency.

The transaction scope shall be completed before the outcome of the requested database operation is reported to the requesting application subsystem.

The definition and management of transaction scope are internal responsibilities of the Database Subsystem.
---

## 8.5 Read Operations

Read operations retrieve persistent project data without modifying the project database.

The Database Subsystem shall determine whether transactional protection is required for each read operation.

Read operations shall preserve the integrity and consistency of persistent project data.

Read operations shall not modify the project database or alter its structural state.

Application subsystems shall request read operations through the publicly defined services of the Database Subsystem and shall remain independent of the underlying database implementation.

The implementation of read operations is an internal responsibility of the Database Subsystem.
---

## 8.6 Write Operations

Write operations modify persistent project data within the project database.

The Database Subsystem shall determine and apply the appropriate transactional protection for every write operation.

Write operations shall preserve the integrity, consistency, and validity of persistent project data throughout their execution.

All database modifications required to complete a single logical write operation shall be performed within the same transaction.

If a write operation cannot be completed successfully, the Database Subsystem shall ensure that the project database is returned to a consistent state before the operation terminates.

Application subsystems shall request write operations through the publicly defined services of the Database Subsystem and shall remain independent of transaction management and database implementation details.

The implementation of write operations is an internal responsibility of the Database Subsystem.
---

## 8.7 Transaction Completion

A transaction is complete when the Database Subsystem has successfully concluded all transactional responsibilities associated with the requested database operation.

Upon successful transaction completion:

- All modifications performed by the transaction shall be preserved.
- The integrity and consistency of persistent project data shall be maintained.
- The project database shall remain in a valid operational state.
- Any transactional resources allocated for the operation shall be released or returned to their managed state.
- The outcome of the associated database operation shall be made available to the requesting application subsystem.

If transaction completion cannot be achieved successfully, the Database Subsystem shall ensure that the project database is returned to a consistent state before the transaction terminates.

Successful transaction completion establishes a consistent and reliable persistent state for the requested database operation.
---

## 8.8 Architectural Principles

Transaction management shall be governed by the following principles:

- The Database Subsystem shall own and control all transaction management responsibilities.
- The Database Subsystem shall determine when transactional protection is required.
- Database operations requiring transactional protection shall be executed as a single controlled unit of work.
- Transaction management shall preserve the integrity, consistency, and recoverability of persistent project data.
- Failed database operations shall not leave the project database in an inconsistent state.
- The implementation of transaction management shall remain transparent to application subsystems.
- Transaction management shall remain independent of application business responsibilities.
---

# 9. Migration Strategy

## 9.1 Overview

Database migration is the controlled process by which an existing project database is updated to a newer approved database schema while preserving persistent project data.

The Database Subsystem is solely responsible for planning, executing, and verifying database migrations.

Database migration shall occur only when required to maintain compatibility with the approved database architecture.

Throughout the migration process, the Database Subsystem shall preserve the integrity, consistency, and recoverability of persistent project data.

Database migration is a stewardship responsibility and is independent of application business responsibilities.
---

## 9.2 Migration Principles

Database migration shall be governed by the following principles:

- Database migration shall occur only when required to maintain compatibility with the approved database architecture.
- The Database Subsystem shall own and control the complete migration process.
- Database migration shall preserve the integrity, consistency, and recoverability of persistent project data.
- Existing project data shall remain valid following successful migration.
- Database migration shall be performed as a controlled architectural operation rather than as part of normal database access.
- The implementation of database migration shall remain independent of application business responsibilities.
---

## 9.3 Migration Trigger

Database migration shall be considered only when an existing project is opened by a newer version of the Family Book application.

Newly created projects shall always be initialized using the approved schema for the current application version and therefore require no migration.

---

## 9.4 Migration Objectives

A migration shall:

* Preserve existing project data.
* Preserve project integrity.
* Transform the database to the approved schema required by the running application version.
* Leave the project in a fully operational state.

---

## 9.5 Migration Failure

If a migration cannot be completed successfully:

* The migration process shall terminate.
* The project shall not enter normal operation.
* The application shall report the failure to the user.

The application shall not operate on a project whose required migration has not completed successfully.

---

## 9.6 Compatibility

Each released version of the Family Book application shall define the database schema version that it supports.

Projects whose schema version differs from the supported version shall follow the approved migration procedure before normal operation begins.

---

## 9.7 Architectural Principles

Database migration is governed by the following principles:

* Schema evolution shall be controlled.
* Existing project data shall be preserved whenever practical.
* Migration shall produce a fully supported database schema.
* Failed migrations shall not result in a partially migrated project.
* Normal application operation shall begin only after successful migration.

# 10. Integrity Management

## 10.1 Overview

Integrity management defines how the Family Book application preserves the structural and logical integrity of project data throughout the lifetime of a project.

The objective of integrity management is to ensure that the project database remains valid, reliable, and internally consistent during normal operation, maintenance, migration, backup, and recovery.

---

## 10.2 Integrity Principles

The Family Book application shall maintain the integrity of the project database at all times.

Application operations shall preserve database consistency and shall not knowingly introduce invalid or inconsistent project data.

Integrity verification forms part of the normal operation of the database subsystem.

---

## 10.3 Integrity Verification

The application shall verify the integrity of the project whenever appropriate.

Integrity verification may occur during:

* Project opening.
* Project initialization.
* Database migration.
* Recovery operations.
* Other maintenance activities where verification is appropriate.

The scope of integrity verification may evolve in future versions of the application.

---

## 10.4 Integrity Preservation

The database subsystem shall preserve the integrity of all permanent project components.

Application operations shall maintain consistency between:

* The project database.
* Imported genealogy source files.
* Published project artifacts.

No application operation shall intentionally leave the project in an inconsistent state.

---

## 10.5 Integrity Failure

If integrity verification detects that the project is no longer in a valid operational state:

* Normal operation shall not continue.
* The application shall report the failure.
* The application shall prevent further operations that could compromise the project.

Corrective action shall be performed before normal operation resumes.

---

## 10.6 Maintenance Operations

Maintenance operations may be performed to preserve or improve the long-term health of the project database.

Maintenance operations shall not alter the logical content of the project.

Maintenance activities shall preserve all project information while improving or verifying the physical condition of the database where appropriate.

---

## 10.7 Architectural Principles

Integrity management is governed by the following principles:

* Project integrity shall be preserved throughout the project lifecycle.
* Integrity verification shall occur whenever appropriate.
* Integrity failures shall prevent normal operation until resolved.
* Maintenance operations shall preserve project information.
* The database subsystem is responsible for protecting the integrity of the Family Book project.

# 11. Error Handling

## 11.1 Overview

Error handling defines how the Family Book application responds to failures that occur within the database subsystem.

The objective of error handling is to preserve project integrity, prevent data loss, provide meaningful feedback to the user, and ensure that the application remains in a predictable state following an error.

---

## 11.2 Error Handling Principles

Errors shall be detected, reported, and managed in a controlled manner.

The application shall respond to failures in a way that preserves the integrity of the project and minimizes the possibility of additional errors.

Under no circumstances shall the application knowingly continue operating with an invalid or inconsistent project.

---

## 11.3 Error Detection

The database subsystem shall detect failures that occur during:

* Project initialization.
* Project opening.
* Database access.
* Transaction processing.
* Schema migration.
* Integrity verification.
* Maintenance operations.

Detected failures shall be communicated to the appropriate application components for handling.

---

## 11.4 Error Reporting

When a database-related error occurs, the application shall report the error to the user in a clear and understandable manner.

Error reporting shall provide sufficient information to explain the nature of the problem without exposing unnecessary implementation details.

---

## 11.5 Error Recovery

Where practical, the application may recover automatically from non-critical failures.

Automatic recovery shall never compromise the integrity of the project.

When automatic recovery is not possible, the application shall terminate the affected operation in a controlled manner while preserving the project.

---

## 11.6 Failure Containment

Failures shall be contained within the operation in which they occur.

An error affecting one operation shall not compromise unrelated project information or the integrity of other completed operations.

The application shall leave the project in a valid and consistent state following error handling.

---

## 11.7 Architectural Principles

Error handling is governed by the following principles:

* Project integrity takes precedence over operation completion.
* Errors shall be detected and reported promptly.
* Failed operations shall not leave the project in an inconsistent state.
* Automatic recovery shall preserve project integrity.
* Error handling shall be predictable and consistent throughout the application.

# 12. Responsibilities

## 12.1 Overview

This chapter defines the responsibilities of the database subsystem within the overall Family Book application architecture.

The objective is to establish clear architectural boundaries between database management and the application subsystems that depend upon it.

Clearly defined responsibilities promote maintainability, consistency, and future evolution of the Family Book application.

---

## 12.2 Database Subsystem Responsibilities

The database subsystem is responsible for:

* Project database creation.
* Database schema initialization.
* Project opening.
* Database access.
* Transaction management.
* Database migration.
* Integrity management.
* Database maintenance.
* Error handling within the database subsystem.

The database subsystem is not responsible for implementing application business functionality.

---

## 12.3 Application Subsystem Responsibilities

Application subsystems are responsible for implementing the business functions of the Family Book application.

Examples include:

* Importing genealogy information.
* Managing publication data.
* Managing production profiles.
* Generating publications.
* Recording production artifacts.
* Presenting information to the user.

Application subsystems depend upon the database subsystem for persistent storage but do not assume responsibility for database management.

---

## 12.4 Separation of Responsibilities

Database management responsibilities and application business responsibilities shall remain independent.

The database subsystem provides persistence services.

Application subsystems consume those services while implementing Family Book functionality.

This separation promotes a clear and maintainable system architecture.

---

## 12.5 Responsibility Boundaries

The database subsystem shall not contain application-specific business rules.

Likewise, application subsystems shall not perform database lifecycle management, schema management, or other responsibilities assigned to the database subsystem.

Each subsystem shall operate within its defined architectural responsibilities.

---

## 12.6 Architectural Principles

Responsibilities are governed by the following principles:

* Responsibilities shall be clearly defined.
* Responsibilities shall not overlap unnecessarily.
* Database management remains independent of business functionality.
* Application subsystems rely upon the database subsystem for persistence.
* The architecture shall remain modular, maintainable, and extensible.
