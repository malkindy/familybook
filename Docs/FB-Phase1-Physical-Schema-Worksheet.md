# Family Book — Phase 1 Physical Schema Worksheet

**Status:** WORKING
**Authority:** FB-1000
**Purpose:** Pre-DDL representation of the frozen physical schema.

This worksheet translates the frozen FB-1000 physical design into a form
close to executable SQLite DDL.

It does not replace FB-1000.

Where FB-1000 defines a requirement but deliberately leaves the exact SQL
representation to implementation, the resulting Phase 1 implementation
decision is identified explicitly.

---

# 1. Table: `person`

## 1.1 Columns

| Column | SQLite Type | Null | Primary Key | Unique |
|---|---|---:|---:|---:|
| `person_id` | INTEGER | NO | YES | — |
| `gedcom_id` | TEXT | NO | — | YES |
| `sex` | TEXT | NO | — | — |
| `given_name` | TEXT | YES | — | — |
| `surname` | TEXT | YES | — | — |
| `name_original` | TEXT | YES | — | — |
| `birth_date_qualifier` | TEXT | YES | — | — |
| `birth_calendar` | TEXT | YES | — | — |
| `birth_year` | INTEGER | YES | — | — |
| `birth_month` | INTEGER | YES | — | — |
| `birth_day` | INTEGER | YES | — | — |
| `birth_end_calendar` | TEXT | YES | — | — |
| `birth_end_year` | INTEGER | YES | — | — |
| `birth_end_month` | INTEGER | YES | — | — |
| `birth_end_day` | INTEGER | YES | — | — |
| `birth_date_original` | TEXT | YES | — | — |
| `death_date_qualifier` | TEXT | YES | — | — |
| `death_calendar` | TEXT | YES | — | — |
| `death_year` | INTEGER | YES | — | — |
| `death_month` | INTEGER | YES | — | — |
| `death_day` | INTEGER | YES | — | — |
| `death_end_calendar` | TEXT | YES | — | — |
| `death_end_year` | INTEGER | YES | — | — |
| `death_end_month` | INTEGER | YES | — | — |
| `death_end_day` | INTEGER | YES | — | — |
| `death_date_original` | TEXT | YES | — | — |
| `publication_id` | TEXT | NO | — | YES |

## 1.2 Primary Key

    person_id INTEGER PRIMARY KEY

`person_id` is internal SQLite identity.

It is independent of:

    gedcom_id
    publication_id

It is not required to survive a complete GEDCOM replacement.

## 1.3 Uniqueness

    UNIQUE (gedcom_id)

    UNIQUE (publication_id)

`gedcom_id` identifies the Person within the current authoritative GEDCOM.

`publication_id` is the publication-facing Person identity for the current
working genealogy.

Neither shall be derived from `person_id`.

## 1.4 Sex Constraint

SQLite shall enforce:

    CHECK (
        sex IN ('M', 'F')
    )

No `UNKNOWN` value is permitted in Version 1.

## 1.5 Name Fields

    given_name
    surname
    name_original

are nullable `TEXT`.

`name_original` preserves the supported source representation.

A separate authoritative `display_name` column shall not be created.

Display-name construction is derived application/publication behaviour.

## 1.6 Genealogical Date Representation

Birth and death use the same physical structure.

Primary boundary:

    qualifier
    calendar
    year
    month
    day

Optional range-end boundary:

    end_calendar
    end_year
    end_month
    end_day

Source fidelity:

    *_date_original

The structured components represent the authoritative source calendar.

Calculated alternate-calendar representations shall not be persisted as
additional authoritative dates.

## 1.7 Date Qualifiers

Permitted values:

    EXACT
    ABT
    BEF
    AFT
    BET

SQLite shall enforce for birth:

    birth_date_qualifier IS NULL
    OR birth_date_qualifier IN ('EXACT', 'ABT', 'BEF', 'AFT', 'BET')

and equivalently for death.

## 1.8 Calendar Values

Permitted Version 1 values:

    GREGORIAN
    HIJRI

SQLite shall constrain:

    birth_calendar
    birth_end_calendar
    death_calendar
    death_end_calendar

to those values when non-NULL.

## 1.9 Date Precision

Missing precision shall remain `NULL`.

Examples:

    1947

becomes:

    year  = 1947
    month = NULL
    day   = NULL

and:

    MAR 1947

becomes:

    year  = 1947
    month = 3
    day   = NULL

and:

    12 MAR 1947

becomes:

    year  = 1947
    month = 3
    day   = 12

SQLite and Python shall not manufacture missing precision.

## 1.10 Date Structural Constraints — Phase 1 Implementation Decision

FB-1000 requires simple structural date rules to be protected by SQLite
`CHECK` constraints while calendar-specific validation may remain in Python.

The Phase 1 SQLite representation shall therefore enforce the following
structural invariants for both birth and death.

### No Date

Where no supported date exists:

    qualifier = NULL
    calendar  = NULL
    year      = NULL
    month     = NULL
    day       = NULL

and all range-end fields shall be `NULL`.

### Date Present

Where a supported date exists:

    qualifier IS NOT NULL
    calendar  IS NOT NULL
    year      IS NOT NULL

Month and day remain optional according to source precision.

### Component Dependency

If:

    month IS NOT NULL

then:

    year IS NOT NULL

If:

    day IS NOT NULL

then:

    month IS NOT NULL
    year IS NOT NULL

### Numeric Structural Ranges

Where present:

    month BETWEEN 1 AND 12

and:

    day BETWEEN 1 AND 31

These are structural checks only.

Calendar-specific day validity remains Python responsibility.

### BET Range

Where:

    qualifier = 'BET'

the second boundary shall contain at minimum:

    end_calendar IS NOT NULL
    end_year IS NOT NULL

`end_month` and `end_day` remain nullable according to source precision.

### Non-BET Date

Where:

    qualifier <> 'BET'

all range-end fields shall be `NULL`.

### End-Boundary Component Dependency

If:

    end_month IS NOT NULL

then:

    end_year IS NOT NULL

If:

    end_day IS NOT NULL

then:

    end_month IS NOT NULL
    end_year IS NOT NULL

## 1.11 Python-Level Date Validation

Python application/import logic shall validate:

    calendar-specific date validity
    Gregorian month/day validity
    Hijri calendar validity
    range ordering where determinable
    GEDCOM date interpretation
    qualifier semantics
    source precision preservation
    calendar conversion

For example, SQLite may structurally permit:

    day = 31
    month = 4

because both values are individually in range.

Python shall determine that 31 April is not a valid Gregorian date.

## 1.12 Foreign Keys

None.

The `person` table does not contain a per-row Import foreign key.

The current Import establishes provenance for the current working genealogy
as a whole.

## 1.13 Explicitly Absent

The Person table shall not contain:

    gedcom_import_id
    family_id
    father_id
    mother_id
    parent_family_id
    spouse_id
    display_name
    marriage_status
    notes
    biography
    comments
    address
    telephone
    email
    social-media information
    chart coordinates
    page coordinates
    repetition counters
    derived age
    birth_hijri_year
    birth_hijri_month
    birth_hijri_day
    death_hijri_year
    death_hijri_month
    death_hijri_day

## 1.14 Indexes

FB-1000 requires indexes where justified by known Family Book operations but
does not prescribe additional explicit Person indexes in the examined
Person/date sections.

Do not create speculative indexes.

The uniqueness requirements on:

    gedcom_id
    publication_id

shall be enforced at database level.

Additional implementation indexes shall be introduced only where justified
by known access patterns.

## 1.15 DDL Status

    READY FOR DDL TRANSLATION

The exact SQLite `CHECK (...)` expressions still need to be written from the
structural invariants recorded above, but no additional Person-domain design
decision is currently required.

---

# 2. Table: `family`

## 2.1 Columns

| Column | SQLite Type | Null | Primary Key | Unique |
|---|---|---:|---:|---:|
| `family_id` | INTEGER | NO | YES | — |
| `gedcom_id` | TEXT | NO | — | YES |
| `spouse_1_id` | INTEGER | YES | — | — |
| `spouse_2_id` | INTEGER | YES | — | — |
| `publication_id` | TEXT | NO | — | YES |

## 2.2 Primary Key

    family_id INTEGER PRIMARY KEY

`family_id` is internal SQLite identity for the Family within the current
working genealogy.

It is independent of:

    gedcom_id
    publication_id

It is not required to survive complete GEDCOM replacement.

## 2.3 Uniqueness

SQLite shall enforce:

    UNIQUE (gedcom_id)

    UNIQUE (publication_id)

## 2.4 Spouse References

The Family contains two nullable structural spouse/parent positions:

    spouse_1_id
    spouse_2_id

They do not independently encode:

    sex
    husband/wife terminology
    chart left/right position
    visual ordering
    marriage status

Both are nullable because a supported Family may contain only one known
spouse/parent.

## 2.5 Foreign Keys

    spouse_1_id
        REFERENCES person(person_id)
        ON DELETE RESTRICT

    spouse_2_id
        REFERENCES person(person_id)
        ON DELETE RESTRICT

Deleting a referenced Person shall not silently damage the Family
relationship.

## 2.6 Spouse Integrity Constraint

Where both spouse positions are populated, they shall identify different
Persons.

SQLite shall enforce:

    CHECK (
        spouse_1_id IS NULL
        OR spouse_2_id IS NULL
        OR spouse_1_id <> spouse_2_id
    )

## 2.7 Cross-Table / Import Validation

A valid Family must contain at least:

    one spouse/parent
    OR
    one family_child relationship

Because this rule spans `family` and `family_child`, it shall be enforced
through application/import validation rather than a simple `family`
table `CHECK`.

A Person occupying:

    spouse_1_id
    spouse_2_id

must not simultaneously occur as a child of that same Family.

This is also application/import validation because it spans tables.

## 2.8 Multiple Family Participation

A Person may participate as a spouse/parent in multiple Families.

No uniqueness constraint shall prohibit the same Person from appearing in
different Family rows.

A Person may also be a child in one Family and a spouse/parent in another.

## 2.9 Referential Behaviour

Deleting a Person referenced as a spouse:

    ON DELETE RESTRICT

Deleting a Family does not delete any Person.

Dependent `family_child` rows are handled by the foreign key defined on
`family_child.family_id`.

## 2.10 Explicitly Absent

The Family table shall not contain:

    gedcom_import_id
    husband_id
    wife_id
    marriage record
    marriage date
    marriage status
    divorce information
    child_1_id
    child_2_id
    child_3_id
    chart coordinates
    page coordinates
    generated placement information

## 2.11 Indexes

FB-1000 requires indexes where justified by known Family Book operations but
does not prescribe additional explicit Family indexes in the examined
Family section.

Do not create speculative indexes.

The uniqueness requirements on:

    gedcom_id
    publication_id

shall be enforced at database level.

Additional implementation indexes shall be introduced only where justified
by known access patterns.

## 2.12 DDL Status

    READY FOR DDL TRANSLATION

---

# 3. Table: `family_child`

## 3.1 Columns

| Column | SQLite Type | Null | Primary Key | Unique |
|---|---|---:|---:|---:|
| `family_child_id` | INTEGER | NO | YES | — |
| `family_id` | INTEGER | NO | — | composite |
| `child_person_id` | INTEGER | NO | — | composite |
| `child_order` | INTEGER | NO | — | composite |

## 3.2 Primary Key

    family_child_id INTEGER PRIMARY KEY

This is internal identity for the Family-to-child relationship row.

## 3.3 Family Foreign Key

    family_id INTEGER NOT NULL
        REFERENCES family(family_id)
        ON DELETE CASCADE

Every Family Child relationship belongs to an existing Family.

If an approved operation deletes a Family, its dependent Family Child
relationship rows shall be deleted with it.

This does not delete any Person.

## 3.4 Child Person Foreign Key

    child_person_id INTEGER NOT NULL
        REFERENCES person(person_id)
        ON DELETE RESTRICT

Every Family Child relationship references an existing Person.

A referenced child Person shall not be silently deleted.

## 3.5 Child Relationship Uniqueness

The same Person shall not occur twice as a child of the same Family.

SQLite shall enforce:

    UNIQUE (
        family_id,
        child_person_id
    )

## 3.6 Child Order

    child_order INTEGER NOT NULL

`child_order` shall be a positive integer.

SQLite shall enforce:

    CHECK (
        child_order > 0
    )

`child_order` represents deterministic sibling ordering for Family Book
processing.

It is not:

    an X coordinate
    a page position
    a Person Box position
    a left-to-right rendering guarantee

## 3.7 Child Order Uniqueness

Within a Family, two children shall not occupy the same order position.

