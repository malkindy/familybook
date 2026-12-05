# FB-4000-M04 — Family Child Import Implementation Guide

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of this document is to record the investigation, engineering decisions, and implementation approach required to import Family–Child relationships from a GEDCOM file into the Family Book database.

Unlike the previous importer milestones, this milestone does not import new genealogy entities. Instead, it imports the relationships between previously imported Family and Person records.

This document records only observations verified through interactive investigation of the `ged4py` object model and the production genealogy data.

---

# 2. Scope

This document covers the implementation of the Family Child importer responsible for populating the following database table:

```sql
family_child
```

The document describes:

- Investigation of the relevant `ged4py` object model.
- Navigation of Family–Child relationships.
- Resolution of Person and Family references.
- Construction of Family Child relationship records.
- Population of the `family_child` database table.

This document does not cover:

- Person import.
- Family import.
- Publication generation.
- Family tree generation.
- Book layout or rendering.

---

# 3. Prerequisites

The Family Child importer depends upon the successful completion of the previous importer milestones.

The following database tables shall already be populated before this importer executes.

- `person`
- `family`

The importer also assumes that the corresponding GEDCOM reference lookup structures have already been created during the Person and Family import processes.

No new Person or Family records are created during this milestone.

---

# 4. Investigation Methodology

The implementation of the Family Child importer begins with an investigation of the `ged4py` object model.

Rather than relying solely upon the GEDCOM specification or the `ged4py` documentation, every implementation decision is verified through interactive exploration of the actual objects returned by the parser.

The investigation follows the following engineering process:

1. Discover the object.
2. Identify its Python type.
3. Examine its public interface.
4. Inspect its internal structure.
5. Verify its behaviour using the production genealogy.
6. Record the verified observations.
7. Derive the implementation from the verified observations.

Only behaviour verified through experimentation is documented in this guide.

Implementation decisions are based exclusively upon verified observations.

# 5. ged4py Object Model

## 5.1 Overview

The Family Child importer is based upon the `ged4py` object model rather than directly manipulating GEDCOM text.

Understanding the relationship between the principal `ged4py` objects is essential before implementation begins.

Interactive investigation identified four principal object types involved in Family Child navigation.

| Object | Purpose |
|---------|----------|
| `GedcomReader` | Reads and parses the GEDCOM file. |
| `Individual` | Represents a GEDCOM Individual (`INDI`) record. |
| `Record` | Represents a generic GEDCOM record. |
| `Pointer` | Represents a GEDCOM cross-reference relationship between records. |

The following sections describe each object and its role in Family Child import.

---

## 5.2 GedcomReader

The `GedcomReader` object is the entry point into the GEDCOM parser.

Interactive investigation identified the following public interface.

```python
[name for name in dir(g) if not name.startswith("_")]
```

Result:

```text
GedcomLines
dialect
header
index0
read_record
records0
xref0
```

### Engineering Observation

The `records0()` method provides generator-based traversal of GEDCOM records.

The importer therefore processes the GEDCOM as a stream rather than loading the complete genealogy into memory.

---

## 5.3 Individual

An Individual represents one GEDCOM `INDI` record.

Interactive investigation identified the following public interface.

```python
[name for name in dir(indi) if not name.startswith("_")]
```

Result:

```text
dialect
father
freeze
level
mother
name
offset
sex
sub_records
sub_tag
sub_tag_value
sub_tags
tag
value
xref_id
```

### Engineering Observation

The `Individual` class extends the generic `Record` interface by providing convenience properties for commonly used genealogy information, including:

- name
- sex
- father
- mother

All remaining GEDCOM information is accessed through the generic record interface.

---

## 5.4 Record

The `Record` class represents a generic GEDCOM record.

Unlike `Individual`, the Record class exposes no genealogy-specific convenience properties.

Interactive investigation identified the following public interface.

```python
[name for name in dir(record) if not name.startswith("_")]
```

Result:

```text
dialect
freeze
level
offset
sub_records
sub_tag
sub_tag_value
sub_tags
tag
value
xref_id
```

