# 0300 – GEDCOM Import Requirements

## Purpose

This document defines how genealogy information is imported into the application.

The objective of the import process is to extract only the information required to generate the published family book.

The application is not intended to preserve the complete GEDCOM data model.

---

## GI-001 Import Source

The application shall import genealogy data from a valid GEDCOM file.

The imported file shall be treated as the authoritative source for the genealogy.

---

## GI-002 Supported Records

Version 1 shall import only the following GEDCOM record types:

- Individual records (INDI)
- Family records (FAM)

All other record types shall be ignored unless required by future versions.

---

## GI-003 Person Information

For each individual, the importer shall extract:

| GEDCOM Tag | Imported |
|------------|----------|
| INDI | ✓ |
| NAME | ✓ |
| SEX | ✓ |
| BIRT | ✓ (Date only) |
| DEAT | ✓ (Date only) |

The importer shall ignore all other individual attributes.

---

## GI-004 Family Information

For each family, the importer shall extract:

| GEDCOM Tag | Imported |
|------------|----------|
| FAM | ✓ |
| HUSB | ✓ |
| WIFE | ✓ |
| CHIL | ✓ |

Children shall be imported in the same order as they appear in the GEDCOM file.

---

## GI-005 Ignored Information

The following information shall not be imported in Version 1:

- Marriage events
- Divorce events
- Adoption events
- Notes
- Sources
- Citations
- Repositories
- Occupations
- Addresses
- Contact information
- Multimedia
- Witnesses
- Custom GEDCOM extensions

Ignoring these records shall not be considered an import error.

---

## GI-006 Traceability

The original GEDCOM identifiers shall be preserved for:

- Individuals
- Families

These identifiers shall be used only for traceability and import verification.

They shall not be used as internal application identifiers.

---

## GI-007 Validation

The importer shall verify that:

- Every family references existing individuals.
- Every referenced child exists.
- Every referenced father exists.
- Every referenced mother exists.
- Duplicate internal identifiers are not created.

Any inconsistencies shall be reported in the import log.

---

## GI-008 Import Result

Upon successful completion, the importer shall produce a complete genealogy database suitable for automatic chart generation.

No manual editing shall be required before generating the family book.

---

## Design Principle

Importing is a translation process, not a replication process.

The importer converts a GEDCOM file into the application's genealogy model by retaining only the information required to generate the published family book.