SQLite shall enforce:

    UNIQUE (
        family_id,
        child_order
    )

## 3.8 Cross-Table / Import Validation

A `child_person_id` must not identify a Person occupying:

    spouse_1_id
    spouse_2_id

of the same Family.

This rule spans `family` and `family_child` and shall therefore be enforced
through application/import validation.

## 3.9 Multiple Parent Families

The physical structure shall permit a Person to occur as a child in more
than one Family where the imported genealogy legitimately requires it.

Therefore do not create:

    UNIQUE (child_person_id)

The application/import rules determine whether the imported structure is
valid.

## 3.10 Referential Behaviour

Deleting a Family:

    family_child.family_id
        ON DELETE CASCADE

Deleting a child Person:

    family_child.child_person_id
        ON DELETE RESTRICT

There shall be no Person cascade deletion.

## 3.11 Explicitly Absent

The Family Child table shall not duplicate:

    Person names
    Person sex
    Person dates
    Person Publication IDs
    Family Publication IDs
    chart coordinates
    page coordinates
    generated chart placement
    biological/adoptive/foster relationship types

unless a future approved requirement changes the Version 1 boundary.

## 3.12 Indexes

FB-1000 requires indexes where justified by known Family Book operations but
does not prescribe additional explicit Family Child indexes in the examined
relationship section.

Do not create speculative indexes.

The database-level uniqueness requirements are:

    UNIQUE (family_id, child_person_id)

    UNIQUE (family_id, child_order)

Additional implementation indexes shall be introduced only where justified
by known access patterns.

## 3.13 DDL Status

    READY FOR DDL TRANSLATION

---

# 4. Core Genealogy Relationship Model

The first three physical application-data tables form the core genealogy
relationship structure:

                         person
                         ▲    ▲
                        /      \
                       /        \
              spouse_1          spouse_2
                     \          /
                      \        /
                       ▼      ▼
                        family
                           │
                           │ 1:N
                           ▼
                    family_child
                           │
                           │
                           ▼
                         person
                         child

The database preserves genealogy structure.

It does not preserve generated chart appearances or layout geometry.

One Person row may participate in multiple Families and may appear multiple
times in generated charts without duplication of the Person record.

---

# 5. Phase 1 Rules Established So Far

SQLite foreign-key enforcement shall be enabled for application database
connections:

    PRAGMA foreign_keys = ON;

Internal database identifiers use:

    INTEGER PRIMARY KEY

and remain distinct from GEDCOM and publication-facing identities.

Missing optional text values shall normally use:

    NULL

rather than empty strings.

Simple structural integrity shall be protected through SQLite constraints
where practical.

Cross-table genealogy semantics and calendar-specific date validity shall
be validated by Python where they cannot appropriately be expressed as
simple SQLite constraints.

Generated chart layout, coordinates, connector geometry, page assignment,
HTML, CSS, SVG and PDF content remain derived information and are not part
of these genealogy tables.

---

# 6. Current Worksheet Position

Recorded from FB-1000:

    person          READY FOR DDL TRANSLATION
    family          READY FOR DDL TRANSLATION
    family_child    READY FOR DDL TRANSLATION

Next physical table to be extracted:

    import

No SQL schema has yet been generated from this worksheet.

# 4. Table: `import`

The `import` table stores provenance for the GEDCOM source that established
the current working genealogy.

Version 1 maintains one current working genealogy and therefore one current
successful Import provenance record.

The table is not an import-history table.

A failed or rejected GEDCOM import shall not replace the current successful
Import provenance.

---

## 4.1 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `import_id` | INTEGER | NO | — | YES | — |
| `original_filename` | TEXT | NO | — | — | — |
| `source_hash` | TEXT | NO | — | — | — |
| `gedcom_version` | TEXT | YES | — | — | — |
| `character_encoding` | TEXT | YES | — | — | — |
| `source_application` | TEXT | YES | — | — | — |
| `imported_at` | TEXT | NO | — | — | — |
| `person_count` | INTEGER | YES | — | — | — |
| `family_count` | INTEGER | YES | — | — | — |
| `family_child_count` | INTEGER | YES | — | — | — |

---

## 4.2 Primary Key

    import_id INTEGER PRIMARY KEY

`import_id` is the internal SQLite identity of the current Import provenance
record.

It is not:

- a Person identity;
- a Family identity;
- a GEDCOM record identifier; or
- a publication-facing identifier.

The current genealogy relationship to the Import record is contextual.

`person`, `family`, and `family_child` do not require an `import_id`
foreign key.

---

## 4.3 Source Provenance

The following columns preserve information about the GEDCOM source that
successfully established the current working genealogy:

    original_filename TEXT NOT NULL
    source_hash TEXT NOT NULL
    gedcom_version TEXT
    character_encoding TEXT
    source_application TEXT

### `original_filename`

Stores the original GEDCOM filename for human-readable source traceability.

Example:

    family-2026.ged

The filename shall not be used as Person, Family, or genealogy identity.

### `source_hash`

Stores a cryptographic hash calculated from the GEDCOM source file.

The hash identifies the exact file content used to establish the current
working genealogy.

Files having different filenames but identical content may therefore have
the same source hash.

The source hash is provenance information and shall not be interpreted as
persistent Person or Family identity.

### `gedcom_version`

Where available from the GEDCOM header, stores the declared GEDCOM version.

This value may support:

- validation;
- diagnostics;
- compatibility checking; and
- import traceability.

### `character_encoding`

Where available or reliably detected, stores source encoding information
relevant to import processing.

This is provenance and diagnostic metadata.

Imported Family Book text uses the application's Unicode representation;
the source encoding does not determine the application's internal text
representation.

### `source_application`

Where reliably available from the GEDCOM header, stores the identity of
the genealogy application that produced the GEDCOM.

This is optional diagnostic and provenance information.

---

## 4.4 Import Timestamp

Column:

    imported_at TEXT NOT NULL

`imported_at` records when the GEDCOM successfully became the source of the
current working genealogy.

A consistent machine-readable timestamp representation shall be used.

An attempted import that fails and never becomes the current working
genealogy shall not alter the successful current Import timestamp.

### Implementation Decision Still Required

FB-1000 does not define the exact timestamp representation.

The implementation shall therefore define the canonical machine-readable
format before final DDL/application implementation is frozen.

The selected representation shall remain consistent throughout the
application.

---

## 4.5 Optional Import Statistics

The table may retain compact statistics describing the successful current
import:

    person_count INTEGER
    family_count INTEGER
    family_child_count INTEGER

These values provide provenance, verification, and diagnostic information.

They do not replace the actual relational records contained in:

    person
    family
    family_child

The statistics are optional.

Where a statistic is not retained, its value may remain:

    NULL

Where populated, the value shall be non-negative.

---

## 4.6 CHECK Constraints

The database shall enforce:

    CHECK (
        person_count IS NULL
        OR person_count >= 0
    )

    CHECK (
        family_count IS NULL
        OR family_count >= 0
    )

    CHECK (
        family_child_count IS NULL
        OR family_child_count >= 0
    )

These constraints prevent negative import statistics while permitting the
optional statistics to remain `NULL`.

---

## 4.7 Foreign Keys

    None

The `import` table does not require foreign keys to:

    person
    family
    family_child

Likewise, those genealogy tables do not require an `import_id` foreign key.

Version 1 maintains only one current working genealogy.

The current Import record therefore provides provenance for the current
genealogy as a whole rather than through repeated foreign keys on every
genealogy row.

---

## 4.8 One-Current-Import Rule

Version 1 shall contain only the Import provenance corresponding to the
current successful working genealogy.

Conceptually:

    one current working genealogy
                │
                ▼
    one current Import provenance record

The `import` table is not a historical collection of previous imports.

When a new GEDCOM successfully replaces the current genealogy, the previous
Import provenance is replaced.

A failed import shall not replace the current Import provenance.

### Enforcement

FB-1000 assigns enforcement of the one-current-Import-provenance rule to
the application.

No additional SQLite constraint shall be invented solely to enforce a
single-row table unless a later approved implementation decision explicitly
defines such a mechanism.

---

## 4.9 GEDCOM Source File Retention

The complete GEDCOM source file shall remain external to SQLite.

The database shall not store the complete GEDCOM as:

- a BLOB;
- a large TEXT field; or
- another duplicated database representation merely for archival purposes.

The application may retain a controlled external copy of the `.ged` file
where required by the approved file-management workflow.

SQLite stores the justified provenance information rather than the complete
GEDCOM source file.

---

## 4.10 GEDCOM Record Identifiers

GEDCOM cross-reference identifiers such as:

    @I37@
    @F12@

do not belong in the `import` table as collections of source identifiers.

They are preserved on their corresponding current genealogy records:

    person.gedcom_id
    family.gedcom_id

These identifiers support:

- source traceability;
- relationship resolution;
- diagnostics; and
- supported genealogy processing.

They are meaningful within the current GEDCOM source and are not assumed
to remain stable across complete GEDCOM replacements.

---

## 4.11 No Import History

Version 1 shall not retain previous genealogy populations or Import
provenance merely to create an import-history system.

The database shall not retain historical collections of:

    previous import records
    previous person populations
    previous family populations
    previous family_child populations
    previous GEDCOM versions
    import-to-import genealogy changes

When a new GEDCOM successfully replaces the current genealogy, the previous
working genealogy ceases to be current database state.

This replacement does not remove unrelated persistent Family Book
configuration or deliberately retained Production Artifact evidence.

---

## 4.12 Replacement Boundary

The following data belongs to the replaceable current genealogy:

    import
    person
    family
    family_child

The following Family Book information is persistent independently of a
GEDCOM replacement:

    publication
    publication_content
    theme_property
    production_profile
    production_profile_value
    production_artifact
    production_finding

Therefore, successful GEDCOM replacement conceptually performs:

    REPLACE:

        import
        person
        family
        family_child

    RETAIN:

        publication
        publication_content
        theme_property
        production_profile
        production_profile_value
        production_artifact
        production_finding

A genealogy replacement shall not destroy unrelated Family Book
configuration.

---

## 4.13 Atomic Replacement / Transaction Behaviour

GEDCOM replacement shall be atomic.

The incoming GEDCOM shall be parsed and validated before it is permitted to
become the current working genealogy.

Conceptually:

    incoming GEDCOM
          │
          ▼
    parse + validate
          │
      ┌───┴───┐
      │       │
    invalid  valid
      │       │
      ▼       ▼
    reject   prepare candidate
                  │
                  ▼
            validate candidate
                  │
              ┌───┴───┐
              │       │
            invalid  valid
              │       │
              ▼       ▼
            reject   begin transaction
                         │
                         ▼
                  replace current:
                      import
                      person
                      family
                      family_child
                         │
                         ▼
                  final integrity
                    validation
                         │
                    ┌────┴────┐
                    │         │
                  failure   success
                    │         │
                    ▼         ▼
                 rollback    commit

If replacement fails, the previous valid current genealogy and its Import
provenance shall remain intact.

The database shall never be left with a mixture such as:

    new import + old persons

or:

    new persons + old families

or:

    new families + incomplete family_child relationships

The final installation of the replacement genealogy shall occur through an
SQLite transaction or equivalent approved atomic mechanism.

This behaviour is primarily application/import transaction logic rather
than additional columns in the `import` table.

---

## 4.14 Import-Level Validation

Before a candidate genealogy becomes the current working genealogy, the
application shall validate at minimum:

    supported GEDCOM structure
    required Person information
    required sex information
    Person cross-reference integrity
    Family cross-reference integrity
    spouse/parent references
    child references
    duplicate supported GEDCOM identifiers
    Family Child uniqueness
    deterministic child order
    required publication-facing identity
    genealogical date representation
    required relationship consistency
    database referential integrity

Additional validation shall follow the approved GEDCOM Import
Specification.

Validation failure shall prevent the candidate genealogy from becoming
current.

These are primarily Python/import-level validation responsibilities and
shall not be incorrectly converted into arbitrary `import` table CHECK
constraints.

---

## 4.15 Unsupported GEDCOM Information

Information present in GEDCOM but outside the approved Family Book import
requirements shall not automatically be persisted.

The existence of additional GEDCOM information does not justify additional
database:

    tables
    columns
    relationships

The importer may report ignored or unsupported information where useful,
but the SQLite schema shall remain limited to the approved Family Book
requirements.

---

## 4.16 Explicitly Absent

The `import` table shall not contain:

    complete GEDCOM BLOB
    complete GEDCOM TEXT
    Person GEDCOM identifiers
    Family GEDCOM identifiers
    previous Import history
    previous genealogy populations
    genealogy change history