### Engineering Observation

The Record object provides generic access to GEDCOM records through:

- record type (`tag`)
- record value (`value`)
- subordinate records (`sub_records`)

The Family record used during Family Child import is represented by this generic Record class.

---

## 5.5 Pointer

The Pointer class represents a GEDCOM cross-reference between records.

Interactive investigation identified the following public interface.

```python
[name for name in dir(pointer) if not name.startswith("_")]
```

Result:

```text
dialect
freeze
level
offset
parser
ref
sub_records
sub_tag
sub_tag_value
sub_tags
tag
value
xref_id
```

### Engineering Observation

The Pointer object extends the generic Record interface by introducing two pointer-specific members:

- `value`
- `ref`

The `value` property preserves the original GEDCOM cross-reference identifier.

The `ref` property returns the resolved target object referenced by the pointer.

This dual representation allows the importer to work either with the original GEDCOM identifier or with the resolved Python object.

# 6. Family–Child Relationship

## 6.1 Overview

The objective of the Family Child importer is to establish the relationship between previously imported Family and Person records.

Interactive investigation demonstrated that `ged4py` represents these relationships using a combination of generic `Record` objects and `Pointer` objects.

The following sections document the verified relationship model.

---

## 6.2 Family Record

The Family record is represented by a generic `Record` object whose GEDCOM tag is `FAM`.

Interactive investigation showed that the Family record contains a collection of subordinate records representing the members of the family and other family-related information.

Example:

```python
famc.sub_records
```

Example result:

```text
HUSB
WIFE
CHAN
CHIL
CHIL
CHIL
CHIL
```

### Engineering Observation

The Family record itself contains no convenience properties for Husband, Wife or Child.

All family relationships are represented by subordinate records.

---

## 6.3 Family Relationship Pointers

Investigation of the subordinate records demonstrated that the Husband, Wife and Child relationships are represented by instances of the `Pointer` class.

Interactive verification:

```python
type(husb)
type(wife)
type(child)
```

Result:

```text
<class 'ged4py.model.Pointer'>
<class 'ged4py.model.Pointer'>
<class 'ged4py.model.Pointer'>
```

### Engineering Observation

The relationship type is determined solely by the GEDCOM tag associated with the pointer.

Examples:

| GEDCOM Tag | Relationship |
|------------|--------------|
| HUSB | Husband |
| WIFE | Wife |
| CHIL | Child |

The importer therefore processes a single pointer model for all family relationships.

---

## 6.4 Child Pointer

The Child relationship is represented by a Pointer object whose GEDCOM tag is `CHIL`.

Interactive verification:

```python
child.tag
```

Result:

```text
CHIL
```

The Child Pointer contains two complementary representations of the referenced Individual.

Example:

```python
child.value
```

Result:

```text
@X9031@
```

Example:

```python
child.ref
```

Result:

```text
Individual(...)
```

Additional verification:

```python
child.value == child.ref.xref_id
```

Result:

```text
True
```

### Engineering Observation

The Child Pointer simultaneously preserves:

- the original GEDCOM cross-reference identifier;
- the resolved Individual object.

This allows the importer to work with either representation.

---

## 6.5 Child Pointer Metadata

The Child Pointer was investigated to determine whether it contains relationship-specific metadata.

Interactive verification:

```python
child.sub_records
```

Result:

```text
[]
```

Additional verification:

```python
len(child.sub_records)
```

Result:

```text
0
```

### Engineering Observation

No subordinate records were observed.

The Child Pointer contains no additional metadata beyond the relationship itself.

---

## 6.6 Child Relationship Ordering

The Family record preserves Child relationships as an ordered collection of Child Pointers.

Interactive verification:

```python
for i, p in enumerate(
    [r for r in famc.sub_records if r.tag == "CHIL"],
    start=1
):
    print(i, p.value)
```

Result:

```text
1 @X9031@
2 @X9246@
3 @X9247@
4 @X9248@
```

### Engineering Observation

