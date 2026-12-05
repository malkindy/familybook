# FB-4000-M03 — Family Import Implementation Guide

**Status:** Working Document

**Version:** 1.0

---

# 1. Purpose

This document records the implementation decisions, discoveries, and verified
behavior required to implement Family import (FB-4000-M03).

The purpose of this document is to allow development to resume quickly without
having to rediscover the behavior of the GEDCOM parser or the database design.

Only verified observations are recorded.

---

# 2. Scope

This milestone implements population of the following table:

    family

This milestone does **not** implement:

    family_child

Population of `family_child` is deferred to FB-4000-M04.

---

# 3. Current Project Status

Completed:

- Project creation
- Schema installation
- Import registration
- Person import
- Publication ID generation
- Person verification

Verified against the production genealogy:

- Persons: 3228
- Families: 901
- Child references: 2451

---

# 4. Family Table

```
family

family_id
gedcom_id
spouse_1_id
spouse_2_id
publication_id
```

Current schema:

```
family_id
    INTEGER PRIMARY KEY

gedcom_id
    UNIQUE

spouse_1_id
    REFERENCES person(person_id)

spouse_2_id
    REFERENCES person(person_id)

publication_id
    UNIQUE
```

Both spouse columns are nullable.

The schema allows:

- husband only
- wife only
- husband and wife

The schema prevents both spouse columns referring to the same Person.

---

# 5. GEDCOM Family Record

Typical GEDCOM structure:

```
0 @F123@ FAM

1 HUSB @I15@

1 WIFE @I20@

1 CHIL @I25@

1 CHIL @I26@
```

The Family record contains references to Individuals.

---

# 6. ged4py Investigation

The following behavior has been verified experimentally.

The Family importer shall isolate all ged4py objects inside the parser
phase.

No ged4py object shall be stored outside the parser context.

The parser phase shall construct ImportedFamily objects that contain only
primitive values required by later processing.

---

## 6.1 Reading Families

```
parser.records0("FAM")
```

returns:

```
ged4py.model.Record
```

The verified genealogy contains:

```
901
```

Family records.

---

## 6.2 Family Identity

```
family.xref_id
```

returns:

```
@X10744@
```

This value becomes the Family GEDCOM identifier.

---

## 6.3 Family Structure

```
family.sub_records
```

contains records similar to:

```
HUSB

WIFE

CHAN

CHIL

CHIL

CHIL
```

---

## 6.4 Husband

```
family.sub_tag("HUSB")
```

returns:

```
ged4py.model.Individual
```

It does **not** return a GEDCOM pointer.

Verified properties include:

```
husband.xref_id

husband.name

husband.sex
```

---

## 6.5 Wife

```
family.sub_tag("WIFE")
```

returns:

```
ged4py.model.Individual
```

Verified properties include:

```
wife.xref_id

wife.name

wife.sex
```

---

## 6.6 Children

```
family.sub_tags("CHIL")
```

returns:

```
list[Individual]
```

Each child exposes:

```
child.xref_id

child.name
```

Child import is deferred to FB-4000-M04.

---

# 7. Important Discovery

ged4py resolves references lazily.

The following is valid:

```
with importer.open_source(...) as parser:

    family = ...

    husband = family.sub_tag("HUSB")
```

The following is **not** valid:

```
with importer.open_source(...) as parser:

    families = ...

family.sub_tag("HUSB")
```

Once the parser has been closed,
ged4py can no longer resolve referenced records and raises:

```
ValueError

seek of closed file
```

All calls to:

```
sub_tag()

sub_tags()
```

must therefore occur while the parser remains open.

---

# 8. ImportedFamily

The importer shall construct an intermediate object.

Proposed structure:

```
ImportedFamily

    gedcom_id

    spouse_1_gedcom_id

    spouse_2_gedcom_id
```

The importer shall expose GEDCOM identifiers rather than ged4py objects.

This keeps the Import subsystem independent of the parser implementation.

ImportedFamily

    gedcom_id: str

    spouse_1_gedcom_id: str | None

    spouse_2_gedcom_id: str | None

The importer shall support all valid GEDCOM family structures:

• Husband and Wife
• Husband only
• Wife only

Missing spouses shall be represented as NULL.    

---

# 9. Person Resolution

The Person table already contains:

```
gedcom_id
```

Therefore Family import shall resolve each spouse by:

```
GEDCOM ID

↓

person.person_id
```

using the Person table.

No GEDCOM pointers shall be stored in the database.

Resolve spouse GEDCOM identifiers using the Person table.

Failure to resolve a referenced Person shall be treated as an import error
because all Persons are imported before Families.

Engineering Rule

All traversal of ged4py objects shall be completed before leaving the parser
context.

No ged4py object shall escape the parser scope.

Import order

1. Person
2. Family
3. Family Child

Family import depends on Person import because spouse references are resolved
against existing Person records.

Family Child depends on both Person and Family import because it establishes
relationships between the two.

---

# 10. Publication ID

Family publication identifiers shall be generated during import.

The implementation shall follow the same strategy used for Persons.

Expected format:

```
F-000001

F-000002

...
```

Persistent publication counters are not required.

---

# 11. Import Algorithm

```
Read GEDCOM Family

↓

Read Husband Individual

↓

Read Wife Individual

↓

Extract GEDCOM IDs

↓

Resolve Person IDs

↓

Generate Family Publication ID

↓

Insert Family
```

Children are intentionally excluded from this milestone.

---

# 12. Verification