The genealogy tables shall not contain:

    import_id

merely to associate every current row with the single current Import
provenance.

No additional historical-import structure shall be introduced for
Version 1.

---

## 4.17 Uniqueness

No column-level or compound uniqueness requirement is explicitly defined
for the `import` table by FB-1000.

In particular, no uniqueness constraint shall currently be invented for:

    original_filename
    source_hash
    imported_at

The one-current-Import rule is an application-level lifecycle rule rather
than a uniqueness rule on one of these values.

---

## 4.18 Indexes

No additional `import` table index is currently justified by an explicit
FB-1000 access requirement.

The table contains only the provenance for the current working genealogy
and is therefore expected to contain at most the current provenance record
under the Version 1 application model.

Do not create speculative indexes.

---

## 4.19 Implementation Decisions Still Required

The following implementation details are intentionally not fixed by the
current FB-1000 physical definition:

### Timestamp Representation

The exact machine-readable representation for:

    imported_at

must be selected.

### Source Hash Algorithm

The cryptographic algorithm used to calculate:

    source_hash

must be selected.

These are implementation decisions.

They shall be resolved before the corresponding import implementation is
considered frozen.

They do not require additional database columns.

---

## 4.20 Proposed SQL Shape

The table is now sufficiently defined conceptually as:

    import
    ──────────────────────────────────────

    import_id
        INTEGER PRIMARY KEY

    original_filename
        TEXT NOT NULL

    source_hash
        TEXT NOT NULL

    gedcom_version
        TEXT

    character_encoding
        TEXT

    source_application
        TEXT

    imported_at
        TEXT NOT NULL

    person_count
        INTEGER

    family_count
        INTEGER

    family_child_count
        INTEGER

with:

    CHECK (
        person_count IS NULL
        OR person_count >= 0
    )

    CHECK (
        family_count IS NULL
        OR family_count >= 0
    )

    CHECK (
        family_child_count IS NULL
        OR family_child_count >= 0
    )

Foreign keys:

    None

Additional indexes:

    None currently justified

---

## 4.21 DDL Status

    READY SUBJECT TO IMPLEMENTATION DECISIONS

The physical columns, primary key, nullability, and explicit SQLite CHECK
constraints are sufficiently defined.

Before implementation of the complete import subsystem is frozen, the
following shall still be selected:

    imported_at timestamp representation
    source_hash cryptographic algorithm

The one-current-Import rule and atomic genealogy replacement are
application/import workflow responsibilities and do not prevent the table
structure itself from being translated into SQLite DDL.

No additional constraint, index, foreign key, or historical Import
structure shall be invented without an approved requirement.

# 5. Table: `publication`

## 5.1 Purpose

The `publication` table represents the persistent Family Book Publication.

Family Book Version 1 uses:

    one Family Book database
        =
    one Publication

The Publication persists independently of replacement of the current
working genealogy.

A successful GEDCOM replacement shall therefore not delete or recreate
the Publication.

---

## 5.2 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `publication_id` | INTEGER | NO | — | YES | — |
| `production_profile_id` | INTEGER | NO | — | — | — |
| `created_at` | TEXT | NO | — | — | — |
| `updated_at` | TEXT | NO | — | — | — |

---

## 5.3 Primary Key

    publication_id INTEGER PRIMARY KEY

`publication_id` is the internal relational identity of the Publication.

It is distinct from:

    person.publication_id
    family.publication_id

Those two columns are publication-facing genealogy identifiers.

`publication.publication_id` identifies the persistent Publication row.

Because the Publication survives GEDCOM replacement, this primary key may
remain unchanged when the current working genealogy is replaced.

---

## 5.4 Production Profile Reference

Column:

    production_profile_id INTEGER NOT NULL

Foreign key:

    production_profile_id
        REFERENCES production_profile(production_profile_id)
        ON DELETE RESTRICT

The Publication shall always reference a valid Production Profile.

The selected Production Profile contains the technical production
requirements used for final output.

The Publication shall not duplicate those technical properties.

The referenced Production Profile cannot be deleted while it remains
selected by the Publication.

The Publication must first be deliberately reassigned to another valid
Production Profile.

The detailed structure of:

    production_profile

will be recorded when that table is reached in FB-1000.

---

## 5.5 Creation Timestamp

Column:

    created_at TEXT NOT NULL

The application records when the persistent Publication row was created.

The timestamp shall use the application's consistent machine-readable
timestamp representation.

GEDCOM replacement shall not change:

    created_at

---

## 5.6 Modification Timestamp

Column:

    updated_at TEXT NOT NULL

The application records the most recent modification of persistent
Publication configuration.

The following operations shall not by themselves modify this value:

    GEDCOM replacement
    chart regeneration
    browser-preview regeneration
    PDF regeneration

Changes to separately stored:

    publication_content
    theme_property
    production_profile

follow the rules applicable to those entities and do not automatically
represent modification of the Publication row itself.

---

## 5.7 One-Publication Rule

Version 1 shall contain exactly one Publication for one Family Book
database.

Conceptually:

    Family Book database
            │
            └── publication
                    exactly one row

This rule is enforced by the application.

FB-1000 does not define an additional SQLite CHECK, UNIQUE constraint,
singleton key, or other database mechanism for enforcing this rule.

Do not invent such a constraint during Phase 1 DDL generation.

---

## 5.8 Relationship to Current Genealogy

The `publication` table does not contain:

    import_id
    gedcom_source_id

There is one current working genealogy in the Version 1 database.

The Publication and current genealogy coexist within the same Family Book
database and are combined by application/generation logic.

A successful GEDCOM replacement replaces:

    import
    person
    family
    family_child

but does not automatically replace:

    publication
    publication_content
    theme_property
    production_profile
    production_profile_value
    production_artifact
    production_finding

---

## 5.9 Publication Content Separation

Authored publication material is not stored directly in `publication`.

It belongs to:

    publication_content

This includes:

    title
    subtitle
    introduction
    acknowledgements
    dedication
    explanatory text

The `publication` table therefore remains deliberately small.

---

## 5.10 Theme Relationship

The Publication uses the current Family Book Theme configuration.

Version 1 does not require:

    theme_id

in the `publication` table.

The current Theme is represented by:

    theme_property

The Publication therefore does not select a Theme through a foreign key.

---

## 5.11 Fixed System Properties

The following are fixed Version 1 system characteristics and are not
stored as Publication configuration:

    language = Arabic
    reading direction = RTL

The database shall therefore not contain Publication columns such as:

    language
    reading_direction

These rules are implemented by the application and publication-generation
system.

---

## 5.12 Fixed Publication Structure

Mandatory Family Book structural components shall not be represented by
configuration flags merely because generation logic uses them.

The `publication` table shall therefore not introduce fields such as:

    include_cover
    include_title_page
    include_index
    include_charts

where those components are mandatory under the approved Family Book
structure.

---

## 5.13 Derived Information

The `publication` table shall not persist derived generation information
such as:

    chart membership
    Person appearances
    Family appearances
    repeated appearances
    chart coordinates
    connector geometry
    page coordinates
    generated page numbers
    page count
    pagination decisions
    HTML
    CSS
    SVG

These values are generated from the persistent Family Book data and
publication rules.

---

## 5.14 Generated PDF

The generated PDF is not stored as binary data in `publication`.

Where controlled generated-output evidence must be retained, it belongs
to:

    production_artifact

The output filename likewise does not define Publication identity and is
not required as a persistent Publication property.

---

## 5.15 Publication-Facing Genealogy IDs

Publication-facing Person and Family identifiers remain stored in:

    person.publication_id
    family.publication_id

They are not generated from:

    publication.publication_id

The Publication table shall not contain counters such as:

    next_publication_id
    next_person_number
    next_family_number
    next_index_number

unless a future approved requirement establishes that such persistent
state is necessary.

---

## 5.16 Explicitly Absent

The `publication` table shall not contain:

    title
    subtitle
    other authored publication content
    language
    reading_direction
    theme_id
    import_id
    gedcom_source_id
    output_filename
    page_count
    workflow_status
    user_id
    owner_id
    created_by
    modified_by
    notes
    HTML
    CSS
    SVG
    PDF binary data
    chart coordinates
    connector geometry
    page coordinates

These values are either:

    fixed by specification
    stored by another entity
    inherent in the Version 1 architecture
    derived during generation
    generated output
    or unsupported by Version 1

---

## 5.17 CHECK Constraints

    None defined by FB-1000 for this table.

Do not invent additional CHECK constraints during Phase 1.

---

## 5.18 Uniqueness

No additional column-level or composite uniqueness constraint is defined
by FB-1000 for `publication`.

The one-Publication-per-database rule is an application-level Version 1
rule rather than an additional uniqueness constraint.

---

## 5.19 Indexes

No additional `publication` index is explicitly required by the applicable
FB-1000 Publication physical design.

The primary key provides indexing for:

    publication_id

Do not create speculative indexes.

The foreign-key requirements of later implementation shall be reviewed
together with the complete schema before final DDL is frozen.

---

## 5.20 DDL Status

    STRUCTURALLY READY

Dependency:

    production_profile

must exist before the `publication` foreign key can be installed in the
final schema creation sequence.

This is a table-order dependency, not an unresolved Publication design
issue.

---

# 6. Table: `publication_content`

## 6.1 Purpose

The `publication_content` table stores approved persistent authored
textual content belonging to the Family Book Publication.

Each row represents one supported semantic category of authored
Publication Content.

Version 1 keeps this model deliberately compact and controlled.

---

## 6.2 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `publication_content_id` | INTEGER | NO | — | YES | — |
| `publication_id` | INTEGER | NO | — | — | — |
| `content_type` | TEXT | NO | — | — | — |
| `content_text` | TEXT | NO | — | — | — |
| `created_at` | TEXT | NO | — | — | — |
| `updated_at` | TEXT | NO | — | — | — |

---

## 6.3 Primary Key

    publication_content_id INTEGER PRIMARY KEY

This is the internal relational identity of the Publication Content row.

It has no publication-facing meaning.

It shall not be derived from:

    publication_id
    content_type
    content_text
    generated page placement
    GEDCOM identifiers

---

## 6.4 Publication Foreign Key

Column:

    publication_id INTEGER NOT NULL

Foreign key:

    publication_id
        REFERENCES publication(publication_id)
        ON DELETE CASCADE

Each Publication Content row belongs to exactly one Publication.

A Publication may contain zero or more Publication Content rows subject
to the controlled content-type rules.

---

## 6.5 Referential Behaviour

Publication Content has no independent meaning without its owning
Publication.

Therefore:

    ON DELETE CASCADE

is required.

Deliberate deletion of a Publication deletes its associated
Publication Content.

GEDCOM replacement does not delete the Publication and therefore does not
trigger this cascade.

Deletion or replacement of:

    import
    person
    family
    family_child

has no effect on Publication Content.

---

## 6.6 Content Type

Column:

    content_type TEXT NOT NULL

The value identifies the semantic purpose of the authored content.

Version 1 uses a controlled vocabulary.

Permitted values:

    TITLE
    SUBTITLE
    INTRODUCTION
    ACKNOWLEDGEMENTS
    DEDICATION
    EXPLANATORY_TEXT

Users shall not create arbitrary content types.

A generic:

    OTHER

value is not permitted.

Adding another content type requires an approved Family Book
specification and corresponding schema change.

---

## 6.7 Content Type CHECK Constraint

SQLite shall enforce:

    CHECK (
        content_type IN (
            'TITLE',
            'SUBTITLE',
            'INTRODUCTION',
            'ACKNOWLEDGEMENTS',
            'DEDICATION',
            'EXPLANATORY_TEXT'
        )
    )

---

## 6.8 Content Text

Column:

    content_text TEXT NOT NULL

This column stores the authored textual content represented by the row.

It may contain short content such as:

    title
    subtitle

or longer authored prose such as:

    introduction
    dedication
    acknowledgements
    explanatory text

Version 1 stores this material as plain textual content.

It shall not introduce separate storage for:

    HTML
    Markdown
    rich-text structures
    CSS
    presentation markup
    generated layout information

Visual presentation belongs to Theme configuration and publication
generation.

---

## 6.9 Optional Content

An absent optional Publication Content item is represented by absence of
the corresponding row.

The database shall not create fictional or empty placeholder rows merely
to represent missing optional content.

---

## 6.10 Uniqueness

Each Publication may contain at most one row of each supported
`content_type`.

The database shall enforce:

    UNIQUE (
        publication_id,
        content_type
    )

Therefore one Publication cannot contain multiple rows for the same
content type.

For example, it cannot contain two:

    TITLE

rows.