The Child relationships are returned in a deterministic sequence.

The importer shall preserve this sequence when assigning the `child_order` attribute.

Final verification against the original GEDCOM source shall be performed before implementation to confirm that the returned sequence exactly matches the order of the `CHIL` records in the source file.

---

## 6.7 Summary

Interactive investigation established the following verified observations.

1. Family relationships are represented by Pointer objects.
2. Husband, Wife and Child relationships share the same object type.
3. The Child Pointer stores both the original GEDCOM identifier and the resolved Individual object.
4. The Child Pointer contains no subordinate metadata.
5. Child relationships are presented as an ordered sequence.

These observations provide the engineering foundation for the implementation of the Family Child importer.

# 7. Import Design

## 7.1 Overview

The Family Child importer is responsible for populating the `family_child` database table.

Unlike the Person and Family importers, this importer does not create new genealogy entities.

Instead, it establishes relationships between previously imported Family and Person records.

The importer therefore operates exclusively on references to existing entities.

---

## 7.2 Source Data

The importer processes Family records obtained from the GEDCOM parser.

Each Family record is examined for Child relationship pointers.

Conceptually, the importer performs the following steps:

1. Read one Family record.
2. Locate all `CHIL` pointers.
3. Resolve the referenced Individual.
4. Determine the child's position within the family.
5. Create one Family Child relationship.

Each Child Pointer produces exactly one database record.

---

## 7.3 Source Objects

The implementation uses the following verified `ged4py` objects.

| Object | Purpose |
|---------|----------|
| `Record (FAM)` | Represents the family being processed. |
| `Pointer (CHIL)` | Represents the relationship between a family and one child. |
| `Individual` | Represents the referenced child. |

No additional GEDCOM objects participate in the Family Child import process.

---

## 7.4 Imported Data

Each Child Pointer provides the information required to construct one Family Child relationship.

The importer derives the following values.

| Database Column | Source |
|-----------------|--------|
| `family_id` | Previously imported Family |
| `child_person_id` | Previously imported Person referenced by the Child Pointer |
| `child_order` | Sequential position of the Child Pointer within the Family |

No additional values are required.

---

## 7.5 Relationship Resolution

The importer resolves the Family Child relationship using previously imported entities.

The Family importer provides the imported Family identifier.

The Person importer provides the imported Person identifier.

The Child Pointer provides the reference required to locate the imported Person.

No additional parsing of the Individual record is required during this phase.

---

## 7.6 Child Ordering

The importer assigns `child_order` using the sequence of Child Pointers encountered within the Family record.

The first Child Pointer receives order **1**.

Each subsequent Child Pointer increments the order by one.

The importer preserves the original sequence presented by the GEDCOM parser.

No sorting or reordering is performed.

---

## 7.7 Import Output

Each processed Child Pointer produces exactly one Family Child relationship.

Conceptually, the importer generates records of the following form.

| family_id | child_person_id | child_order |
|-----------|----------------:|------------:|
| 125 | 341 | 1 |
| 125 | 342 | 2 |
| 125 | 343 | 3 |
| 125 | 344 | 4 |

The generated records are subsequently persisted to the `family_child` table.

# 8. Import Algorithm

## 8.1 Overview

The Family Child importer processes each Family record independently.

For every Child Pointer encountered within the Family record, one Family Child relationship is created.

No new genealogy entities are created during this phase.

The importer establishes relationships only between previously imported Family and Person records.

---

## 8.2 Import Sequence

The importer performs the following sequence of operations for each Family record.

### Step 1 — Read Family Record

Read one Family (`FAM`) record from the GEDCOM parser.

The Family record represents the current family being processed.

---

### Step 2 — Resolve Imported Family

Using the Family GEDCOM cross-reference identifier, locate the previously imported Family.

The resulting `family_id` becomes the parent identifier for every Child relationship created during this iteration.

---

### Step 3 — Locate Child Pointers

Enumerate the subordinate records belonging to the Family.

Select only records whose GEDCOM tag is:

