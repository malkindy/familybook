# FB-4100 — Import Operation Catalog

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to define the public operations provided by the Family Book Import Subsystem.

These operations constitute the public service interface of the Import Subsystem and define how the remainder of the Family Book software requests genealogy import services.

This document specifies the operations available, their responsibilities, expected behavior, inputs, outputs, and exceptional conditions.

Implementation details are intentionally outside the scope of this specification.

---

## 1.2 Scope

This document defines:

- the public operations of the Import Subsystem;
- the responsibility of each operation;
- the expected behavior of each operation;
- operation inputs and outputs;
- operation success conditions; and
- operation failure conditions.

This document does not define implementation details or internal algorithms.

---

## 1.3 Relationship to Other Specifications

This document supplements FB-4000 — Import Subsystem Architecture.

FB-4000 defines the architectural responsibilities of the Import Subsystem.

This document defines the public operations through which those responsibilities are exercised.

---

# 2. Import Operations

## 2.1 Overview

The Import Subsystem provides a small set of public operations through which external genealogical information may be incorporated into an active Family Book project.

Each operation represents a complete architectural service.

Internal implementation details remain hidden behind these operations.

---

## 2.2 Operation Design Principles

Every import operation shall satisfy the following principles.

- Each operation shall perform one well-defined architectural service.
- Operations shall be independent of external genealogy technologies.
- Operations shall collaborate with the Database Subsystem exclusively through published communication contracts.
- Operations shall preserve the architectural integrity of the active Family Book project.
- Operations shall report success or failure explicitly.

The public operation catalog defines the complete service interface of the Import Subsystem.

---

## 2.3 Operation Summary

| Operation | Purpose |
|-----------|---------|
| Import Source | Import genealogical information from an external genealogy source into the active Family Book project. |

The Import Subsystem exposes a single architectural operation.

Additional capabilities required to complete the import process are internal implementation responsibilities and are intentionally not exposed as public operations.

---

# 3. Operation Specifications

## 3.1 Import Source

### Purpose

Import genealogical information from an external genealogy source into the active Family Book project.

---

### Responsibility

This operation is responsible for:

- acquiring the external genealogy source;
- validating the supplied source;
- interpreting the genealogy information;
- translating external genealogy concepts into the Family Book architectural model;
- collaborating with the Database Subsystem to populate the active Family Book project; and
- reporting the outcome of the import operation.

---

### Preconditions

Before this operation begins:

- a valid Family Book project shall already be open;
- the supplied external source shall be accessible;
- the supplied source shall be supported by the Import Subsystem.

---

### Postconditions

Upon successful completion:

- the external source shall be closed;
- the active Family Book project shall contain the imported genealogical information;
- the resulting project shall remain architecturally consistent.

---

### Success Conditions

The operation succeeds only when:

- the external source has been successfully processed;
- all required genealogy information has been translated;
- collaboration with the Database Subsystem has completed successfully; and
- the resulting Family Book project has been verified.

---

### Failure Conditions

The operation shall fail whenever:

- the external source cannot be located;
- the external source cannot be opened;
- the source is not supported;
- genealogy information cannot be interpreted;
- translation cannot be completed;
- collaboration with the Database Subsystem fails; or
- project verification fails.

Upon failure, the operation shall terminate in a controlled manner while preserving the integrity of the active Family Book project.

---

### Architectural Notes

The Import Source operation is the only public architectural service provided by the Import Subsystem.

All other activities required to perform an import operation—including source management, translation, validation, interaction with external genealogy technologies, and collaboration with the Database Subsystem—are internal implementation responsibilities and are intentionally hidden from clients of the subsystem.

This design preserves a simple public interface while allowing the internal implementation of the Import Subsystem to evolve without affecting the remainder of the Family Book architecture.

---

# 4. Public Interface

## 4.1 Overview

The Import Subsystem exposes a single public component named `Importer`.

The `Importer` component constitutes the sole public entry point into the Import Subsystem.

All requests to import genealogical information shall be performed through this component.

The internal organization of the Import Subsystem is intentionally hidden from its clients.

Accordingly, source adapters, translation components, validation components, and other implementation classes shall not be accessed directly by external subsystems.

---

## 4.2 Public Component

The Import Subsystem publishes the following public component.

| Component | Responsibility |
|-----------|----------------|
| `Importer` | Import genealogical information from an external source into the active Family Book project. |

No other public components are defined by this specification.

---

## 4.3 Public Operation

The `Importer` component shall provide the following public operation.

| Operation | Purpose |
|-----------|---------|
| `import_source()` | Import genealogical information from an external source into the active Family Book project. |

This operation represents the complete public service interface of the Import Subsystem.

---

## 4.4 Operation Contract

The `import_source()` operation shall:

- accept a reference to an external genealogy source;
- acquire and validate the external source;
- interpret the genealogy information;
- translate the genealogy information into the Family Book architectural model;
- collaborate with the Database Subsystem to populate the active Family Book project; and
- report the outcome of the import operation.

The operation shall not expose implementation details associated with external genealogy technologies or internal subsystem components.

---

## 4.5 Component Visibility

The following visibility rules shall apply.

| Component | Visibility |
|-----------|------------|
| `Importer` | Public |
| Source Adapter | Internal |
| GEDCOM Adapter | Internal |
| Translation Components | Internal |
| Validation Components | Internal |

Only the `Importer` component forms part of the architectural contract of the Import Subsystem.

All remaining components are implementation details and may evolve without affecting external subsystems.

---

## 4.6 Public Interface Stability

The public interface defined by this specification constitutes the architectural contract between the Import Subsystem and the remainder of the Family Book software.

Internal implementation may evolve freely provided that the public interface remains unchanged.

Any modification to the public interface shall require revision of this specification before implementation proceeds.

---

## 4.7 Architectural Notes

The Import Subsystem intentionally exposes a minimal public interface.

Although the internal implementation may consist of multiple collaborating components, the subsystem presents a single cohesive architectural service to its clients through the `Importer` component.

This design minimizes subsystem coupling, preserves implementation flexibility, and ensures that future architectural evolution remains transparent to the remainder of the Family Book software.

---