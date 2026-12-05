# FB-1700 — Persistence Framework

**Project:** Family Book
**Phase:** Phase 2 – Implementation
**Document Status:** Draft

---

# 1. Purpose

The Persistence Framework defines the subsystem responsible for the persistent storage of Family Book domain data.

It provides a database-independent abstraction layer between application components and the physical database implementation. The framework exposes a consistent set of contracts and services that enable application components to create, retrieve, update, and delete domain entities without requiring any knowledge of SQL, SQLite, or other database-specific technologies.

The Persistence Framework is a core infrastructure component of the Family Book architecture.

---

# 2. Scope

This specification defines:

* Persistence architecture
* Public contracts
* Public services
* Internal framework components
* Request processing lifecycle
* Validation
* Transaction management
* Identity management
* Error handling
* Conformance requirements

This specification does **not** define:

* Business rules
* User interface behaviour
* Application workflows
* Database schema
* SQL implementation
* Physical storage structures

Those topics are defined in their respective specifications.

---

# 3. Objectives

The Persistence Framework shall:

* Provide a single persistence mechanism for the application.
* Isolate application components from database implementation details.
* Support transactional consistency.
* Validate requests before execution.
* Provide deterministic behaviour.
* Support future database implementations.
* Produce consistent execution results.
* Support reliable error reporting.

---

# 4. Architectural Principles

The framework shall conform to the following principles.

## 4.1 Separation of Concerns

Application components shall not interact directly with the physical database.

---

## 4.2 Database Independence

No public contract shall expose database-specific concepts.

---

## 4.3 Single Responsibility

Each framework component shall have one clearly defined responsibility.

---

## 4.4 Interface-Based Communication

Communication between the application and the persistence subsystem shall occur only through the published contracts.

---

## 4.5 Immutability

Persistence requests shall be immutable after creation.

---

## 4.6 Transactional Integrity

Each persistence operation shall execute within a valid transaction context.

---

## 4.7 Deterministic Processing

Given identical requests and identical database state, the framework shall produce identical results.

---

# 5. High-Level Architecture

```text
                     Application Layer
+-----------------------------------------------------------+
|                                                           |
|     Any Component Requiring Persistent Storage            |
|                                                           |
+----------------------------+------------------------------+
                             |
                             |
                    PersistenceRequest
                             |
                             v
+-----------------------------------------------------------+
|                 Persistence Framework                     |
|-----------------------------------------------------------|
|                                                           |
|  Validation Service                                       |
|  Transaction Manager                                      |
|  Identity Resolver                                        |
|  Persistence Engine                                       |
|  Error Manager                                            |
|                                                           |
+----------------------------+------------------------------+
                             |
                             |
                     Database Provider
                             |
                             v
                   Physical Database Engine
```

The Persistence Framework defines the only supported mechanism through which application components interact with persistent storage.

---

# 6. Public Contracts

The framework exposes two public contracts.

| Contract           | Purpose                                           |
| ------------------ | ------------------------------------------------- |
| PersistenceRequest | Describes a persistence operation to be executed. |
| PersistenceResult  | Describes the outcome of a persistence operation. |

No other contract shall be required for communication between application components and the Persistence Framework.

---

# 7. Public Services

The Persistence Framework shall provide the following logical services.

| Service           | Description                                   |
| ----------------- | --------------------------------------------- |
| Persist           | Store a new entity.                           |
| Retrieve          | Read an existing entity.                      |
| Update            | Modify an existing entity.                    |
| Delete            | Remove an existing entity.                    |
| Validate          | Verify a request before execution.            |
| Begin Transaction | Start a transaction context.                  |
| Commit            | Permanently save all successful operations.   |
| Rollback          | Cancel all operations within the transaction. |

The implementation language and programming interfaces are outside the scope of this document.

---

# 8. PersistenceRequest Contract

## 8.1 Purpose

A PersistenceRequest represents a single atomic persistence operation.

Each request specifies **what** shall be persisted.

It never specifies **how** the persistence is performed.

---

## 8.2 Characteristics

A PersistenceRequest shall be:

* Immutable
* Self-contained
* Database independent
* Serializable
* Deterministic

---

## 8.3 Structure

Each PersistenceRequest shall contain:

| Field             | Description                            |
| ----------------- | -------------------------------------- |
| Entity Type       | Logical entity being processed.        |
| Operation         | Requested persistence operation.       |
| Entity Identifier | Identifier of the target entity.       |
| Property Values   | Collection of logical property values. |
| Metadata          | Optional execution metadata.           |

