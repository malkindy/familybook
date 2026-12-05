# FB-1850 — Operation Catalog

**Project:** Family Book

**Phase:** Phase 2 – Implementation

**Status:** Living Document

---

# 1. Purpose

This document defines the complete catalog of persistence operations supported by the Family Book Database Subsystem.

It provides a single authoritative register of all operation requests implemented through the Operations Component.

The document serves as both the implementation roadmap and the implementation status register.

---

# 2. Scope

This specification identifies:

- every persistence operation;
- the request class implementing the operation;
- the coordinating component;
- the persistence component;
- the verification program;
- implementation status.

Operational behaviour is defined by FB-1800.

---

# 3. Operation Categories

The Family Book system defines two categories of operations.

## 3.1 Genealogy Operations

Authoritative GEDCOM data.

Characteristics:

- create only during import;
- read thereafter;
- never updated;
- never deleted individually.

---

## 3.2 Production Operations

Application-owned data.

Characteristics:

- create;
- read;
- update;
- delete where permitted.

---

# 4. Operation Catalog

| ID | Operation | Request Class | Result | Status |
|----|-----------|---------------|--------|--------|
| OP-001 | Import Genealogy | ImportGenealogyRequest | OperationResult | Planned |
| OP-002 | Get Person | GetPersonRequest | OperationResult | Planned |
| OP-003 | Get Person by GEDCOM ID | GetPersonByGedcomIdRequest | OperationResult | Planned |
| OP-004 | Get Family | GetFamilyRequest | OperationResult | Planned |
| OP-005 | Search Persons | SearchPersonsRequest | OperationResult | Planned |
| OP-006 | Search Families | SearchFamiliesRequest | OperationResult | Planned |
| OP-007 | Get Import Information | GetImportInformationRequest | OperationResult | Planned |
| OP-008 | Get Genealogy Statistics | GetGenealogyStatisticsRequest | OperationResult | Planned |

---

| ID | Operation | Request Class | Result | Status |
|----|-----------|---------------|--------|--------|
| OP-101 | Create Production Profile | CreateProductionProfileRequest | OperationResult | Planned |
| OP-102 | Update Production Profile | UpdateProductionProfileRequest | OperationResult | Planned |
| OP-103 | Delete Production Profile | DeleteProductionProfileRequest | OperationResult | Planned |
| OP-104 | Create Publication | CreatePublicationRequest | OperationResult | Planned |
| OP-105 | Update Publication | UpdatePublicationRequest | OperationResult | Planned |
| OP-106 | Delete Publication | DeletePublicationRequest | OperationResult | Planned |
| OP-107 | Set Publication Content | SetPublicationContentRequest | OperationResult | Planned |
| OP-108 | Get Publication Content | GetPublicationContentRequest | OperationResult | Planned |
| OP-109 | Set Theme Property | SetThemePropertyRequest | OperationResult | Planned |
| OP-110 | Get Theme Property | GetThemePropertyRequest | OperationResult | Planned |
| OP-111 | Set Profile Value | SetProfileValueRequest | OperationResult | Planned |
| OP-112 | Register Artifact | RegisterArtifactRequest | OperationResult | Planned |
| OP-113 | Record Finding | RecordFindingRequest | OperationResult | Planned |
| OP-114 | Replace Current Theme | ReplaceCurrentThemeRequest | OperationResult | Planned |
---

# 5. Operation Status

Operations shall use one of the following implementation states.

| Status | Meaning |
|---------|---------|
| Planned | Operation identified but not implemented. |
| In Progress | Currently being implemented. |
| Implemented | Code complete. |
| Verified | Verification completed successfully. |
| Frozen | Implementation accepted and committed. |

---

# 6. Traceability

Every operation shall have:

- one request class;
- one coordinating entry through Operations.execute();
- one verification program;
- one implementation status.

---

# 7. Incremental Development

Operations shall be implemented one at a time.

No operation shall be marked as Verified until its verification program has passed successfully.

No operation shall be marked as Frozen until accepted into the project baseline.

---

# 8. Summary

This document provides the authoritative implementation register for all persistence operations supported by the Family Book Database Subsystem.