The uniqueness rule does not imply that every content type is mandatory.

Mandatory versus optional content is determined by the applicable Family
Book requirements and application validation.

---

## 6.11 Creation Timestamp

Column:

    created_at TEXT NOT NULL

The application records when the Publication Content row was created.

Modification of the authored content shall not change:

    created_at

GEDCOM replacement shall not change it.

---

## 6.12 Modification Timestamp

Column:

    updated_at TEXT NOT NULL

The application records the most recent modification of the authored
content represented by the row.

It shall be updated when:

    content_text

is modified.

Generation or regeneration of:

    charts
    browser preview
    PDF

shall not by itself modify this timestamp.

GEDCOM replacement shall not modify it unless the Publication Content
itself is explicitly changed.

---

## 6.13 Persistence Across GEDCOM Replacement

`publication_content` is persistent Family Book information.

It is not part of the replaceable current working genealogy.

A successful GEDCOM replacement therefore does not delete or recreate
Publication Content.

Conceptually:

    Replaceable genealogy
        import
        person
        family
        family_child

    Persistent publication data
        publication
        publication_content

The two areas have separate lifecycles.

---

## 6.14 Explicitly Absent

The `publication_content` table shall not contain:

    generated genealogy content
    generated page geometry
    generated page numbers
    calculated layout positions
    Theme properties
    Production Profile properties
    generated PDF content
    HTML
    Markdown
    CSS
    presentation markup
    unrestricted CMS content
    arbitrary notes

The table stores approved authored textual Publication Content only.

---

## 6.15 Indexes

The constraint:

    UNIQUE (
        publication_id,
        content_type
    )

provides the composite index required for Version 1 retrieval by
Publication and content type.

No additional indexes are required on:

    content_type
    content_text
    created_at
    updated_at

unless a demonstrated query or performance requirement later justifies
them.

Do not create speculative indexes.

---

## 6.16 Python / Application-Level Rules

The application shall enforce:

    one Publication per Family Book database

and the applicable specification rules determining which supported
Publication Content types are:

    mandatory
    optional

The application shall not permit arbitrary user-defined content types.

The SQLite CHECK constraint remains the database-level final protection
for the controlled `content_type` vocabulary.

---

## 6.17 DDL Status

    READY

The table's:

    columns
    primary key
    foreign key
    referential action
    uniqueness
    CHECK constraint
    indexing requirement
    nullability

are sufficiently defined for Phase 1 DDL preparation.

Its owning:

    publication

table must exist before the foreign key is installed.

---

# 7. Table: `theme_property`

The `theme_property` table stores the single current Theme configuration
used by Family Book Version 1.

Each row represents one controlled Theme Property recognized by the
application.

A row contains both:

1. the controlled definition of the Theme Property; and
2. its current configured value.

The table is not an unrestricted key/value store. Property definitions
belong to the controlled Family Book Theme vocabulary.

Version 1 does not require separate:

    theme
    theme_version
    theme_version_value
    publication_theme_override

tables.

---

## 7.1 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `theme_property_id` | INTEGER | NO | — | YES | — |
| `code` | TEXT | NO | — | — | YES |
| `property_group` | TEXT | NO | — | — | — |
| `data_type` | TEXT | NO | — | — | — |
| `unit` | TEXT | YES | — | — | — |
| `classification` | TEXT | NO | — | — | — |
| `value_boolean` | INTEGER | YES | — | — | — |
| `value_integer` | INTEGER | YES | — | — | — |
| `value_decimal` | REAL | YES | — | — | — |
| `value_text` | TEXT | YES | — | — | — |
| `display_order` | INTEGER | YES | — | — | — |
| `active` | INTEGER | NO | — | — | — |
| `updated_at` | TEXT | NO | — | — | — |

No database defaults are currently specified by FB-1000 for these
columns.

---

## 7.2 Primary Key

The internal SQLite primary key is:

    theme_property_id INTEGER PRIMARY KEY

`theme_property_id` provides relational identity for the Theme Property
row.

Application and generation logic shall normally identify Theme Properties
through their stable:

    code

rather than depending on the numeric primary-key value.

---

## 7.3 Property Code and Uniqueness

Column:

    code TEXT NOT NULL

Each Theme Property has one stable system-defined property code.

Examples include:

    PAGE.BACKGROUND_COLOR
    PERSON_BOX.PREFERRED_WIDTH
    PERSON_BOX.BORDER_WIDTH
    TYPOGRAPHY.BODY_FONT
    RELATIONSHIP_LINES.LINE_THICKNESS
    SPACING.SIBLING_GAP

The database shall enforce:

    UNIQUE (code)

Property codes form part of the controlled Family Book Theme vocabulary.

Users shall not create arbitrary property codes through ordinary Theme
configuration.

A deactivated property code shall not later be reused with a different
meaning.

---

## 7.4 Property Group Constraint

Column:

    property_group TEXT NOT NULL

Permitted Version 1 values are:

    PAGE
    PERSON_BOX
    TYPOGRAPHY
    RELATIONSHIP_LINES
    SPACING
    COLORS_STYLING
    PUBLICATION_ELEMENTS

SQLite shall enforce:

    CHECK (
        property_group IN (
            'PAGE',
            'PERSON_BOX',
            'TYPOGRAPHY',
            'RELATIONSHIP_LINES',
            'SPACING',
            'COLORS_STYLING',
            'PUBLICATION_ELEMENTS'
        )
    )

Additional property groups require controlled specification, application
and schema change.

---

## 7.5 Data Type Constraint

Column:

    data_type TEXT NOT NULL

Permitted Version 1 values are:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM
    COLOR
    FONT

SQLite shall enforce:

    CHECK (
        data_type IN (
            'BOOLEAN',
            'INTEGER',
            'DECIMAL',
            'TEXT',
            'ENUM',
            'COLOR',
            'FONT'
        )
    )

The declared data type determines which physical value column is
semantically applicable.

---

## 7.6 Property Unit

Column:

    unit TEXT

Where a Theme Property represents a physical measurement, `unit`
identifies its canonical unit.

FB-1000 identifies physical units including:

    mm
    pt

Where the property has no physical measurement unit:

    unit = NULL

The unit is part of the controlled property definition.

Users shall not independently modify the unit through ordinary Theme
configuration.

For example:

    PERSON_BOX.PREFERRED_WIDTH
        data_type = DECIMAL
        unit      = mm

The numeric value column stores only the quantity.

Unit validity is application-enforced rather than implemented through a
generic SQLite CHECK constraint.

---

## 7.7 Classification Constraint

Column:

    classification TEXT NOT NULL

Permitted persistent Version 1 classifications are:

    USER_CONFIGURABLE
    USER_CONFIGURABLE_SYSTEM_ENFORCED
    OPTIONAL_USER_CONFIGURABLE

SQLite shall enforce:

    CHECK (
        classification IN (
            'USER_CONFIGURABLE',
            'USER_CONFIGURABLE_SYSTEM_ENFORCED',
            'OPTIONAL_USER_CONFIGURABLE'
        )
    )

Concepts classified as:

    AUTOMATIC
    SYSTEM_FIXED
    PRESS_OUTPUT
    PROHIBITED

shall not be converted into persistent editable Theme Properties merely
for implementation convenience.

---

## 7.8 Typed Value Columns

The current Theme Property value is represented using four nullable
physical columns:

    value_boolean INTEGER
    value_integer INTEGER
    value_decimal REAL
    value_text    TEXT

The semantic mapping is:

    BOOLEAN
        → value_boolean

    INTEGER
        → value_integer

    DECIMAL
        → value_decimal

    TEXT
    ENUM
    COLOR
    FONT
        → value_text

A Theme Property shall not redundantly store its current value in multiple
physical value columns.

The database enforces the structural value-count rule.

The application enforces that the populated physical value column matches
the declared:

    data_type

---

## 7.9 Boolean Value Constraint

Where:

    value_boolean

is populated, permitted values are:

    0
    1

SQLite shall enforce:

    CHECK (
        value_boolean IS NULL
        OR value_boolean IN (0, 1)
    )

Application code shall interpret these values as Boolean concepts.

---

## 7.10 Active Property Constraint

Column:

    active INTEGER NOT NULL

Permitted values are:

    0
    1

SQLite shall enforce:

    CHECK (
        active IN (0, 1)
    )

An active Theme Property participates in the current Theme.

An inactive Theme Property may remain in the table for compatibility or
controlled migration purposes but shall not normally be offered as a
current configurable Theme setting.

An inactive property may retain an existing value or may contain no
current value.

---

## 7.11 Exactly-One-Value Constraint

Every active Theme Property shall have exactly one populated value column
among:

    value_boolean
    value_integer
    value_decimal
    value_text

SQLite shall enforce the equivalent of:

    CHECK (
        active = 0
        OR (
            (value_boolean IS NOT NULL)
          + (value_integer IS NOT NULL)
          + (value_decimal IS NOT NULL)
          + (value_text IS NOT NULL)
            = 1
        )
    )

Therefore an active row such as:

    data_type     = DECIMAL
    value_decimal = 45.0

with all other value columns `NULL` is structurally valid.

An active row containing:

    value_decimal = 45.0
    value_text    = '45'

is structurally invalid.

An active row with all four value columns `NULL` is also invalid.

For:

    active = 0

the row may retain an existing value or may have no current value.

SQLite does not determine whether the populated value column semantically
matches `data_type`.

That rule belongs to application validation.

---

## 7.12 Display Order

Column:

    display_order INTEGER

`display_order` may determine the normal presentation order of Theme
Properties within their property groups in the configuration interface.

It does not represent:

- chart position;
- page position;
- rendering order; or
- genealogy traversal order.

FB-1000 does not define a database CHECK constraint for
`display_order`.

---

## 7.13 Modification Timestamp

Column:

    updated_at TEXT NOT NULL

The value records the most recent modification of the current Theme
Property row.

A consistent machine-readable timestamp representation shall be used.

Generating:

- a preview; or
- a PDF

shall not by itself modify `updated_at`.

FB-1000 does not specify a SQLite default expression for this column.

Timestamp creation and update behaviour therefore remains an application
responsibility unless subsequently defined by implementation DDL.

---

## 7.14 Controlled Definition Fields

The following fields form part of the controlled Theme Property
definition:

    code
    property_group
    data_type
    unit
    classification

They are application/specification-owned definitions.

Ordinary Theme configuration changes modify approved current values rather
than redefining these fields.

Changes to controlled definition fields represent controlled application,
specification or schema development.

---

## 7.15 Application-Level Validation

SQLite protects structural integrity.

The Python application shall enforce semantic Theme integrity.

Application validation includes:

    data-type/value-column matching
    valid units for each property
    numeric ranges
    ENUM membership
    color syntax
    font availability
    Arabic font suitability
    cross-property relationships
    automatic-layout compatibility
    Production Profile compatibility
    property-specific rules

The browser interface shall not be relied upon as the sole validation
layer.

---

## 7.16 Data-Type / Value-Column Validation

The application shall ensure that the populated physical value column
matches:

    data_type

Required mapping:

    BOOLEAN
        → value_boolean

    INTEGER
        → value_integer

    DECIMAL
        → value_decimal

    TEXT
        → value_text

    ENUM
        → value_text

    COLOR
        → value_text

    FONT
        → value_text

For example, the following is semantically invalid even if it satisfies
the SQLite exactly-one-value constraint:

    data_type     = DECIMAL
    value_text    = '45'

SQLite deliberately does not implement this semantic relationship through
complex triggers.

---

## 7.17 Cross-Property Validation

Where two or more Theme Properties have a required logical relationship,
the application shall validate that relationship before accepting the
configuration.

For example, where applicable:

    preferred width >= minimum width

Cross-property relationships may also apply to:

    spacing
    typography
    dimensions
    border characteristics
    other approved property combinations

These relationships are application-enforced.

---

## 7.18 Numeric Range Validation

Numeric Theme Properties shall be checked against their approved minimum
and maximum values where applicable.

The physical use of:

    INTEGER

or:

    REAL

does not imply that every representable numeric value is valid.

Property-specific numeric ranges belong to the controlling Theme
Specification or application property definition.

They are application-enforced.

---

## 7.19 ENUM Validation

For:

    data_type = ENUM

the value stored in:

    value_text

shall belong to the approved enumeration for that specific Theme Property.

The valid enumeration cannot be determined merely from the generic:

    ENUM

data type.

ENUM membership is therefore application-enforced.

---

## 7.20 Font Validation

For:

    data_type = FONT

the value stored in:

    value_text

shall be validated for:

    availability
    supported use
    Arabic glyph coverage where required
    generation-environment compatibility
    applicable production requirements