---

## 8.4 Supported Operations

The framework recognises the following logical operations.

* CREATE
* RETRIEVE
* UPDATE
* DELETE

Individual implementations may initially support only a subset of these operations.

---

## 8.5 Entity Identifier

The entity identifier uniquely identifies the logical entity referenced by the request.

The identifier format is implementation-defined.

The identifier shall not expose database implementation details.

---

## 8.6 Property Values

Property values represent logical business data.

They shall not contain:

* SQL statements
* Database row identifiers
* Table names
* Column names
* Prepared statements
* Database-specific expressions

---

## 8.7 Metadata

Metadata provides optional execution context.

Typical examples include:

* Request origin
* Correlation identifier
* Execution timestamp
* Diagnostic information

Metadata shall never be stored as domain data unless explicitly required by another specification.

---

# 9. PersistenceResult Contract

## 9.1 Purpose

A PersistenceResult represents the outcome of a processed PersistenceRequest.

---

## 9.2 Structure

Each PersistenceResult shall contain:

| Field             | Description                           |
| ----------------- | ------------------------------------- |
| Success           | Indicates successful execution.       |
| Entity Identifier | Identifier of the affected entity.    |
| Operation         | Executed operation.                   |
| Messages          | Informational or validation messages. |
| Errors            | Execution errors, if any.             |

---

## 9.3 Characteristics

PersistenceResult objects shall:

* accurately describe execution outcome
* contain structured diagnostic information
* never expose database implementation details

---

# 10. Internal Framework Components

The Persistence Framework consists of the following logical components.

---

## 10.1 Validation Service

Responsible for validating every PersistenceRequest before execution.

Validation shall occur before any database interaction.

---

## 10.2 Transaction Manager

Responsible for:

* creating transactions
* committing transactions
* rolling back transactions
* ensuring transactional consistency

---

## 10.3 Identity Resolver

Responsible for resolving entity identifiers used within the persistence process.

The resolver hides implementation-specific identifier handling from application components.

---

## 10.4 Persistence Engine

Responsible for translating logical persistence operations into physical database operations.

The Persistence Engine is the only component permitted to communicate directly with the database provider.

---

## 10.5 Error Manager

Responsible for:

* classifying errors
* recording diagnostic information
* constructing PersistenceResult error information

---

# 11. Request Processing Lifecycle

Every persistence request shall follow the same lifecycle.

1. Request creation
2. Request submission
3. Validation
4. Transaction acquisition
5. Identity resolution
6. Persistence execution
7. Transaction completion
8. Result creation
9. Result return

Each stage shall complete successfully before the next stage begins.

---

# 12. Validation

The Validation Service shall verify:

* request completeness
* supported operation
* supported entity type
* required properties
* property data types
* property constraints
* identifier validity

Validation failures shall prevent execution.

---

# 13. Transaction Management

The framework shall guarantee transactional consistency.

The Transaction Manager shall ensure that:

* completed transactions are committed
* failed transactions are rolled back
* partial updates are not persisted
* transaction boundaries remain consistent

---

# 14. Error Handling

Errors shall be classified into one of the following categories.

| Category          | Description                           |
| ----------------- | ------------------------------------- |
| Validation Error  | Invalid request.                      |
| Constraint Error  | Constraint violation.                 |
| Transaction Error | Transaction failure.                  |
| Persistence Error | Failure during persistence execution. |
| Internal Error    | Unexpected framework failure.         |

Errors shall be reported through PersistenceResult.

---

# 15. Extensibility

The Persistence Framework shall support future enhancements without requiring changes to application components.

Possible enhancements include:

* additional database providers
* caching
* audit logging
* asynchronous persistence
* performance monitoring
* distributed persistence
* bulk operations

Such enhancements shall preserve the public contracts defined by this specification.

---

# 16. Conformance

A conforming implementation of the Persistence Framework shall:

* implement all public contracts defined by this specification
* preserve database independence
* validate requests before execution
* provide transactional consistency
* isolate database implementation details
* return a PersistenceResult for every processed request
* expose no database-specific concepts through public contracts

---

# 17. Summary

The Persistence Framework establishes a stable architectural boundary between application components and persistent storage.

By providing well-defined contracts, validation, transaction management, identity resolution, and database-independent services, the framework ensures that persistent storage remains reliable, maintainable, extensible, and independent of both application logic and physical database implementation.
