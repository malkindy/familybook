# 0100 – Core Data Requirements

## Purpose

The Family Book Generator database shall store only the information required to:

1. Reconstruct the genealogy.
2. Generate all family charts.
3. Display information in the published family book.
4. Support the operation of the application.

The database is intentionally designed for publication generation.

It is **not** intended to be a general-purpose genealogy database, nor a complete implementation of the GEDCOM specification.

Only information required to generate the published family book shall be stored.

---

## DR-001 Person

The application shall maintain one record for every unique individual contained in the imported genealogy.

Each person shall contain the following information:

| Field | Purpose |
|--------|---------|
| Internal Person ID | Primary key used internally by the application. |
| Original GEDCOM Person ID | Preserved for traceability and import verification. Not used as the application identifier. |
| Publication ID | Stable identifier printed in the family book. |
| Given Name | Displayed in charts and the individual index. |
| Surname | Displayed in charts and the individual index. |
| Sex | Required for genealogy structure and chart generation. |
| Birth Date | Displayed in charts and the individual index when available. |
| Death Date | Displayed in charts and the individual index when available. |

No additional personal attributes are required for Version 1.

---

## DR-002 Family

The application shall maintain one record for every family contained in the imported genealogy.

Each family shall contain the following information:

| Field | Purpose |
|--------|---------|
| Internal Family ID | Primary key used internally by the application. |
| Original GEDCOM Family ID | Preserved for traceability and import verification. |
| Publication Family ID | Optional identifier that may be printed in the family book. |
| Father | Reference to one person. |
| Mother | Reference to one person. |

The family record represents the parental unit used for chart generation.

---

## DR-003 Family Children

The application shall maintain the list of children belonging to each family.

Each child relationship shall contain:

| Field | Purpose |
|--------|---------|
| Family ID | Reference to the parent family. |
| Person ID | Reference to the child. |
| Birth Order | Preserves the order of children for chart generation. |

---

## DR-004 Import Metadata

The application shall maintain information about each imported genealogy.

Minimum information:

| Field | Purpose |
|--------|---------|
| Import ID | Internal identifier. |
| Import Date | Audit information. |
| Original Filename | Traceability. |
| GEDCOM Version | Compatibility information. |

---

## Excluded Information

The following GEDCOM information is intentionally excluded from Version 1 because it is not required to generate the published family book:

- Notes
- Sources
- Citations
- Repositories
- Occupations
- Education
- Religion
- Nationality
- Addresses
- Contact information
- Multimedia
- Marriage events
- Divorce events
- Adoption events
- Witnesses
- Custom GEDCOM tags

These items may be supported in future versions if required by new publication features.

---

## Design Principle

Every item stored in the database shall satisfy at least one of the following conditions:

1. It is required to reconstruct the genealogy.
2. It is required to generate the family charts.
3. It is required to display information in the published family book.
4. It is required for the internal operation of the application.

Information that satisfies none of these conditions shall not be stored in Version 1.