Expected Family count:

```
901
```

Verification query:

```sql
SELECT COUNT(*)
FROM family;
```

Expected result:

```
901
```

Verify:

- no duplicate GEDCOM IDs
- no duplicate publication IDs
- spouse references resolve successfully
- foreign key constraints succeed

-- Expected family count
SELECT COUNT(*) FROM family;

-- Duplicate GEDCOM IDs
SELECT gedcom_id, COUNT(*)
FROM family
GROUP BY gedcom_id
HAVING COUNT(*) > 1;

-- Duplicate publication IDs
SELECT publication_id, COUNT(*)
FROM family
GROUP BY publication_id
HAVING COUNT(*) > 1;

-- Broken spouse references
SELECT family_id
FROM family
LEFT JOIN person p1 ON p1.person_id = spouse_1_id
LEFT JOIN person p2 ON p2.person_id = spouse_2_id
WHERE (spouse_1_id IS NOT NULL AND p1.person_id IS NULL)
   OR (spouse_2_id IS NOT NULL AND p2.person_id IS NULL);


---

# 13. Deferred to FB-4000-M04

The following work is intentionally excluded:

- family_child population
- child relationship import
- child verification
- relationship integrity verification

---

# 14. Lessons Learned

The following engineering observations were discovered during implementation.

- `family.sub_tag("HUSB")` returns an `Individual`, not a GEDCOM pointer.
- `family.sub_tag("WIFE")` returns an `Individual`.
- `family.sub_tags("CHIL")` returns `list[Individual]`.
- `Individual.xref_id` provides the GEDCOM identifier required for Person lookup.
- Reference resolution is lazy and requires the parser to remain open.
- The importer should convert ged4py objects into Family Book import objects immediately.
- The Import subsystem converts external data into internal import models.

The Persistence subsystem operates only on internal import models and database
identifiers.

Neither subsystem depends directly on ged4py objects.

# Section 7A — Import Design Decisions

The Family importer shall isolate all `ged4py` objects within the parser phase.

No `ged4py` object shall be retained after the parser has been closed.

The importer shall immediately construct `ImportedFamily` objects containing only the primitive values required by later processing.

This ensures that the Import subsystem remains independent of the `ged4py` implementation and avoids failures caused by lazy reference resolution.

---

# Section 8 — ImportedFamily

The importer shall construct an intermediate object representing a Family record.

Proposed structure:

```
ImportedFamily

    gedcom_id: str

    spouse_1_gedcom_id: str | None

    spouse_2_gedcom_id: str | None
```

The importer shall expose only GEDCOM identifiers rather than `ged4py` objects.

The object forms the contract between the Import subsystem and the Persistence subsystem.

Missing spouses shall be represented as `None`.

The importer shall support all valid GEDCOM family structures:

* Husband and Wife
* Husband only
* Wife only

---

# Section 9 — Person Resolution

The Person table already contains:

```
gedcom_id
```

Family import shall resolve each spouse by:

```
GEDCOM ID

↓

person.person_id
```

using the Person table.

No GEDCOM pointers shall be stored in the database.

Failure to resolve a referenced Person shall be treated as an import error because all Persons are imported before Families.

---

# Section 10A — Import Order

Family import depends on the successful completion of Person import.

The required import sequence is:

```
Person

↓

Family

↓

Family Child
```

Person import establishes the database identifiers required to resolve spouse references.

Family Child import depends on both Person and Family because it creates the relationships between them.

---

# Section 12 — Verification

Expected Family count:

```
901
```

Verification query:

```sql
SELECT COUNT(*)
FROM family;
```

Expected result:

```
901
```

Additional verification shall confirm:

* no duplicate GEDCOM identifiers
* no duplicate publication identifiers
* spouse references resolve successfully
* foreign key constraints succeed
* nullable spouse references are stored correctly
* all imported Families possess a publication identifier

Recommended verification queries:

```sql
-- Duplicate GEDCOM identifiers
SELECT gedcom_id, COUNT(*)
FROM family
GROUP BY gedcom_id
HAVING COUNT(*) > 1;

-- Duplicate publication identifiers
SELECT publication_id, COUNT(*)
FROM family
GROUP BY publication_id
HAVING COUNT(*) > 1;

-- Broken spouse references
SELECT family_id
FROM family
LEFT JOIN person p1 ON p1.person_id = spouse_1_id
LEFT JOIN person p2 ON p2.person_id = spouse_2_id
WHERE (spouse_1_id IS NOT NULL AND p1.person_id IS NULL)
   OR (spouse_2_id IS NOT NULL AND p2.person_id IS NULL);
```

---

# Section 14 — Lessons Learned

The following engineering observations were discovered during implementation.

* `family.sub_tag("HUSB")` returns an `Individual`, not a GEDCOM pointer.
* `family.sub_tag("WIFE")` returns an `Individual`.
* `family.sub_tags("CHIL")` returns `list[Individual]`.
* `Individual.xref_id` provides the GEDCOM identifier required for Person lookup.
* Reference resolution is lazy and requires the parser to remain open.
* The importer should convert `ged4py` objects into Family Book import objects immediately.

## Engineering Rules

The following rules apply to all import components:

* All traversal of `ged4py` objects shall be completed before leaving the parser context.
* No `ged4py` object shall escape the parser scope.
* The Import subsystem converts external data into internal import models.
* The Persistence subsystem operates only on internal import models and database identifiers.
* Neither subsystem depends directly on `ged4py` objects.