A font name is not valid merely because SQLite can store it as TEXT.

Font validation is application-enforced.

---

## 7.21 Color Validation

For:

    data_type = COLOR

the value stored in:

    value_text

shall conform to the approved Family Book color representation.

Additional restrictions imposed by the selected Production Profile shall
be checked during production validation.

Color validation is application-enforced.

---

## 7.22 Foreign Keys

None.

The `theme_property` table shall not contain foreign keys to:

    theme
    theme_version
    publication

Version 1 contains one current Theme configuration represented directly by
the active `theme_property` rows.

Likewise, `publication` does not require:

    theme_id
    base_theme_version_id

---

## 7.23 Indexes

The following constraints provide the principal required indexes:

    PRIMARY KEY (theme_property_id)
    UNIQUE (code)

No additional index is currently required by FB-1000.

FB-1000 permits an additional index if actual implementation access
patterns later justify retrieval by:

    property_group
    active
    display_order

Such an index shall not be introduced merely by habit.

Therefore the Phase 1 DDL shall initially rely on:

    PRIMARY KEY (theme_property_id)
    UNIQUE (code)

unless an actual implementation access pattern establishes a requirement
for an additional index.

---

## 7.24 Explicitly Absent

The Version 1 Theme physical model does not require:

    theme
    theme_version
    theme_version_value
    publication_theme_override

The `theme_property` table does not contain:

    theme_id
    theme_version_id
    publication_id

The Publication table does not require:

    theme_id
    base_theme_version_id

Theme Properties shall not persist:

    genealogy
    authored Publication Content
    generated chart coordinates
    generated connector geometry
    generated page positions
    calculated page breaks
    generated HTML
    generated CSS
    generated SVG
    press-production requirements
    generated PDF content

Those responsibilities belong elsewhere in the Family Book architecture.

---

## 7.25 DDL-Relevant Constraints Summary

The final structural DDL shall include:

    PRIMARY KEY (theme_property_id)

    UNIQUE (code)

    CHECK (
        property_group IN (
            'PAGE',
            'PERSON_BOX',
            'TYPOGRAPHY',
            'RELATIONSHIP_LINES',
            'SPACING',
            'COLORS_STYLING',
            'PUBLICATION_ELEMENTS'
        )
    )

    CHECK (
        data_type IN (
            'BOOLEAN',
            'INTEGER',
            'DECIMAL',
            'TEXT',
            'ENUM',
            'COLOR',
            'FONT'
        )
    )

    CHECK (
        classification IN (
            'USER_CONFIGURABLE',
            'USER_CONFIGURABLE_SYSTEM_ENFORCED',
            'OPTIONAL_USER_CONFIGURABLE'
        )
    )

    CHECK (
        value_boolean IS NULL
        OR value_boolean IN (0, 1)
    )

    CHECK (
        active IN (0, 1)
    )

    CHECK (
        active = 0
        OR (
            (value_boolean IS NOT NULL)
          + (value_integer IS NOT NULL)
          + (value_decimal IS NOT NULL)
          + (value_text IS NOT NULL)
            = 1
        )
    )

There are no foreign keys.

---

## 7.26 DDL Status

    READY FOR STRUCTURAL DDL

The physical table structure, primary key, uniqueness and SQLite CHECK
constraints required by FB-1000 are sufficiently defined.

The following remain application-level responsibilities and do not block
creation of the structural SQLite table:

    data-type/value-column matching
    valid property units
    property-specific numeric ranges
    ENUM membership
    color validation
    font validation
    Arabic font suitability
    cross-property validation
    automatic-layout compatibility
    Production Profile compatibility
    property-specific Theme rules

The Theme Specification and application property definitions remain the
authority for those semantic rules.

# 8. Table: `production_profile`

The `production_profile` table stores the stable identity and descriptive
metadata of a reusable Family Book Production Profile.

A Production Profile defines a reusable technical production context.

The actual controlled technical production requirements do not belong
directly in this table.

They are stored separately in:

    production_profile_value

The separation is therefore:

    production_profile
        → Profile identity and descriptive metadata

    production_profile_value
        → controlled technical requirements belonging to the Profile

---

## 8.1 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `production_profile_id` | INTEGER | NO | — | YES | — |
| `name` | TEXT | NO | — | — | YES |
| `description` | TEXT | YES | — | — | — |
| `printer_name` | TEXT | YES | — | — | — |
| `created_at` | TEXT | NO | — | — | — |
| `updated_at` | TEXT | NO | — | — | — |

FB-1000 does not specify database default expressions for these columns.

---

## 8.2 Primary Key

The internal SQLite primary key is:

    production_profile_id INTEGER PRIMARY KEY

`production_profile_id` provides relational identity for the Production
Profile.

It is the identifier referenced by:

    publication.production_profile_id
    production_profile_value.production_profile_id

The human-readable Profile name is not used as the relational foreign-key
identity.

---

## 8.3 Production Profile Name

Column:

    name TEXT NOT NULL

Each Production Profile shall have a human-readable name.

Examples include:

    Generic PDF/X-4
    Printer A – Standard Family Book
    Development Profile

The database shall enforce:

    UNIQUE (name)

The name identifies the Profile for human use.

The relational identity remains:

    production_profile_id

---

## 8.4 Description

Column:

    description TEXT

The description is optional metadata.

It may describe:

    intended use
    production context
    printer-specific purpose
    important technical assumptions
    other useful Profile-level information

The description shall not be used as a substitute for controlled
technical Production Profile Values.

Where no description is required:

    description = NULL

---

## 8.5 Printer Name

Column:

    printer_name TEXT

The printer name is optional metadata identifying a printing provider
associated with the Production Profile.

A `NULL` value is valid for Profiles that are:

    generic
    development-oriented
    not associated with a particular printer
    usable by multiple compatible printers

The printer name shall not itself determine technical production
behaviour.

Technical production behaviour shall be represented through controlled:

    production_profile_value

rows.

---

## 8.6 Creation Timestamp

Column:

    created_at TEXT NOT NULL

The application shall record when the Production Profile was created.

The value shall use the application's standard machine-readable timestamp
representation.

FB-1000 does not define a SQLite default expression for `created_at`.

Timestamp creation is therefore an application responsibility unless a
specific implementation policy is subsequently defined in the DDL.

---

## 8.7 Modification Timestamp

Column:

    updated_at TEXT NOT NULL

The application shall record the most recent modification of the
Production Profile or its effective technical configuration according to
the application's timestamp policy.

Generating a PDF shall not by itself modify the Production Profile.

FB-1000 does not define a SQLite default expression for `updated_at`.

Timestamp maintenance is therefore an application responsibility unless a
specific implementation policy is subsequently defined in the DDL.

---

## 8.8 Technical Values Are Stored Separately

The `production_profile` table shall not directly contain individual
technical production requirements.

Those requirements belong to:

    production_profile_value

Therefore properties such as:

    PDF standard
    page requirements
    bleed
    printer marks
    color requirements
    image requirements
    line requirements
    transparency requirements
    overprint requirements
    font requirements
    preflight requirements
    approval requirements

shall not be added as individual columns to `production_profile`.

This preserves the separation between:

    Profile identity
        and
    controlled Profile technical values

---

## 8.9 Relationships

`production_profile` is referenced by:

    production_profile_value.production_profile_id

and:

    publication.production_profile_id

The conceptual relationships are:

    production_profile
            │
            │ 1:N
            ▼
    production_profile_value

and:

    production_profile
            ▲
            │
        publication

A Production Profile may contain multiple controlled technical values.

A Publication selects the applicable Production Profile through its
`production_profile_id`.

---

## 8.10 Foreign-Key Behaviour — Dependent Values

The dependent relationship is defined from:

    production_profile_value.production_profile_id

to:

    production_profile.production_profile_id

with:

    ON DELETE CASCADE

Therefore deliberate deletion of a Production Profile also deletes its
dependent Production Profile Value rows.

This is appropriate because a Production Profile Value has no independent
meaning without its owning Production Profile.

Orphan Production Profile Value rows shall not be permitted.

The foreign key itself is physically defined on:

    production_profile_value

rather than on `production_profile`.

---

## 8.11 Foreign-Key Behaviour — Publication

A Production Profile currently referenced by a Publication shall remain
protected from deletion by the applicable Publication foreign-key
restriction.

The Publication relationship is:

    publication.production_profile_id
        → production_profile.production_profile_id

The exact foreign-key definition belongs to the `publication` table
definition.

Deletion of a Production Profile shall therefore not silently leave a
Publication without its selected production configuration.

---

## 8.12 Uniqueness

The database shall enforce:

    UNIQUE (name)

No additional uniqueness requirement is defined for:

    description
    printer_name
    created_at
    updated_at

---

## 8.13 CHECK Constraints

FB-1000 defines no table-specific SQLite `CHECK` constraint for:

    production_profile

The table's structural integrity is provided by:

    PRIMARY KEY (production_profile_id)
    UNIQUE (name)
    NOT NULL requirements

Technical value-domain validation belongs to:

    production_profile_value

and application-level production validation.

---

## 8.14 Indexes

The principal required indexes are provided by:

    PRIMARY KEY (production_profile_id)
    UNIQUE (name)

FB-1000 does not require additional indexes for the
`production_profile` table.

Additional indexes shall not be introduced merely by habit.

They may be added later where demonstrated application access patterns
justify them.

---

## 8.15 No Production Profile Version Identity

Version 1 does not use:

    production_profile_version
    production_profile_version_id

Publication shall reference:

    production_profile.production_profile_id

directly.

Production Profile Values shall likewise reference:

    production_profile.production_profile_id

directly.

There is therefore no intermediate Production Profile Version identity in
the Version 1 relational model.

---

## 8.16 Explicitly Absent

The `production_profile` table shall not contain controlled technical
requirements as dedicated columns merely because they belong to a
Production Profile.

Examples of information that shall not be modeled directly as Profile
metadata columns include individual:

    PDF requirements
    bleed values
    printer-mark settings
    color requirements
    image requirements
    minimum line requirements
    transparency requirements
    overprint requirements
    font requirements
    preflight requirements
    approval requirements

These belong to:

    production_profile_value

The Version 1 model also does not require:

    production_profile_version
    production_profile_version_id

Generated PDF results and preflight findings are not Production Profile
metadata.

They belong to the Production Artifact model.

---

## 8.17 DDL-Relevant Structure Summary

The structural DDL for this table shall provide the equivalent of:

    production_profile_id
        INTEGER PRIMARY KEY

    name
        TEXT NOT NULL UNIQUE

    description
        TEXT

    printer_name
        TEXT

    created_at
        TEXT NOT NULL

    updated_at
        TEXT NOT NULL

No table-specific `CHECK` constraints are required by FB-1000.

No foreign keys originate from this table.

The table is instead referenced by:

    publication.production_profile_id
    production_profile_value.production_profile_id

The principal required indexes arise from:

    PRIMARY KEY (production_profile_id)
    UNIQUE (name)

---

## 8.18 Application Responsibilities

The application is responsible for:

    assigning the Profile name
    maintaining Profile descriptive metadata
    maintaining optional printer metadata
    creating created_at
    maintaining updated_at
    managing the Profile's controlled technical values
    preventing invalid effective production configuration
    respecting Publication references during Profile deletion

Generating a PDF shall not by itself modify the Production Profile.

---

## 8.19 DDL Status

    READY FOR STRUCTURAL DDL

The physical columns, primary key, nullability, uniqueness and principal
index requirements are sufficiently defined by FB-1000.

No unresolved table-specific SQLite CHECK constraint remains for
`production_profile`.

Application timestamp policy remains an implementation responsibility and
does not prevent creation of the structural table.

Technical Production Profile requirements are intentionally deferred to:

    production_profile_value

# 9. Table: `production_profile_value`

The `production_profile_value` table stores the controlled technical
production requirements belonging to a Production Profile.

Each row represents one production property and its current value for one:

    production_profile

Conceptually:

    production_profile
            │
            │ 1:N
            ▼
    production_profile_value

Different Production Profiles may contain different values for the same
controlled production-property code.

The table uses a controlled typed-property model rather than dedicated
columns for every possible production requirement.

---

## 9.1 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `production_profile_value_id` | INTEGER | NO | — | YES | — |
| `production_profile_id` | INTEGER | NO | — | — | — |
| `code` | TEXT | NO | — | — | — |
| `property_group` | TEXT | NO | — | — | — |
| `data_type` | TEXT | NO | — | — | — |
| `unit` | TEXT | YES | — | — | — |
| `value_boolean` | INTEGER | YES | — | — | — |
| `value_integer` | INTEGER | YES | — | — | — |
| `value_decimal` | REAL | YES | — | — | — |
| `value_text` | TEXT | YES | — | — | — |
| `updated_at` | TEXT | NO | — | — | — |