```text
CHIL
```

Each selected record is represented by a `ged4py.model.Pointer`.

---

### Step 4 — Determine Child Order

The Child relationships are processed in the order presented by the GEDCOM parser.

The importer assigns sequential values beginning with one.

Example:

| Pointer | child_order |
|---------:|------------:|
| First | 1 |
| Second | 2 |
| Third | 3 |
| Fourth | 4 |

The importer preserves the original sequence.

---

### Step 5 — Resolve Child

Each Child Pointer references one Individual.

Using the Child Pointer, locate the previously imported Person.

The resulting `person_id` becomes the value of `child_person_id`.

---

### Step 6 — Create Family Child Relationship

Construct one Family Child relationship using:

| Attribute | Source |
|-----------|--------|
| `family_id` | Imported Family |
| `child_person_id` | Imported Person |
| `child_order` | Sequential Child Pointer position |

---

### Step 7 — Persist Relationship

Insert the completed Family Child relationship into the `family_child` table.

Repeat the process for every remaining Child Pointer.

---

## 8.3 Processing Rules

The importer shall observe the following rules.

1. Every Child Pointer produces exactly one database record.

2. The importer shall not create Person records.

3. The importer shall not create Family records.

4. Child relationships shall be processed in the order returned by the GEDCOM parser.

5. No sorting shall be performed.

6. No relationship metadata is imported because none was observed during investigation.

7. Processing of one Child relationship shall not modify any previously imported Person or Family record.

---

## 8.4 Algorithm Summary

The import process can be summarised as follows.

```text
Read Family

        │

        ▼

Locate Imported Family

        │

        ▼

Enumerate CHIL Pointers

        │

        ▼

For Each Child Pointer

        │

        ├── Resolve Imported Person

        ├── Assign Child Order

        └── Create Family Child Relationship

        │

        ▼

Persist Relationship

        │

        ▼

Next Child

        │

        ▼

Next Family
```

---

## 8.5 Expected Result

Upon completion of the import process, every Child relationship defined within the GEDCOM Family records shall be represented by exactly one corresponding row in the `family_child` database table.

The resulting database preserves:

- the Family–Child relationship;
- the identity of each child;
- the original order of children within each family.

# 9. Verification

## 9.1 Objective

The purpose of verification is to confirm that every Family–Child relationship contained within the GEDCOM file has been correctly imported into the `family_child` table.

Verification confirms both the completeness and correctness of the imported relationships.

---

## 9.2 Verification Scope

The verification process shall confirm:

- Every Family has been processed.
- Every Child relationship has been imported.
- Every Child references an existing Person.
- Every Family references an existing Family.
- Child ordering has been preserved.
- No duplicate relationships exist.

---

## 9.3 Record Count Verification

The total number of imported Family Child relationships shall equal the total number of `CHIL` pointers encountered during GEDCOM processing.

Expected relationship count:

```
Number of CHIL pointers
=
Number of rows in family_child
```

Any discrepancy shall be investigated before continuing with subsequent import phases.

---

## 9.4 Relationship Verification

Each imported record shall satisfy the following conditions.

| Condition | Expected Result |
|-----------|-----------------|
| `family_id` exists | Valid Family record |
| `child_person_id` exists | Valid Person record |
| Relationship is unique | No duplicate rows |
| `child_order` > 0 | True |

---

## 9.5 Referential Integrity Verification

Every imported relationship shall satisfy the database foreign key constraints.

| Foreign Key | Expected Result |
|-------------|-----------------|
| `family_id` | References an existing Family |
| `child_person_id` | References an existing Person |

No orphaned relationships shall exist.

---

## 9.6 Child Ordering Verification

For each imported Family:

1. Child ordering shall begin with **1**.
2. Child ordering shall be continuous.
3. No duplicate order values shall exist.
4. Ordering shall match the sequence of `CHIL` pointers in the original GEDCOM Family record.

Example:

| GEDCOM | Database |
|--------|----------|
| First `CHIL` | `child_order = 1` |
| Second `CHIL` | `child_order = 2` |
| Third `CHIL` | `child_order = 3` |

