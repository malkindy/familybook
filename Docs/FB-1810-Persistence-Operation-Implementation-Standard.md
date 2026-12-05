# FB-1810 — Persistence Operation Implementation Standard

**Project:** Family Book

**Phase:** Phase 2 – Implementation

**Status:** Draft

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to define the standard methodology for implementing persistence operations within the Family Book Database Subsystem.

The objective is to ensure that every persistence operation is implemented consistently, verified consistently, and integrated into the approved Database Subsystem architecture without altering its published responsibilities or interfaces.

---

## 1.2 Relationship to Other Documents

This specification derives directly from the approved Database Subsystem specifications.

The subsystem architecture is defined by:

- FB-1300 — Database Subsystem Design
- FB-1450 — Persistence Component
- FB-1600 — Operations Component
- FB-1800 — Persistence Operations
- FB-1850 — Operation Catalog

This document defines the standard implementation methodology for persistence operations.

It does not define subsystem architecture, persistence responsibilities, or the operation catalog.

---

## 1.3 Scope

This specification defines:

- the standard implementation structure for persistence operations;
- request contract implementation;
- operation coordination;
- persistence handler implementation;
- verification requirements;
- implementation completion requirements.

This specification does not define:

- database schema;
- application workflows;
- business rules;
- genealogy processing;
- publication processing;
- subsystem architecture.

---

# 2. Objective

## 2.1 Implementation Consistency

Every persistence operation shall be implemented according to a single standardized methodology.

The objective is to ensure that all operations exhibit consistent structure, behaviour, verification, and maintainability throughout the lifetime of the Family Book project.

---

## 2.2 Architectural Stability

The implementation of new persistence operations shall preserve the approved Database Subsystem architecture.

New operations shall extend the subsystem through new request contracts and persistence handlers without modifying the published responsibilities of existing components.

---

## 2.3 Incremental Development

Persistence operations shall be implemented one operation at a time.

Each operation shall be completed, verified, accepted, and frozen before implementation of the next operation begins.

---

# 3. Design Principles

Every persistence operation shall:

- represent exactly one database operation;
- be independent of application workflows;
- preserve the published Operations interface;
- preserve the published Persistence interface;
- remain independent of SQLite implementation details outside the Persistence Component;
- be fully verifiable;
- be implemented incrementally.

Persistence operations shall not introduce architectural changes to the Database Subsystem.

---

# 4. Standard Implementation Structure

Every persistence operation shall consist of the following implementation elements:

1. Request Contract
2. Operations Coordination
3. Persistence Dispatch
4. Persistence Handler
5. Verification
6. Catalog Update

These implementation elements shall be present for every persistence operation.

---

# 5. Request Contract

## 5.1 Purpose

Every persistence operation shall be represented by exactly one request contract.

The request contract defines the information required to execute the persistence operation.

---

## 5.2 Responsibilities

The request contract shall:

- derive from `PersistenceRequest`;
- contain only operation data;
- remain immutable after construction;
- contain no SQL;
- contain no persistence logic;
- remain independent of database implementation.

---

## 5.3 Location

Request contracts shall be implemented in:

```text
familybook/db/contracts.py
```

---

# 6. Operations Coordination

The Operations Component coordinates execution of every persistence operation.

Its responsibilities are limited to:

- validating the request contract;
- validating operational state;
- delegating execution to the Persistence Component;
- returning an `OperationResult`.

The Operations Component shall contain no SQL implementation.

---

# 7. Persistence Dispatch

The Persistence Component shall identify the request type and dispatch execution to the corresponding persistence handler.

Dispatch shall remain internal to the Persistence Component.

Each request type shall have exactly one persistence handler.

---

# 8. Persistence Handler

## 8.1 Purpose

Every persistence operation shall be implemented by one persistence handler.

---

## 8.2 Responsibilities

A persistence handler shall:

- execute the required SQL;
- translate request data into persistent storage;
- retrieve database results where required;
- preserve persistence invariants;
- return the required execution result.

Persistence handlers shall contain no application workflow logic.

---

## 8.3 Naming Convention

Persistence handlers shall use the following naming convention:

```text
_execute_<operation>()
```

Example:

```text
_execute_register_import()
```

---

# 9. Verification

Every persistence operation shall have an associated verification procedure.

Verification shall demonstrate:

- request construction;
- successful dispatch;
- correct SQL execution;
- expected database state;
- correct error handling.

Verification shall complete successfully before implementation continues.

---

# 10. Operation Catalog

After successful verification:

- the operation status shall be updated in FB-1850;
- implementation progress shall be recorded using the approved status values.

---

# 11. Incremental Development Process

Every persistence operation shall be implemented using the following sequence:

```text
Review FB-1850
        │
Request Contract
        │
Operations Coordination
        │
Persistence Dispatch
        │
Persistence Handler
        │
Verification
        │
PASS
        │
Update FB-1850
        │
Commit
```

Implementation shall not proceed to the next operation until the current operation has completed this sequence successfully.

---

# 12. Completion Criteria

A persistence operation shall be considered complete when:

- its request contract has been implemented;
- Operations coordination has been completed;
- Persistence dispatch has been implemented;
- the persistence handler has been implemented;
- verification has passed successfully;
- FB-1850 has been updated;
- the implementation has been accepted into the project baseline.

---

# 13. Summary

This specification defines the standard implementation methodology for persistence operations within the Family Book Database Subsystem.

Every persistence operation shall follow the same implementation structure, preserve the approved subsystem architecture, complete verification successfully, and be recorded in the Operation Catalog before being accepted into the Family Book project baseline.