FB-1000 does not specify database default expressions for these columns.

---

## 9.2 Primary Key

The internal SQLite primary key is:

    production_profile_value_id INTEGER PRIMARY KEY

This identifier provides relational identity for the stored Production
Profile Value.

Application and generation logic shall normally identify technical
production requirements through their stable property codes rather than
depending on numeric primary-key values.

---

## 9.3 Production Profile Foreign Key

Column:

    production_profile_id INTEGER NOT NULL

Foreign key:

    production_profile_id
        REFERENCES production_profile(production_profile_id)
        ON DELETE CASCADE

Every Production Profile Value shall belong to exactly one existing
Production Profile.

Conceptually:

    production_profile
            1
            │
            │
            N
    production_profile_value

A Production Profile Value has no independent meaning without its owning
Production Profile.

Therefore deliberate deletion of a Production Profile shall also delete
its dependent Production Profile Value rows.

Orphan Production Profile Values shall not be permitted.

---

## 9.4 Production Property Code

Column:

    code TEXT NOT NULL

Each Production Profile Value shall use a stable, system-defined production
property code.

Examples include:

    PDF_STANDARD
    FINISHED_WIDTH
    FINISHED_HEIGHT
    MIXED_ORIENTATION_ALLOWED

    BLEED_TOP
    BLEED_RIGHT
    BLEED_BOTTOM
    BLEED_LEFT

    PRINTER_MARKS
    ICC_PROFILE_REFERENCE
    ICC_PROFILE_CHECKSUM
    MAXIMUM_TOTAL_INK_COVERAGE
    MINIMUM_IMAGE_DPI
    MINIMUM_LINE_WIDTH

    TRANSPARENCY_POLICY
    OVERPRINT_POLICY
    FONT_EMBEDDING_POLICY

    PREFLIGHT_PROFILE_REFERENCE
    HUMAN_APPROVAL_REQUIRED

Property codes belong to the controlled Family Book production vocabulary.

Users shall not create arbitrary production-property codes through the
ordinary configuration interface.

Every supported production property shall have known:

    meaning
    property group
    data type
    unit where applicable
    validation rules
    generation behaviour
    preflight relevance

The table shall not become an unrestricted key/value store.

---

## 9.5 Production Property Code Uniqueness

The database shall enforce:

    UNIQUE (
        production_profile_id,
        code
    )

A Production Profile may therefore contain at most one current value for
a given production-property code.

The same controlled property code may occur in different Production
Profiles.

For example:

    Profile A → MINIMUM_IMAGE_DPI = 300
    Profile B → MINIMUM_IMAGE_DPI = 400

is valid because the uniqueness boundary is the individual Production
Profile.

---

## 9.6 Property Group

Column:

    property_group TEXT NOT NULL

The approved Version 1 values are:

    PDF
    PAGE
    BLEED
    MARKS
    COLOR
    IMAGE
    LINE
    TRANSPARENCY
    OVERPRINT
    FONT
    PREFLIGHT
    APPROVAL

SQLite shall enforce:

    CHECK (
        property_group IN (
            'PDF',
            'PAGE',
            'BLEED',
            'MARKS',
            'COLOR',
            'IMAGE',
            'LINE',
            'TRANSPARENCY',
            'OVERPRINT',
            'FONT',
            'PREFLIGHT',
            'APPROVAL'
        )
    )

The property group provides semantic organization and configuration
interface structure.

Additional groups require controlled specification, application and schema
change.

---

## 9.7 Data Type

Column:

    data_type TEXT NOT NULL

The approved Version 1 values are:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM

SQLite shall enforce:

    CHECK (
        data_type IN (
            'BOOLEAN',
            'INTEGER',
            'DECIMAL',
            'TEXT',
            'ENUM'
        )
    )

The declared data type identifies the semantic type of the controlled
production property.

Additional Production Profile data types require controlled specification,
application and schema change.

---

## 9.8 Unit

Column:

    unit TEXT

Physical production requirements shall use canonical units where
applicable.

Examples include:

    mm
    pt
    dpi
    percent

Where the property does not represent a physical measurement:

    unit = NULL

The unit belongs to the controlled property definition.

Users shall not independently redefine the unit of a production property.

SQLite does not enforce a generic list of permitted units because the
valid unit depends upon the specific controlled property.

Unit validity is therefore application-enforced.

---

## 9.9 Typed Value Columns

The table provides four physical value columns:

    value_boolean INTEGER
    value_integer INTEGER
    value_decimal REAL
    value_text    TEXT

The intended mapping is:

    BOOLEAN
        → value_boolean

    INTEGER
        → value_integer

    DECIMAL
        → value_decimal

    TEXT
        → value_text

    ENUM
        → value_text

A Production Profile Value shall not store its value redundantly in
multiple physical value columns.

---

## 9.10 Exactly-One-Value Constraint

Every Production Profile Value shall contain exactly one populated value
column among:

    value_boolean
    value_integer
    value_decimal
    value_text

SQLite shall enforce:

    CHECK (
        (value_boolean IS NOT NULL)
      + (value_integer IS NOT NULL)
      + (value_decimal IS NOT NULL)
      + (value_text IS NOT NULL)
        = 1
    )

Therefore the following is valid:

    value_boolean = NULL
    value_integer = NULL
    value_decimal = 3.0
    value_text    = NULL

The following is invalid:

    value_decimal = 3.0
    value_text    = '3.0'

The following is also invalid:

    value_boolean = NULL
    value_integer = NULL
    value_decimal = NULL
    value_text    = NULL

Unlike `theme_property`, there is no active/inactive exception to this
rule.

Every Production Profile Value row must contain exactly one value.

---

## 9.11 Boolean Constraint

Where:

    value_boolean

is populated, the permitted values are:

    0
    1

SQLite shall enforce:

    CHECK (
        value_boolean IS NULL
        OR value_boolean IN (0, 1)
    )

SQLite integer Boolean representation shall therefore be used
consistently.

---

## 9.12 Data-Type / Value-Column Matching

SQLite shall enforce that exactly one physical value column is populated.

SQLite shall not enforce that the populated column semantically matches:

    data_type

The Python application shall enforce the mapping:

    BOOLEAN → value_boolean
    INTEGER → value_integer
    DECIMAL → value_decimal
    TEXT    → value_text
    ENUM    → value_text

For example, the following row would satisfy the generic exactly-one-value
database constraint:

    data_type     = 'DECIMAL'
    value_text    = '25'

but is semantically invalid.

The application shall reject it because a DECIMAL property must use:

    value_decimal

This separation avoids complex database logic duplicating the controlled
production-property definitions.

---

## 9.13 Modification Timestamp

Column:

    updated_at TEXT NOT NULL

The timestamp records the most recent modification of the Production
Profile Value.

Generation or validation of a PDF shall not by itself modify this value.

FB-1000 does not specify a SQLite default expression for `updated_at`.

Timestamp maintenance is therefore an application responsibility unless a
specific implementation policy is subsequently defined in the DDL.

---

## 9.14 SQLite-Enforced Integrity

SQLite shall enforce the structural integrity of
`production_profile_value`, including:

    PRIMARY KEY (production_profile_value_id)

    FOREIGN KEY (production_profile_id)
        REFERENCES production_profile(production_profile_id)
        ON DELETE CASCADE

    UNIQUE (
        production_profile_id,
        code
    )

    property_group controlled domain

    data_type controlled domain

    Boolean value domain

    exactly-one-value structure

    required NOT NULL columns

Specifically, the database shall enforce:

    CHECK (
        property_group IN (
            'PDF',
            'PAGE',
            'BLEED',
            'MARKS',
            'COLOR',
            'IMAGE',
            'LINE',
            'TRANSPARENCY',
            'OVERPRINT',
            'FONT',
            'PREFLIGHT',
            'APPROVAL'
        )
    )

    CHECK (
        data_type IN (
            'BOOLEAN',
            'INTEGER',
            'DECIMAL',
            'TEXT',
            'ENUM'
        )
    )

    CHECK (
        value_boolean IS NULL
        OR value_boolean IN (0, 1)
    )

    CHECK (
        (value_boolean IS NOT NULL)
      + (value_integer IS NOT NULL)
      + (value_decimal IS NOT NULL)
      + (value_text IS NOT NULL)
        = 1
    )

---

## 9.15 Application-Enforced Integrity

The Python application shall enforce semantic, cross-property and
production-specific rules that are not represented by the generic SQLite
structure.

These include:

    data-type/value-column matching
    valid units
    numeric ranges
    ENUM membership
    required properties
    cross-property relationships
    PDF-standard compatibility
    Theme compatibility
    ICC-resource availability
    ICC checksum validation where required
    preflight-resource availability
    other production-specific constraints

The browser interface shall not be relied upon as the sole validation
layer.

---

## 9.16 Required Property Validation

The physical table does not enforce that every Production Profile contains
every production property required for a valid production configuration.

Required-property completeness is application-enforced.

For example, a particular Production Profile may require a coherent set
such as:

    FINISHED_WIDTH
    FINISHED_HEIGHT
    BLEED_TOP
    BLEED_RIGHT
    BLEED_BOTTOM
    BLEED_LEFT

The application shall validate that the required property set is present
before final production.

The absence of one of these rows cannot be detected through a simple
row-level SQLite `CHECK` constraint.

---

## 9.17 Cross-Property Validation

Production requirements may depend on other Production Profile Values.

For example:

    PDF_STANDARD
        may require
    ICC_PROFILE_REFERENCE

The application shall validate these relationships before final
production.

Cross-property relationships shall not be left solely to the browser
interface.

---

## 9.18 Numeric Range Validation

Numeric values shall be validated by the application against meaningful
property-specific ranges.

Examples include:

    bleed >= 0

    minimum_image_dpi > 0

    minimum_line_width > 0

Applicable limits may also exist for:

    maximum_total_ink_coverage
    finished dimensions

The existence of:

    INTEGER

or:

    REAL

storage does not imply that every numeric value is semantically valid.

SQLite therefore provides numeric storage while Python performs the
property-specific range validation.

---

## 9.19 ENUM Validation

Where:

    data_type = 'ENUM'

the value stored in:

    value_text

shall belong to the approved enumeration for the specific controlled
production property.

Examples may include enumerations for:

    PDF_STANDARD
    PRINTER_MARKS
    TRANSPARENCY_POLICY
    OVERPRINT_POLICY
    FONT_EMBEDDING_POLICY

The permitted enumeration is property-specific.

It shall not be inferred merely from the generic:

    ENUM

data type.

ENUM membership is therefore application-enforced.

---

## 9.20 Referential Behaviour

The foreign key:

    production_profile_id
        REFERENCES production_profile(production_profile_id)
        ON DELETE CASCADE

means that deliberate deletion of a Production Profile also removes all
of its dependent Production Profile Value rows.

This does not mean a Production Profile can always be deleted.

Where the Production Profile is referenced by:

    publication.production_profile_id

the applicable Publication foreign-key restriction protects the Profile
from deletion.

Therefore:

    publication
        ──RESTRICT──► production_profile
                          │
                          │ CASCADE
                          ▼
                 production_profile_value

A dependent Production Profile Value cannot survive without its owning
Production Profile.

---

## 9.21 Indexes

The principal required indexes are provided by:

    PRIMARY KEY (production_profile_value_id)

and:

    UNIQUE (
        production_profile_id,
        code
    )

FB-1000 does not require additional indexes for
`production_profile_value`.

Additional indexes shall not be introduced merely by habit.

They may be introduced later where demonstrated application access
patterns justify them.

---

## 9.22 No Production Profile Version Foreign Key

The table shall not contain:

    production_profile_version_id

There is no:

    production_profile_version

table in the Version 1 physical model.

Production Profile Values reference:

    production_profile.production_profile_id

directly.

---

## 9.23 Explicitly Absent

The `production_profile_value` table shall not contain:

    production_profile_version_id

It shall not contain generated PDF results.

It shall not contain generated preflight findings merely because those
findings concern production requirements.

It shall not become an unrestricted user-created key/value store.

Property codes are controlled by the Family Book production vocabulary.

Semantic validation definitions such as arbitrary numeric ranges or ENUM
membership are not persisted as generic user-editable Profile Values
merely to avoid application validation.

Generated production evidence belongs to the Production Artifact model.

---

## 9.24 DDL-Relevant Structure Summary