---

## 9.7 Duplicate Verification

Each Family–Child relationship shall be unique.

The following combinations shall never appear more than once.

| Constraint | Expected Result |
|------------|-----------------|
| `(family_id, child_person_id)` | Unique |
| `(family_id, child_order)` | Unique |

Any duplicate indicates an implementation error.

---

## 9.8 Functional Verification

The imported relationships shall be verified by navigating the imported genealogy.

The following questions shall be answerable directly from the database.

- Who are the children of a given family?
- Which family does a particular child belong to?
- What is the birth order of each child within the family?

Successful answers demonstrate that the importer has correctly preserved the Family–Child relationships.

---

## 9.9 Verification Summary

The Family Child importer shall be considered complete only when all verification checks have been successfully performed.

Successful verification confirms that the `family_child` table accurately represents the Family–Child relationships contained within the source GEDCOM file.

# 10. Engineering Decisions

## 10.1 Purpose

This chapter records the engineering decisions made during the investigation and design of the Family Child importer.

These decisions are based upon interactive exploration of the `ged4py` object model and verification using the production genealogy database.

Recording these decisions provides the rationale behind the implementation and serves as a reference for future maintenance and enhancement.

---

## 10.2 Import Relationships Rather Than Entities

### Decision

The Family Child importer imports relationships rather than genealogy entities.

### Rationale

The Person and Family importers create the primary genealogy entities.

The Family Child importer creates only the association between previously imported Person and Family records.

No new Person or Family records are created during this phase.

---

## 10.3 Use the Pointer Object as the Relationship Source

### Decision

The importer shall process `CHIL` Pointer objects contained within the Family record.

### Rationale

Interactive investigation demonstrated that Family relationships are represented by `ged4py.model.Pointer` objects.

Each `CHIL` Pointer identifies one child belonging to the current Family.

The Pointer provides direct access to both the original GEDCOM reference and the resolved Individual object.

---

## 10.4 Resolve Previously Imported Records

### Decision

The importer shall resolve previously imported Family and Person records using their GEDCOM cross-reference identifiers.

### Rationale

The Family Child importer depends upon the successful completion of the Person and Family importers.

Because both entities already exist within the database, the importer only needs to resolve the corresponding database identifiers before creating the relationship.

---

## 10.5 Preserve GEDCOM Ordering

### Decision

The importer shall preserve the original order of `CHIL` pointers encountered within each Family record.

### Rationale

Interactive investigation demonstrated that the Family record exposes Child Pointers as an ordered sequence.

Preserving this sequence ensures that the imported `child_order` reflects the original genealogy.

---

## 10.6 Do Not Derive Relationship Metadata

### Decision

The importer shall not attempt to derive additional Family–Child relationship attributes.

### Rationale

No relationship-specific metadata was observed during investigation of the Child Pointer.

The importer therefore records only the information explicitly represented by the verified object model.

---

## 10.7 Maintain Import Independence

### Decision

The Family Child importer shall not modify previously imported Person or Family records.

### Rationale

Each importer milestone has a single responsibility.

The Family Child importer is responsible only for constructing Family–Child relationships.

Maintaining this separation simplifies implementation, testing, verification, and future maintenance.

---

## 10.8 Preserve Normalized Database Design

### Decision

The importer shall populate only the `family_child` table.

### Rationale

The database schema separates genealogy entities from genealogy relationships.

Maintaining this separation preserves the normalized database design and avoids duplication of relationship information.

---

## 10.9 Summary

The engineering decisions recorded in this document establish a consistent implementation strategy for the Family Child importer.

The importer:

- imports relationships rather than entities;
- uses `Pointer` objects as the source of relationship information;
- resolves previously imported Person and Family records;
- preserves the original GEDCOM child ordering;
- records only verified relationship information;
- maintains the normalized database design.

These decisions provide the foundation for the implementation of the Family Child importer and ensure consistency with the overall Family Book importer architecture.

