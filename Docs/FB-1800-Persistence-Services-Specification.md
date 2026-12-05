# FB-1800 — Operations Component Specification

**Project:** Family Book

**Phase:** Phase 2 – Implementation

**Status:** Draft

---

# 1. Purpose

This specification defines the Operations Component of the Family Book Database Subsystem.

The Operations Component is responsible for coordinating all persistence operations performed within a Family Book project.

It provides the single entry point through which application components request persistence services.

The Operations Component coordinates execution, validates operational state, delegates persistence work to the Persistence Component, and returns structured execution results.

The Operations Component shall contain no SQL implementation.

---

# 2. Scope

This specification defines:

- Responsibilities of the Operations Component
- PersistenceRequest contract
- OperationResult contract
- Operation execution lifecycle
- Operational validation
- Delegation to the Persistence Component
- Operation extensibility
- Verification requirements

This specification does not define:

- Database schema
- SQLite implementation
- SQL generation
- Business-specific operations

---

# 3. Architectural Position

```text
                  Application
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

The Operations Component is the coordinator of all persistence activities.

---

# 4. Design Principles

The Operations Component shall:

- provide a single execution entry point;
- coordinate persistence operations;
- perform no SQL processing;
- remain independent of SQLite implementation details;
- delegate database interaction to the Persistence Component;
- return structured operation results;
- remain extensible without changing its public interface.

---

# 5. Public Interface

The Operations Component exposes one public operation.

```python
execute(
    request: PersistenceRequest
) -> OperationResult
```

No additional execution methods shall be provided.

All persistence capabilities shall be introduced through new request types.

---

# 6. Responsibilities

The Operations Component shall:

- receive persistence requests;
- validate operational state;
- coordinate request execution;
- delegate persistence work;
- return operation results;
- translate internal failures into structured results.

The Operations Component shall not:

- execute SQL;
- open database connections;
- close database connections;
- install the database schema;
- verify the database schema;
- contain business-specific persistence logic.

---

# 7. PersistenceRequest

## 7.1 Purpose

PersistenceRequest represents a request submitted to the Operations Component.

Every executable persistence operation shall derive from this base class.

---

## 7.2 Characteristics

PersistenceRequest shall be:

- immutable after construction;
- self-contained;
- database independent;
- suitable for validation;
- suitable for future serialization if required.

---

## 7.3 Derived Requests

Future implementations may define requests such as:

- ImportGenealogyRequest
- CreatePublicationRequest
- UpdatePublicationRequest
- SetPublicationContentRequest
- RegisterArtifactRequest
- RecordFindingRequest

The base class contains no business-specific data.

---

# 8. OperationResult

## 8.1 Purpose

OperationResult represents the outcome of an executed persistence request.

Every execution shall return exactly one OperationResult.

---

## 8.2 Characteristics

OperationResult shall provide:

- execution status;
- optional diagnostic message;
- optional exception information.

Future implementations may extend this contract.

---

# 9. Operation Lifecycle

Every operation shall follow the same lifecycle.

```text
Receive Request
        │
        ▼
Validate Operational State
        │
        ▼
Delegate to Persistence
        │
        ▼
Receive Result
        │
        ▼
Return OperationResult
```

No operation shall bypass this lifecycle.

---

# 10. Operational Validation

Before delegating a request, the Operations Component shall verify:

- a request has been supplied;
- the Persistence Component is available;
- the subsystem is operational;
- the request is suitable for execution.

Business-specific validation is outside the scope of this component.

---

# 11. Delegation

The Operations Component delegates persistence work to the Persistence Component.

The Persistence Component is responsible for:

- interacting with SQLite;
- executing persistence operations;
- managing database access.

The Operations Component remains responsible for overall operation coordination.

---

# 12. Error Handling

The Operations Component shall detect and report:

- invalid requests;
- invalid operational state;
- persistence failures;
- unexpected execution failures.

Errors shall be represented by OperationResult.

Exceptions shall never be silently ignored.

---

# 13. Extensibility

New persistence capabilities shall be introduced by creating new classes derived from PersistenceRequest.

The public interface of the Operations Component shall remain unchanged.

This ensures long-term API stability.

---

# 14. Verification

The Operations Component shall be verified using:

```text
verification/
    verify_operations.py
```

Verification shall demonstrate:

- successful execution;
- delegation to the Persistence Component;
- operational validation;
- correct error reporting.

---

# 15. Incremental Implementation Strategy

The Operations Component shall be implemented incrementally.

Each capability shall be completed, verified, and committed before introducing the next capability.

Recommended implementation sequence:

| Stage | Capability |
|--------|------------|
| 1 | PersistenceRequest |
| 2 | OperationResult |
| 3 | Basic execute() coordination |
| 4 | Operational validation |
| 5 | First concrete PersistenceRequest |
| 6 | Request dispatching |
| 7 | Transaction coordination |
| 8 | Extended error handling |

Every completed stage shall remain fully operational while subsequent capabilities are added.

---

# 16. Conformance

A conforming implementation shall:

- expose exactly one public execution method;
- coordinate persistence operations;
- delegate persistence work to the Persistence Component;
- execute no SQL directly;
- return an OperationResult for every PersistenceRequest;
- conform to the Persistence Component specification.

---

# 17. Summary

The Operations Component provides the coordination layer of the Family Book Database Subsystem.

It is responsible for receiving persistence requests, validating operational state, coordinating execution, delegating persistence work, and returning structured operation results.

The component deliberately exposes a single public execution interface while allowing new persistence capabilities to be introduced through additional PersistenceRequest subclasses.

This architecture provides a stable, extensible, and implementation-independent coordination layer for all persistence activities within the Family Book system.