The structural DDL shall provide the equivalent of:

    production_profile_value_id
        INTEGER PRIMARY KEY

    production_profile_id
        INTEGER NOT NULL
        REFERENCES production_profile(production_profile_id)
        ON DELETE CASCADE

    code
        TEXT NOT NULL

    property_group
        TEXT NOT NULL

    data_type
        TEXT NOT NULL

    unit
        TEXT

    value_boolean
        INTEGER

    value_integer
        INTEGER

    value_decimal
        REAL

    value_text
        TEXT

    updated_at
        TEXT NOT NULL

with:

    UNIQUE (
        production_profile_id,
        code
    )

and:

    CHECK (
        property_group IN (
            'PDF',
            'PAGE',
            'BLEED',
            'MARKS',
            'COLOR',
            'IMAGE',
            'LINE',
            'TRANSPARENCY',
            'OVERPRINT',
            'FONT',
            'PREFLIGHT',
            'APPROVAL'
        )
    )

    CHECK (
        data_type IN (
            'BOOLEAN',
            'INTEGER',
            'DECIMAL',
            'TEXT',
            'ENUM'
        )
    )

    CHECK (
        value_boolean IS NULL
        OR value_boolean IN (0, 1)
    )

    CHECK (
        (value_boolean IS NOT NULL)
      + (value_integer IS NOT NULL)
      + (value_decimal IS NOT NULL)
      + (value_text IS NOT NULL)
        = 1
    )

---

## 9.25 DDL Status

    READY FOR STRUCTURAL DDL

The following are sufficiently defined by FB-1000:

    columns
    SQLite types
    primary key
    foreign key
    ON DELETE behaviour
    nullability
    compound uniqueness
    property-group domain
    data-type domain
    Boolean domain
    exactly-one-value constraint
    principal indexes

The remaining semantic rules intentionally belong to Python application
validation and do not block creation of the structural DDL.

These include:

    data-type/value-column matching
    unit validation
    numeric ranges
    ENUM membership
    required-property completeness
    cross-property relationships
    production-standard compatibility
    external production-resource validation

# 10. Table: `production_artifact`

The `production_artifact` table stores one retained generated production
artifact associated with a Publication.

Version 1 supports PDF artifacts only.

The table stores artifact identity, retained-file identity and integrity
information, generation metadata, the immutable generation-state snapshot,
validation and preflight results, and human-approval state.

The generated PDF binary itself is not stored in SQLite.

---

## 10.1 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `production_artifact_id` | INTEGER | NO | — | YES | — |
| `publication_id` | INTEGER | NO | — | — | — |
| `artifact_type` | TEXT | NO | — | — | — |
| `artifact_purpose` | TEXT | NO | — | — | — |
| `file_reference` | TEXT | NO | — | — | — |
| `filename` | TEXT | NO | — | — | — |
| `checksum` | TEXT | NO | — | — | — |
| `file_size_bytes` | INTEGER | NO | — | — | — |
| `generated_at` | TEXT | NO | — | — | — |
| `renderer_name` | TEXT | NO | — | — | — |
| `renderer_version` | TEXT | NO | — | — | — |
| `generation_state_version` | INTEGER | NO | — | — | — |
| `generation_state` | TEXT | NO | — | — | — |
| `validation_result` | TEXT | NO | — | — | — |
| `validated_at` | TEXT | YES | — | — | — |
| `preflight_result` | TEXT | NO | — | — | — |
| `preflight_at` | TEXT | YES | — | — | — |
| `preflight_tool` | TEXT | YES | — | — | — |
| `preflight_tool_version` | TEXT | YES | — | — | — |
| `approval_status` | TEXT | NO | — | — | — |
| `approval_identity` | TEXT | YES | — | — | — |
| `approval_at` | TEXT | YES | — | — | — |
| `approval_notes` | TEXT | YES | — | — | — |

---

## 10.2 Primary Key

The internal SQLite identity is:

    production_artifact_id INTEGER PRIMARY KEY

This identifier provides relational identity for the retained Production
Artifact.

It is referenced by:

    production_finding.production_artifact_id

The primary key is internal database identity.

---

## 10.3 Publication Foreign Key

Column:

    publication_id INTEGER NOT NULL

Foreign key:

    publication_id
        REFERENCES publication(publication_id)
        ON DELETE RESTRICT

Every Production Artifact belongs to exactly one existing Publication.

A Publication shall not be deleted while retained Production Artifacts
reference it.

Deleting a Production Artifact has no effect on its owning Publication.

---

## 10.4 Artifact Type

Column:

    artifact_type TEXT NOT NULL

Version 1 supports:

    PDF

Database constraint:

    CHECK (
        artifact_type IN (
            'PDF'
        )
    )

The table shall not be used to register arbitrary unrelated files.

Additional artifact types require controlled specification, application
and schema change.

---

## 10.5 Artifact Purpose

Column:

    artifact_purpose TEXT NOT NULL

Permitted Version 1 values:

    PREVIEW
    DEVELOPMENT
    FINAL

Database constraint:

    CHECK (
        artifact_purpose IN (
            'PREVIEW',
            'DEVELOPMENT',
            'FINAL'
        )
    )

The purpose identifies why the artifact was generated.

`PREVIEW` represents output generated primarily for visual inspection.

`DEVELOPMENT` represents output generated for development, testing,
validation or other controlled non-final purposes.

`FINAL` represents an artifact intended as a candidate for final production.

`FINAL` does not by itself mean that the artifact is:

    technically compliant
    preflight passed
    human approved
    press-ready

Press-ready status is derived separately by the application.

---

## 10.6 File Reference

Column:

    file_reference TEXT NOT NULL

The file reference identifies the retained artifact within the
application-managed storage system.

The exact file-reference format is application-controlled.

The generated PDF binary itself shall not be stored in the
`production_artifact` row.

Conceptually:

    production_artifact
        │
        └── file_reference
                │
                ▼
        application-managed
            artifact file

---

## 10.7 Filename

Column:

    filename TEXT NOT NULL

The filename records the original or application-assigned filename of the
retained artifact.

The filename is operational metadata.

It shall not be treated as the sole identity of the Production Artifact.

---

## 10.8 Checksum

Column:

    checksum TEXT NOT NULL

The checksum identifies the exact file bytes associated with the Production
Artifact record.

The application shall use one approved checksum algorithm consistently.

Validation, preflight and approval evidence apply to the exact file
identified by this checksum.

If the retained PDF bytes change, the artifact shall not silently retain
the previous validation, preflight or approval evidence.

A modified or regenerated PDF shall be represented by a new
`production_artifact` row with its own checksum and state.

---

## 10.9 File Size

Column:

    file_size_bytes INTEGER NOT NULL

Database constraint:

    CHECK (
        file_size_bytes >= 0
    )

The value records the retained artifact file size in bytes.

The application is responsible for determining and recording the correct
file size.

File size provides operational and integrity-supporting metadata but does
not replace checksum verification.

---

## 10.10 Generation Timestamp

Column:

    generated_at TEXT NOT NULL

The value records when the artifact was generated.

It shall use the application's standard machine-readable timestamp
representation.

`generated_at` represents artifact-generation time.

It does not represent later:

    validation
    preflight
    approval

timestamps.

---

## 10.11 Renderer Identity

Columns:

    renderer_name TEXT NOT NULL
    renderer_version TEXT NOT NULL

`renderer_name` identifies the renderer used to generate the artifact.

For the approved Version 1 architecture this will normally identify:

    Prince

`renderer_version` records the renderer version used for that artifact.

Renderer identity and version form part of the generation evidence because
different renderer versions may produce different output from otherwise
equivalent inputs.

---

## 10.12 Generation-State Version

Column:

    generation_state_version INTEGER NOT NULL

The value identifies the schema/version used to interpret:

    generation_state

The initial approved format is:

    generation_state_version = 1

Database constraint:

    CHECK (
        generation_state_version >= 1
    )

Future generation-state formats may increment the version where
compatibility requires it.

Interpretation of supported generation-state versions is
application-controlled.

---

## 10.13 Generation State

Column:

    generation_state TEXT NOT NULL

The field contains an application-controlled canonical serialized snapshot
of the effective output-affecting persistent configuration used to generate
the artifact.

Version 1 uses:

    canonical JSON

The JSON is generated by the application.

It is not arbitrary user-authored JSON.

The snapshot shall contain effective values rather than merely references
to mutable current-state rows.

As applicable, the snapshot includes:

    effective Theme Property values
    selected Production Profile identity
    effective Production Profile Values
    relevant Publication generation settings
    relevant Publication Content state or representation
    other persistent output-affecting configuration
    applicable system-controlled generation options

Where identification of the genealogy state is required for reproducibility,
the snapshot may contain a stable genealogy-state digest or other approved
identifier.

It shall not duplicate the complete relational genealogy merely for
artifact storage.

---

## 10.14 Generation-State Immutability

Once a Production Artifact has been created successfully:

    generation_state_version
    generation_state

shall not be edited.

If generation inputs change and another artifact is produced, the
application shall create:

    a new production_artifact row

with its own generation-state snapshot.

Historical generation state shall not be rewritten to match current
configuration.

This immutability is application-controlled.

---

## 10.15 Validation Result

Column:

    validation_result TEXT NOT NULL

Permitted Version 1 values:

    NOT_RUN
    PASSED
    FAILED

Database constraint:

    CHECK (
        validation_result IN (
            'NOT_RUN',
            'PASSED',
            'FAILED'
        )
    )

Validation represents Family Book application-level technical validation
of the generated artifact.

It is distinct from production preflight.

Detailed validation findings are stored in:

    production_finding

with:

    finding_source = 'VALIDATION'

---

## 10.16 Validation Timestamp

Column:

    validated_at TEXT

Semantic rules:

    validation_result = NOT_RUN
        → validated_at = NULL

    validation_result = PASSED or FAILED
        → validated_at IS NOT NULL

These relationships are application-enforced.

Version 1 does not require a SQLite `CHECK` constraint linking:

    validation_result
    validated_at

SQLite restricts the result vocabulary only.

---

## 10.17 Preflight Result

Column:

    preflight_result TEXT NOT NULL

Permitted Version 1 values:

    NOT_RUN
    PASSED
    FAILED

Database constraint:

    CHECK (
        preflight_result IN (
            'NOT_RUN',
            'PASSED',
            'FAILED'
        )
    )

Preflight evaluates the generated artifact against applicable technical
production requirements.

Detailed preflight findings are stored in:

    production_finding

with:

    finding_source = 'PREFLIGHT'

---

## 10.18 Preflight Metadata

Columns:

    preflight_at TEXT
    preflight_tool TEXT
    preflight_tool_version TEXT

Semantic rules include:

    preflight_result = NOT_RUN
        → preflight_at = NULL
        → preflight_tool = NULL
        → preflight_tool_version = NULL

Where:

    preflight_result = PASSED or FAILED

`preflight_at` shall be populated.

`preflight_tool` identifies the tool or mechanism used where applicable.

`preflight_tool_version` records the tool version where that mechanism has
a meaningful version.

These relationships are application-enforced.

Version 1 does not require SQLite `CHECK` constraints linking these fields
to `preflight_result`.

---

## 10.19 Approval Status

Column:

    approval_status TEXT NOT NULL

Permitted Version 1 values:

    NOT_REQUIRED
    PENDING
    APPROVED
    REJECTED

Database constraint:

    CHECK (
        approval_status IN (
            'NOT_REQUIRED',
            'PENDING',
            'APPROVED',
            'REJECTED'
        )
    )

Whether human approval is required is determined from the effective
Production Profile requirements captured for the artifact.

The approval requirement belongs to Production Profile configuration.

The resulting approval state belongs to the Production Artifact.

---

## 10.20 Approval Identity and Timestamp

Columns:

    approval_identity TEXT
    approval_at TEXT

Semantic rules:

    approval_status = APPROVED or REJECTED
        → approval_identity IS NOT NULL
        → approval_at IS NOT NULL

    approval_status = NOT_REQUIRED or PENDING
        → approval_identity = NULL
        → approval_at = NULL

These relationships are application-enforced.

Version 1 does not require SQLite `CHECK` constraints linking approval
status with identity or timestamp.

No additional relational table is required solely to represent the
approver.

---

## 10.21 Approval Notes

Column:

    approval_notes TEXT

Approval notes are optional human-readable notes associated with approval
or rejection.

They shall not replace structured technical findings.

Technical validation and preflight issues belong in:

    production_finding

---

## 10.22 Approval Applies to Exact Artifact

Human approval applies to the exact artifact bytes identified by:

    checksum

Approval of one Production Artifact does not approve a later regenerated
artifact.

A regenerated PDF requires:

    new production_artifact row
    new checksum
    independent approval state

Approval shall not automatically carry forward from an older artifact.

---

## 10.23 Press-Ready Status

The table shall not contain an authoritative manually editable:

    press_ready

column.

Press-ready status is derived by the application.

At minimum, an artifact considered press-ready requires:

    artifact_purpose = FINAL

and:

    validation_result = PASSED

and, where preflight is required:

    preflight_result = PASSED

and, where human approval is required:

    approval_status = APPROVED

and:

    retained file checksum matches
    production_artifact.checksum

Additional requirements may be imposed by the applicable Production
Profile.

A failed mandatory validation or preflight prevents press-ready status.

Failure of retained-file checksum integrity also prevents the artifact from
being treated as trusted press-ready output.

---

## 10.24 Database CHECK Constraints — Complete

SQLite shall enforce:

    CHECK (
        artifact_type IN (
            'PDF'
        )
    )

    CHECK (
        artifact_purpose IN (
            'PREVIEW',
            'DEVELOPMENT',
            'FINAL'
        )
    )

    CHECK (
        validation_result IN (
            'NOT_RUN',
            'PASSED',
            'FAILED'
        )
    )

    CHECK (
        preflight_result IN (
            'NOT_RUN',
            'PASSED',
            'FAILED'
        )
    )

    CHECK (
        approval_status IN (
            'NOT_REQUIRED',
            'PENDING',
            'APPROVED',
            'REJECTED'
        )
    )

    CHECK (
        file_size_bytes >= 0
    )

    CHECK (
        generation_state_version >= 1
    )

No additional workflow-state `CHECK` constraints are required by FB-1000
for Version 1.

---

## 10.25 Python-Level Validation

The application shall enforce semantic and workflow relationships including:

    validation_result ↔ validated_at

    preflight_result ↔ preflight_at
    preflight_result ↔ preflight_tool
    preflight_result ↔ preflight_tool_version

    approval_status ↔ approval_identity
    approval_status ↔ approval_at

    generation_state canonical JSON generation
    generation_state schema/version interpretation
    generation_state immutability

    checksum calculation
    retained-file checksum verification
    file-size determination

    validation-result derivation
    preflight-result derivation
    approval workflow

    press-ready determination

    Production Profile requirement interpretation

The browser interface shall not be treated as the sole integrity layer.

---

## 10.26 Foreign Keys

    publication_id
        REFERENCES publication(publication_id)
        ON DELETE RESTRICT

The dependent relationship from:

    production_finding

is defined on the `production_finding` table.

---

## 10.27 Uniqueness

No additional uniqueness constraint is specified for
`production_artifact`.

In particular, the worksheet does not invent uniqueness for:

    file_reference
    filename
    checksum

unless a later controlling requirement explicitly requires it.

---

## 10.28 Explicitly Absent

The table shall not contain:

    PDF binary data
    press_ready
    theme_id
    theme_version_id
    production_profile_version_id

No table is required for:

    production_artifact_theme_override

Historical effective Theme and Production Profile configuration belongs
inside:

    generation_state

rather than historical configuration foreign keys.

The generation-state snapshot is not a replacement genealogy database.

---

## 10.29 Indexes

The primary key provides:

    PRIMARY KEY (
        production_artifact_id
    )

FB-1000 identifies frequent retrieval by Publication and generation time.

The following index may therefore be provided:

    INDEX (
        publication_id,
        generated_at
    )

This index is justified by the documented expected access pattern.

Additional indexes shall be introduced only where actual implementation
access patterns justify them.

---

## 10.30 DDL Status

    READY

Reason:

    Columns are defined.
    Nullability is defined.
    Primary key is defined.
    Foreign-key behaviour is defined.
    Controlled vocabularies are defined.
    SQLite CHECK constraints are defined.
    Application-level workflow validation boundaries are defined.
    Generation-state persistence and immutability rules are defined.
    Index requirements are defined.

No unresolved physical-schema decision remains for the
`production_artifact` table before Phase 1 DDL generation.

# 11. Table: `production_finding`

The `production_finding` table stores detailed diagnostic findings produced
by validation or preflight of a retained Production Artifact.

Each row represents one finding associated with exactly one:

    production_artifact

Version 1 uses one table for both validation and preflight findings.

The source of the finding is distinguished through:

    finding_source

The table stores structured diagnostic evidence while deliberately keeping
the finding model compact.

---

## 11.1 Columns

| Column | Type | Null | Default | PK | Unique |
|---|---|---:|---|---:|---:|
| `production_finding_id` | INTEGER | NO | — | YES | — |
| `production_artifact_id` | INTEGER | NO | — | — | — |
| `finding_source` | TEXT | NO | — | — | — |
| `severity` | TEXT | NO | — | — | — |
| `code` | TEXT | NO | — | — | — |
| `message` | TEXT | NO | — | — | — |
| `created_at` | TEXT | NO | — | — | — |

---

## 11.2 Primary Key

The internal SQLite identity is:

    production_finding_id INTEGER PRIMARY KEY

This identifier provides relational identity for the individual finding.

It does not represent the finding code or the Production Artifact identity.

---

## 11.3 Production Artifact Foreign Key

Column:

    production_artifact_id INTEGER NOT NULL

Foreign key:

    production_artifact_id
        REFERENCES production_artifact(production_artifact_id)
        ON DELETE CASCADE

Relationship:

    production_artifact
            1
            │
            │
            N
    production_finding

Every Production Finding belongs to exactly one existing Production
Artifact.

A Production Finding has no independent meaning without its owning
Production Artifact.

Deletion of a Production Artifact therefore deletes its dependent
Production Finding rows.

Deleting a Production Finding has no effect on its owning Production
Artifact.

Orphan Production Findings are not permitted.

---

## 11.4 Finding Source

Column:

    finding_source TEXT NOT NULL

Permitted Version 1 values:

    VALIDATION
    PREFLIGHT

Database constraint:

    CHECK (
        finding_source IN (
            'VALIDATION',
            'PREFLIGHT'
        )
    )

`VALIDATION` identifies a finding produced by Family Book
application-level technical validation.

`PREFLIGHT` identifies a finding produced by the applicable production
preflight process.

Using `finding_source` allows one physical table to represent findings
from both checking stages.

Separate:

    validation_finding
    preflight_finding

tables are not required.

---

## 11.5 Finding Severity

Column:

    severity TEXT NOT NULL

Permitted Version 1 values:

    INFO
    WARNING
    ERROR

Database constraint:

    CHECK (
        severity IN (
            'INFO',
            'WARNING',
            'ERROR'
        )
    )

Severity represents the technical significance assigned by the applicable
validation or preflight process.

The existence of a:

    WARNING

does not automatically mean that validation or preflight has failed.

Whether a warning prevents acceptance is determined by the applicable
validation or preflight rules.

---

## 11.6 Finding Code

Column:

    code TEXT NOT NULL

The finding code provides a stable machine-readable identifier for the
issue where possible.

Examples may include:

    PDF_STANDARD_MISMATCH
    BLEED_INSUFFICIENT
    IMAGE_DPI_LOW
    FONT_NOT_EMBEDDED
    LINE_WIDTH_BELOW_MINIMUM
    OUTPUT_INTENT_MISMATCH

The exact controlled finding-code vocabulary belongs to the applicable
validation or preflight implementation.

The database does not define a generic Version 1 enumeration of all
possible finding codes.

The application is responsible for interpreting and controlling the
applicable finding-code vocabulary.

---

## 11.7 Finding Message

Column:

    message TEXT NOT NULL

The message provides a human-readable explanation of the finding.

It may include contextual information such as:

    affected page
    affected resource
    expected value
    observed value
    recommended corrective action

The human-readable message does not replace:

    code

The code remains the machine-readable identification of the finding where
possible.

---

## 11.8 Finding Creation Timestamp

Column:

    created_at TEXT NOT NULL

The value records when the finding was recorded.

It shall use the application's standard machine-readable timestamp
representation.

---

## 11.9 Finding Detail Boundary

Version 1 deliberately keeps the Production Finding structure compact.

The database shall not introduce separate tables solely for:

    finding locations
    finding pages
    expected values
    observed values
    remediation instructions

Contextual information may instead be included in:

    message

where appropriate.

A future approved requirement may extend the model if structured storage
of such information becomes necessary.

---

## 11.10 Validation Finding Consistency

Where:

    production_artifact.validation_result = FAILED

the application should normally persist one or more corresponding
Production Findings having:

    finding_source = VALIDATION
    severity       = ERROR

unless the validation mechanism cannot provide detailed findings.

This relationship is application-enforced.

SQLite does not require a cross-table constraint enforcing this rule.

---

## 11.11 Preflight Finding Consistency

Where:

    production_artifact.preflight_result = FAILED

the application should normally persist one or more corresponding
Production Findings having:

    finding_source = PREFLIGHT
    severity       = ERROR

unless the preflight mechanism cannot provide detailed findings.

This relationship is application-enforced.

SQLite does not require a cross-table constraint enforcing this rule.

---

## 11.12 Warning Behaviour

The existence of a Production Finding with:

    severity = WARNING

does not automatically require:

    validation_result = FAILED

or:

    preflight_result = FAILED

The applicable validation or preflight rules determine whether a warning
prevents acceptance.

Therefore no database constraint shall infer the Production Artifact
summary result solely from the presence of a warning.

---

## 11.13 Error and Pass Consistency

An artifact shall not normally have:

    validation_result = PASSED

while retaining unresolved mandatory findings having:

    finding_source = VALIDATION
    severity       = ERROR

from the same applicable validation state.

Likewise, an artifact shall not normally have:

    preflight_result = PASSED

while retaining unresolved mandatory findings having:

    finding_source = PREFLIGHT
    severity       = ERROR

The application shall maintain coherent summary and detailed finding
states.

These relationships are application-enforced.

No cross-table SQLite constraint is required for Version 1.

---

## 11.14 Database CHECK Constraints — Complete

SQLite shall enforce:

    CHECK (
        finding_source IN (
            'VALIDATION',
            'PREFLIGHT'
        )
    )

    CHECK (
        severity IN (
            'INFO',
            'WARNING',
            'ERROR'
        )
    )

No additional `CHECK` constraint is required by FB-1000 for
`production_finding`.

In particular, SQLite shall not attempt to derive or enforce the owning
Production Artifact's:

    validation_result
    preflight_result

from individual finding rows.

---

## 11.15 Python-Level Validation

The application shall enforce semantic relationships including:

    controlled finding-code interpretation

    validation-result / validation-finding consistency

    preflight-result / preflight-finding consistency

    mandatory ERROR / PASSED consistency

    WARNING acceptance behaviour

    relationship of finding codes to the applicable
    validation or preflight implementation

The browser interface shall not be treated as the sole integrity layer.

---

## 11.16 Foreign Keys

    production_artifact_id
        REFERENCES production_artifact(production_artifact_id)
        ON DELETE CASCADE

Every Production Finding belongs to an existing Production Artifact.

Deletion of the Production Artifact removes its dependent findings.

---

## 11.17 Uniqueness

No additional uniqueness constraint is specified for:

    production_finding

In particular, the worksheet does not invent uniqueness for:

    code

or combinations such as:

    production_artifact_id, code

Multiple findings with the same code may legitimately occur where the
validation or preflight process reports that issue more than once.

No uniqueness rule shall be added without an explicit controlling
requirement.

---

## 11.18 Explicitly Absent

Version 1 does not require separate tables for:

    validation_finding
    preflight_finding
    finding_location
    finding_page
    finding_expected_value
    finding_observed_value
    finding_remediation

The following are also not duplicated in `production_finding`:

    validation_result
    preflight_result
    approval_status

Those summary states belong to:

    production_artifact

The finding table contains detailed diagnostic evidence.

---

## 11.19 Indexes

The primary key provides:

    PRIMARY KEY (
        production_finding_id
    )

Retrieval by Production Artifact is expected.

FB-1000 therefore permits an index on:

    production_artifact_id

Conceptually:

    INDEX (
        production_artifact_id
    )

Additional indexes on:

    finding_source
    severity

shall be introduced only where actual query patterns justify them.

No speculative additional indexes shall be created.

---

## 11.20 DDL Status

    READY

Reason:

    Columns are defined.
    Nullability is defined.
    Primary key is defined.
    Foreign-key behaviour is defined.
    Finding-source vocabulary is defined.
    Severity vocabulary is defined.
    SQLite CHECK constraints are defined.
    Application-level consistency rules are defined.
    Finding-detail boundaries are defined.
    Index requirements are defined.

No unresolved physical-schema decision remains for the
`production_finding` table before Phase 1 DDL generation.

