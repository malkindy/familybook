> **Stage 2 status — consolidated physical design, finalized for FB-1100 DDL translation.**

# 1000 – Physical Database Design

## Purpose

This document defines the physical database design for the Family Book application.

It translates the approved requirements of:

    0600 – Logical Database Design

into an implementable database structure.

The physical database exists to preserve only the information required to:

- Reconstruct the imported genealogy.
- Generate the defined family charts.
- Display the required Person information.
- Support publication generation.
- Support the defined Family Book application workflow.

The database shall remain deliberately minimal.

Information shall not be stored merely because it exists in GEDCOM or might theoretically be useful in the future.

---

# Chapter 1 – Database Architecture and Conventions

## Design Principle

The source GEDCOM preserves the authoritative genealogy.

SQLite provides the working relational representation required by Family Book and stores Family Book-specific persistent configuration.

Python interprets the imported genealogy and application configuration.

The automatic-layout engine determines how the genealogy is arranged.

HTML/CSS/SVG represents the publication.

The browser previews it.

Prince produces the professional PDF.

Family Book is therefore a publication-production application built from authoritative GEDCOM genealogy.

It is not a replacement genealogy-management system.

## PS-001 Database Technology

**Classification: SYSTEM-FIXED**

The Version 1 Family Book application shall use:

    SQLite

SQLite is selected because the Family Book application:

- Operates on a relatively small genealogy.
- Is expected to contain no more than approximately 5,000 Persons.
- Does not require a separate database server.
- Does not require high-volume concurrent database access.
- Requires reliable relational integrity.
- Is deployed as a private Family Book application.
- Benefits from simple backup and portability.

A client/server database system shall not be introduced unless future requirements establish a concrete need for one.

---

## PS-002 Database Role

**Classification: SYSTEM-FIXED**

The source GEDCOM file shall remain the authoritative source of genealogy information.

SQLite shall contain the working representation of the supported genealogy information required by the Family Book application.

The imported genealogy stored in SQLite is derived from the authoritative GEDCOM source and exists for the purpose of:

- Reconstructing family relationships.
- Generating family charts.
- Generating the Person index.
- Supporting Family Book publication processing.

The SQLite database shall additionally contain Family Book-specific persistent configuration that does not originate from GEDCOM.

Examples include:

- Publication configuration.
- Theme configuration.
- Production Profile configuration.
- Other approved Family Book-specific settings.

The database is not responsible for:

- Becoming the authoritative genealogy source.
- Replacing the genealogy application that produced the GEDCOM.
- General genealogy editing.
- Automatic chart layout.
- Page composition.
- HTML generation.
- CSS generation.
- SVG generation.
- PDF rendering.
- Press preflight.

---

## PS-003 Database File

**Classification: IMPLEMENTATION**

The Family Book database shall be maintained as an SQLite database file.

Conceptually:

    familybook.db

The exact deployment path and filename may be determined during implementation.

The database file shall be treated as application data and shall not be stored inside the source-code repository as production genealogy data.

---

## PS-004 Minimal Persistence Principle

**Classification: SYSTEM-FIXED**

The physical database shall implement the minimum persistent information required by the approved Family Book specifications.

A table, column, or relationship shall have an identified requirement.

The following are not sufficient reasons to store information:

- GEDCOM supports it.
- Another genealogy application stores it.
- SQLite can store it.
- It may possibly become useful in the future.

Future requirements may extend the schema through controlled schema migration.

---

## PS-005 Genealogy Source Authority

**Classification: SYSTEM-FIXED**

The source GEDCOM file shall be authoritative for genealogy information used by the Family Book application.

This includes supported information concerning:

- Persons.
- Person names.
- Sex.
- Birth and death information.
- Families.
- Spouse/parent relationships.
- Parent-child relationships.

SQLite shall contain an imported working representation of the supported genealogy required to construct the Family Book.

Family Book shall not become an alternative genealogy-maintenance system.

Corrections to genealogy information shall normally be made in the genealogy system that produces the authoritative GEDCOM and supplied to Family Book through a subsequent GEDCOM export.
---

## PS-006 Source, Persistent Application, and Derived Information

**Classification: SYSTEM-FIXED**

Family Book shall distinguish three categories of information.

### 1. Source Genealogy

Genealogy information originates from the authoritative GEDCOM source.

Examples include:

- Persons.
- Names.
- Sex.
- Birth and death information.
- Families.
- Parent-child relationships.

The required subset of this information is imported into SQLite as the
current working genealogy.

### 2. Family Book Persistent Information

Information created specifically for Family Book may be persistently
maintained by the application.

Examples include:

- Publication configuration.
- Publication Content.
- Theme configuration.
- Production Profile configuration.
- Family Book-specific publication identity where required.
- Deliberately retained Production Artifact evidence.
- Other approved Family Book-specific settings.

This information does not become part of the authoritative genealogy.

Persistent Family Book configuration shall remain separate from the
replaceable working genealogy unless an approved requirement explicitly
defines otherwise.

### 3. Derived Information

Information calculated or generated from the current working genealogy
and Family Book configuration shall normally remain derived.

Examples include:

- Chart coordinates.
- Person Box coordinates.
- Connector routes.
- Generation placement.
- Branch widths.
- Calculated chart dimensions.
- Repeated Person appearances.
- Page assignments.
- Page breaks.
- Generated indexes.
- HTML.
- CSS.
- SVG.
- PDF content.

Derived information shall not be persisted merely because it is required
during preview or publication generation.

A generated PDF may exist as an output file without becoming editable
application state.

Where a particular generated PDF is deliberately retained as a controlled
production output, Production Artifact may persist only the justified
information required to identify, verify, validate, preflight, or approve
that output.

Production Artifact shall not convert generated layout or PDF content
into authoritative database state.

---

## PS-007 Relational Model

**Classification: SYSTEM-FIXED**

The physical database shall use SQLite's relational model.

Relationships between authoritative entities shall be represented explicitly and protected through relational integrity where practical.

The application shall not store the genealogy as one opaque JSON document, XML document, GEDCOM text block, or similar monolithic structure.

---

## PS-008 Foreign-Key Enforcement

**Classification: REQUIRED**

SQLite foreign-key enforcement shall be enabled for application database connections.

Conceptually:

    PRAGMA foreign_keys = ON;

Foreign-key definitions shall not be created while leaving SQLite foreign-key enforcement disabled.

---

## PS-009 Internal Primary Keys

**Classification: SYSTEM-FIXED**

Tables in SQLite shall use internal database primary keys where required by the physical relational structure.

The normal SQLite representation shall be:

    INTEGER PRIMARY KEY

Internal keys such as:

    person_id
    family_id

exist to identify rows and relationships within the Family Book working database.

They shall not be interpreted as:

- Authoritative genealogy identifiers.
- GEDCOM identifiers.
- Publication identifiers.
- Permanent external Person identifiers.

The authoritative genealogy identity originates from the GEDCOM source.

Family Book-specific publication identity, where required, shall remain a separate concept.
---

## PS-010 Primary-Key Naming

**Classification: DEVELOPMENT STANDARD**

Primary-key columns shall use:

    <entity>_id

Examples:

    person_id
    family_id

This convention shall be used consistently.

---

## PS-011 Internal IDs Are Not Publication IDs

**Classification: SYSTEM-FIXED**

SQLite internal identifiers shall never determine Family Book
publication-facing identifiers.

For example:

    person_id = 247

shall not imply:

    publication_id = P-000247

Internal database identifiers exist only to identify rows and support
relationships within the current Family Book database.

They shall not be exposed or interpreted as stable publication identity.

Person Publication IDs and Family Publication IDs shall be maintained
independently of SQLite internal row identity.

While the current working genealogy remains in effect, publication-facing
identifiers shall remain stable across regeneration and changes to:

- Publication configuration;
- Publication Content;
- Theme configuration;
- Production Profile selection; and
- Production Profile Values.

A complete successful GEDCOM replacement establishes a new current
working genealogy.

During that replacement, SQLite internal Person and Family identifiers
may be recreated.

New Person Publication IDs and Family Publication IDs may also be
assigned to the newly imported genealogy.

Version 1 shall not require reconciliation of publication-facing
identifiers belonging to the replaced genealogy with those assigned to
the new current working genealogy.

Therefore:

    internal database identity
        ≠
    publication-facing identity

and publication-facing identity stability applies within the lifecycle
of the current working genealogy, not across complete GEDCOM
replacements.

---

## PS-012 GEDCOM IDs and Database Keys

**Classification: SYSTEM-FIXED**

GEDCOM cross-reference identifiers shall be preserved where required for import processing and source traceability.

Examples:

    @I37@
    @F12@

They shall not be used directly as SQLite relational primary keys.

SQLite shall use internal keys for efficient relational structure.

The GEDCOM identifier identifies the corresponding record within the authoritative GEDCOM source, while the SQLite key identifies the imported working row.

The stability of GEDCOM cross-reference identifiers across subsequent exports shall not be assumed unless confirmed by the authoritative genealogy source.
---

## PS-013 Table Naming

**Classification: DEVELOPMENT STANDARD**

Table names shall use:

    lowercase_snake_case

and shall normally use singular nouns.

Examples:

    person
    family

GEDCOM tag names shall not determine internal table names.

For example, the internal tables shall not be named:

    INDI
    FAM

merely because those are GEDCOM record types.

---

## PS-014 Column Naming

**Classification: DEVELOPMENT STANDARD**

Column names shall use:

    lowercase_snake_case

Examples:

    person_id
    given_name
    birth_date
    publication_id

Names shall describe the application meaning of the stored value.

---

## PS-015 Text Storage

**Classification: PHYSICAL DESIGN**

General textual values shall use SQLite:

    TEXT

Artificial database length limits shall not be introduced unless an actual Family Book requirement defines such a limit.

Presentation limits belong to the appropriate Theme or publication specification rather than being invented by the database.

---

## PS-016 Unicode and Arabic

**Classification: REQUIRED**

The database shall preserve Unicode text required by the Family Book.

This includes:

- Arabic names.
- Latin names where present.
- Arabic and Latin numerals where required.
- Mixed Arabic/Latin content.
- Required punctuation.

Arabic information shall not require separate Arabic-specific tables.

---

## PS-017 Missing Text Values

**Classification: SYSTEM-FIXED**

An absent optional textual value shall normally be represented by:

    NULL

rather than:

    ''

Empty strings shall not be used as an alternative representation of missing information.

Input normalization should convert meaningless empty values to `NULL` where appropriate.

---

## PS-018 Required Values

**Classification: PHYSICAL DESIGN**

Columns required by the approved logical model shall use:

    NOT NULL

where appropriate.

Nullability shall be determined from the actual genealogy requirement rather than from convenience during import.

---

## PS-019 Sex

**Classification: SYSTEM-FIXED**

Person sex shall be stored using a constrained representation permitting only the values defined by the approved Family Book requirements.

Version 1 shall require:

    M
    F

An `UNKNOWN` value shall not be introduced.

The database shall enforce the permitted values.

---

## PS-020 Boolean Values

**Classification: PHYSICAL DESIGN**

Where a true binary property is required, SQLite integer representation may be used with a constraint limiting the value to:

    0
    1

Application code shall expose such values as Boolean concepts rather than arbitrary integers.

---

## PS-021 Genealogical Dates

**Classification: SPECIAL DATA REQUIREMENT**

Genealogical dates shall be physically represented in a manner that preserves the information required by 0600 and the GEDCOM Import Specification.

They shall not automatically be reduced to an SQLite date string if doing so loses:

- Original precision.
- Calendar identity.
- Hijri information.
- Required source representation.

The detailed physical structure of birth, death, and other required genealogical dates shall be defined when the relevant entity tables are designed.

---

## PS-022 No Invented Date Precision

**Classification: REQUIRED**

The database shall not manufacture date precision.

For example:

    1907

shall not automatically become:

    1907-01-01

if the source genealogy specifies only the year.

Likewise, a Hijri date shall not be discarded merely because a Gregorian equivalent is available.

The physical design shall preserve the date information required for correct Family Book display.

---

## PS-023 Constraints

**Classification: REQUIRED WHERE PRACTICAL**

SQLite constraints shall be used to protect simple and important integrity rules.

These may include:

- `PRIMARY KEY`
- `FOREIGN KEY`
- `NOT NULL`
- `UNIQUE`
- `CHECK`

The database shall provide last-line structural protection rather than relying exclusively on Python application code.

---

## PS-024 Referential Actions

**Classification: EXPLICIT DESIGN REQUIRED**

Every foreign-key relationship shall have an intentionally selected deletion/update policy.

Possible policies include:

    RESTRICT
    CASCADE
    SET NULL

The appropriate policy shall be determined according to the meaning and ownership of each relationship.

---

## PS-025 Genealogy Deletion Safety

**Classification: SYSTEM-FIXED**

Deletion of one authoritative genealogy record shall not accidentally destroy unrelated genealogy.

In particular, deleting a Person shall not silently remove an entire Family simply because that Person participates in it.

Deletion behaviour shall be explicitly defined when the physical relationships are designed.

---

## PS-026 Uniqueness

**Classification: REQUIRED WHERE APPLICABLE**

Information required to be unique by the approved specifications shall use database-level uniqueness constraints where practical.

The application shall not rely solely on user-interface validation for critical uniqueness requirements.

---

## PS-027 Indexing

**Classification: PHYSICAL DESIGN**

Indexes shall be created where required to support known Family Book operations.

Likely indexed access patterns include:

- Person lookup.
- Family lookup.
- Parent-child traversal.
- Family-member traversal.
- Publication ID lookup.
- GEDCOM source-ID lookup where required.

Indexes shall not be added speculatively without a known purpose.

With a genealogy of approximately 5,000 Persons, schema clarity and integrity take precedence over aggressive optimization.

---

## PS-028 No Chart Coordinates

**Classification: PROHIBITED**

Authoritative Person and Family tables shall not contain chart-layout coordinates such as:

    x
    y
    box_x
    box_y
    page_x
    page_y

Chart coordinates are generated by the automatic-layout engine.

---

## PS-029 No Connector Geometry

**Classification: PROHIBITED**

Connector geometry shall not be stored as authoritative genealogy.

Examples include:

    connector_x
    connector_y
    svg_path
    relationship_path

Connector geometry shall be derived from the calculated chart layout.

---

## PS-030 Repeated Person Appearances

**Classification: SYSTEM-FIXED**

A Person imported from the authoritative GEDCOM shall have one Person record in the current SQLite working representation.

A Person may nevertheless appear multiple times in generated family charts where required by the genealogy and chart-generation rules.

Therefore:

    one imported Person
        │
        ├── Chart appearance A
        ├── Chart appearance B
        └── Chart appearance C

shall still correspond to one Person row in the current imported genealogy.

Generated chart appearances are publication/layout objects and shall not create duplicate genealogy records.
---

## PS-031 No Renderer-Specific Genealogy Data

**Classification: PROHIBITED**

Authoritative genealogy tables shall not contain renderer-specific fields such as:

    html_fragment
    css_fragment
    svg_fragment
    prince_option
    pdf_coordinate

Renderer-specific representations shall be generated outside the authoritative genealogy model.

---

## PS-032 Browser Preview Data

**Classification: DERIVED**

HTML/CSS/SVG generated for browser preview shall be treated as derived application output.

The preview representation shall not become authoritative genealogy merely because it is displayed through the Family Book frontend.

---

## PS-033 PDF Output

**Classification: DERIVED ARTIFACT**

Generated PDFs are publication artifacts.

The PDF shall not become a source from which genealogy is maintained or reconstructed.

The normal information flow shall be:

    Authoritative GEDCOM
            │
            ▼
    SQLite Working Representation
            │
            ├── Family Book Configuration
            │
            ▼
       Publication Model
            │
            ▼
       HTML/CSS/SVG
            │
            ▼
          Prince
            │
            ▼
          PDF/X-4

The information flow shall not be reversed for genealogy maintenance.
---

## PS-034 SQLite Transaction Use

**Classification: IMPLEMENTATION REQUIREMENT**

Operations that modify logically related sets of genealogy data shall use database transactions.

GEDCOM import is a primary example.

A failed import shall not leave the authoritative genealogy partially imported where atomic processing is required.

---

## PS-035 GEDCOM Import and Replacement Atomicity

**Classification: REQUIRED**

Family Book Version 1 shall maintain one current working genealogy.

A new GEDCOM import intended to replace the current working genealogy
shall be processed as a controlled replacement operation.

The replacement process shall ensure that a failed or invalid import
cannot leave the database with a partially replaced genealogy.

The application shall therefore validate and prepare the incoming GEDCOM
before the existing current working genealogy is irreversibly replaced.

A successful replacement shall replace the genealogy-dependent working
data, including:

- Person;
- Family;
- Family Child; and
- the Import provenance associated with the current working genealogy.

Persistent Family Book information that is independent of the replaceable
genealogy shall not be discarded merely because a new GEDCOM is imported.

This includes, as applicable:

- Publication configuration;
- Publication Content;
- Theme configuration;
- Production Profile configuration;
- retained Production Artifact evidence; and
- retained Production Finding evidence belonging to retained Production Artifacts.

If validation, import, relationship construction, or replacement fails,
the previously valid current working genealogy shall remain intact and
usable.

The database shall never be left in an intermediate state in which, for
example:

- Persons belong to the new GEDCOM while Families belong to the old one;
- only part of the new Family structure has been installed;
- Family Child relationships are incomplete; or
- the current Import provenance identifies a GEDCOM that did not
  successfully become the current working genealogy.

The final installation of a successfully prepared genealogy shall occur
within an SQLite transaction or an equivalent atomic mechanism.

Version 1 shall not reconcile the replaced genealogy with the newly
imported genealogy.

Old Person IDs, Family IDs, GEDCOM XREF values, and publication-facing
identifiers are therefore not required to be mapped to corresponding
identifiers in the new current working genealogy.

The detailed parsing and validation procedure shall remain the
responsibility of the GEDCOM Import Specification.

---

## PS-036 Database Backup

**Classification: OPERATIONAL REQUIREMENT**

The application architecture shall permit straightforward backup of the Family Book database.

Because SQLite uses a file-based database, backup may be based on controlled copying or SQLite-supported backup mechanisms.

A database shall not be copied unsafely while an active write operation could produce an inconsistent backup.

---

## PS-037 Database Portability

**Classification: DESIGN BENEFIT**

The Family Book database should remain portable between compatible installations of the application.

The database shall not depend on machine-specific absolute paths for authoritative genealogy information unless an explicit requirement makes such a path unavoidable.

---

## PS-038 Schema Versioning

**Classification: REQUIRED**

The SQLite schema shall have a controlled version.

Future application versions shall be able to determine which database schema version they are opening.

Schema changes shall be performed through controlled migrations.

The migration mechanism shall be selected during implementation and need not introduce a heavyweight migration framework unless justified.

---

## PS-039 Application Access

**Classification: SYSTEM-FIXED**

The Family Book backend shall be responsible for normal database access.

The browser frontend shall not access the SQLite database directly.

The normal path shall be:

    Browser
       │
       ▼
    Flask Application
       │
       ▼
    Python Application Logic
       │
       ▼
    SQLite

This preserves validation and application rules between the user interface and the authoritative data.

---

## PS-040 Database Scale

**Classification: VERSION 1 ASSUMPTION**

Version 1 shall be designed for GEDCOM datasets containing no more than approximately:

    5,000 Persons

plus their associated Family and relationship records.

The physical design shall remain efficient at this scale without introducing infrastructure intended for substantially larger multi-user systems.

---

# Chapter 1 – Architecture Summary

The approved Version 1 architecture is:

    Authoritative GEDCOM
           │
           │ import / replacement
           ▼
    ┌──────────────────────────────┐
    │            SQLite            │
    │                              │
    │ Current Working Genealogy    │
    │ +                            │
    │ Persistent Family Book Data  │
    └──────────────┬───────────────┘
                   │
                   ▼
          Flask / Python
                   │
                   ▼
       Genealogy / Publication Logic
                   │
                   ▼
        Automatic Layout Engine
                   │
                   ▼
          HTML + CSS + SVG
             │           │
             │           └────────────► Prince
             │                              │
             ▼                              ▼
       Browser Preview                   PDF Output
                                            │
                                            ▼
                                         Preflight
                                            │
                                            ▼
                                      PRESS-READY PDF

The browser interacts with the Family Book application through the
Flask/Python backend and shall not access SQLite directly.

The database remains deliberately small.

SQLite stores:

- the current working representation of the supported genealogy imported
  from the authoritative GEDCOM;
- persistent Publication configuration and Publication Content;
- Theme configuration;
- Production Profile configuration;
- deliberately retained Production Artifact evidence where required; and
- dependent Production Finding evidence belonging to retained Production Artifacts.

SQLite does not become the authoritative genealogy source.

Generated layout and rendering information remains derived and shall not
be persisted merely because it is required during generation.

A generated PDF may be retained as an output file without becoming
editable application state.

Where a particular output is deliberately retained as controlled
production evidence, only the justified Production Artifact information
and dependent Production Finding evidence required by the approved
logical and physical models shall be persisted.

---

## Design Principle

The authoritative GEDCOM preserves the genealogy.

SQLite provides the current working relational representation of that
genealogy and preserves the Family Book-specific persistent information
required by the application.

Python interprets the working genealogy and persistent Family Book
configuration.

The automatic-layout engine determines how the genealogy is arranged.

HTML/CSS/SVG represents the generated publication.

The browser provides preview.

Prince produces the professional PDF.

The generated PDF is output rather than editable Family Book state.

If genealogy data is incorrect, it shall be corrected at the
authoritative source and supplied through a new GEDCOM import.

If publication appearance or production configuration requires change,
the appropriate Family Book configuration shall be changed and the
publication generated again.

Each component therefore has a separate responsibility, and the database
shall not absorb responsibilities belonging to genealogy maintenance,
automatic layout, rendering, or generated publication output.

---

# Chapter 2 – Table Inventory

## PS-041 Purpose of the Table Inventory

**Classification: PHYSICAL DESIGN**

This chapter establishes the minimum Version 1 physical table inventory
required to implement the approved Logical Database Design.

The physical schema shall implement the persistent logical responsibilities
defined by FB-0600 without introducing additional business entities merely
for:

- programming convenience;
- temporary calculations;
- chart layout;
- rendering;
- generated page composition;
- historical configuration versioning;
- speculative future requirements; or
- concepts explicitly removed from the approved Version 1 logical model.

The Version 1 application-data schema shall therefore be based on the ten
persistent logical entities approved in FB-0600.

A physical infrastructure table may additionally exist where required for
database operation or schema management.

Such an infrastructure table shall not be interpreted as an additional
Family Book logical entity.

---

## PS-042 Application Table Inventory

**Classification: STAGE 2 RECONCILED**

The Version 1 database has **15 application-data tables**: nine genealogy/configuration tables and six production-output persistence tables. The ten logical entities in FB-0600 remain unchanged; the additional five physical refinements of Production Artifact support separate technical evidence, external preflight, human decisions, and lifecycle history.

    production_artifact
    production_evaluation
    production_finding
    production_preflight_run
    production_authorization
    production_artifact_event

`production_finding` belongs to `production_evaluation`, not directly to `production_artifact`. All six output tables are outside automatic GEDCOM replacement.

---

## PS-043 Import Table

**Classification: REQUIRED**

Table:

    import

Purpose:

Stores provenance for the GEDCOM import that established the current
working genealogy.

Family Book Version 1 maintains one current working genealogy.

The Import table therefore supports current-source provenance rather than
a general historical archive of every GEDCOM import attempt.

Import information may include, where justified:

- internal Import identity;
- source filename;
- source fingerprint or checksum;
- import date/time;
- relevant source metadata;
- import statistics; and
- other provenance information required by the approved import workflow.

The Import table shall not store an arbitrary relational copy of GEDCOM
syntax or unsupported GEDCOM content.

A successful complete GEDCOM replacement establishes new current Import
provenance together with the new current working genealogy.

A failed import shall not replace the valid current Import provenance.

---

## PS-044 Person Table

**Classification: REQUIRED**

Table:

    person

Purpose:

Stores one working Person record for each supported individual in the
current imported genealogy.

The Person table shall contain the Person information required by the
approved Logical Database Design.

Conceptually:

    person
       │
       ├── internal database identity
       ├── GEDCOM source identity
       ├── publication-facing identity
       ├── sex
       ├── name
       ├── birth information
       └── death information

A Person shall exist once in the current working genealogy regardless of
how many generated charts contain that Person.

Generated Person appearances shall not create additional Person rows.

The Person table is part of the replaceable current working genealogy and
does not become the authoritative genealogy source.

---

## PS-045 Family Table

**Classification: REQUIRED**

Table:

    family

Purpose:

Stores each supported Family relationship structure in the current working
genealogy.

Conceptually:

              family
              /    \
             /      \
        person      person
        spouse 1    spouse 2

The Family table shall reference the applicable Person records rather than
duplicating Person information.

The Family table shall also contain the Family publication-facing identity
required by the approved Logical Database Design.

The Family table is part of the replaceable current working genealogy.

---

## PS-046 Spouses Within Family

**Classification: PHYSICAL DESIGN**

The two spouse or parent references required by the approved Version 1
genealogy model shall be represented directly by the Family table.

Conceptually:

    family
       │
       ├── spouse_1 → person
       └── spouse_2 → person

A separate Family-member table shall not be introduced solely to represent
these two references.

The exact column names, nullability, foreign keys and referential actions
shall be defined in the Family table design.

---

## PS-047 Family Child Table

**Classification: REQUIRED**

Table:

    family_child

Purpose:

Represents the relationship between a Family and each child belonging to
that Family.

Conceptually:

            family
               │
        ┌──────┼──────┐
        │      │      │
      child  child  child
        │      │      │
        ▼      ▼      ▼
      person person person

A Family may have zero to many Family Child rows.

Each Family Child row shall reference:

- one Family; and
- one Person representing the child.

Family Child shall also preserve the deterministic child order required
for publication generation.

---

## PS-048 Why Children Are Not Family Columns

**Classification: DESIGN DECISION**

Children shall not be represented using repeating Family columns such as:

    child_1
    child_2
    child_3
    child_4

because the number of children is variable.

The `family_child` table provides the required one-to-many relationship
without imposing an artificial maximum family size.

---

## PS-049 Current Working Genealogy

**Classification: SYSTEM-FIXED**

The following tables together form the replaceable current working
genealogy:

    person
    family
    family_child

The associated:

    import

table identifies the source provenance of that current working genealogy.

A successful complete GEDCOM replacement shall replace the current
genealogy-dependent working data and its current Import provenance as one
controlled operation.

Version 1 shall not retain previous Person, Family or Family Child rows as
historical genealogy merely because they belonged to an earlier import.

Version 1 shall not require cross-import reconciliation between the
replaced genealogy and the new current working genealogy.

---

## PS-050 GEDCOM Source Identifiers

**Classification: REQUIRED**

The physical database shall preserve GEDCOM source identifiers required
for import processing and source traceability.

Examples include:

    Person ← @I37@
    Family ← @F12@

Where a GEDCOM source identifier belongs directly to a Person or Family,
it shall normally be stored with that working entity.

GEDCOM source identifiers shall not be used as SQLite primary keys.

Their stability across separate GEDCOM exports shall not be assumed.

No cross-import mapping table shall be introduced merely to reconcile old
and new GEDCOM source identifiers.

---

## PS-051 No Generic GEDCOM Tables

**Classification: NOT REQUIRED**

Version 1 shall not introduce generic GEDCOM-storage tables such as:

    gedcom_record
    gedcom_tag
    gedcom_value
    gedcom_node

The database shall represent the Family Book information required by the
approved logical model rather than reproduce arbitrary GEDCOM syntax as
relational data.

The authoritative GEDCOM remains outside the Family Book database.

---

## PS-052 No Additional Genealogy Entity Tables

**Classification: NOT REQUIRED FOR VERSION 1**

The approved Version 1 logical model does not require separate tables such
as:

    person_name
    sex
    gender
    birth
    death
    event
    event_type
    person_event
    family_event
    source
    citation
    repository
    note
    marriage_status

Required Person name, sex, birth and death information shall be physically
represented within the Person design where defined by the approved logical
requirements.

Additional genealogy entities shall not be introduced merely because
GEDCOM is capable of representing them.

---

## PS-053 Publication Table

**Classification: REQUIRED**

Table:

    publication

Purpose:

Stores the persistent configuration that defines the Family Book
publication as a whole.

Version 1 maintains one current Publication configuration.

Publication shall contain publication-level information justified by the
approved Logical Database Design.

Publication does not duplicate the genealogy.

Publication persists independently of ordinary regeneration and shall not
be discarded merely because the current GEDCOM genealogy is replaced.

The exact Publication columns and singleton enforcement mechanism shall be
defined in the Publication physical design.

---

## PS-054 Publication Content Table

**Classification: REQUIRED**

Table:

    publication_content

Purpose:

Stores authored or configured publication content that is not part of the
authoritative genealogy.

Publication Content may represent approved publication material such as
front matter, introductory material, acknowledgements, explanatory text,
or other content categories defined by the Publication Specification.

Conceptually:

    publication
         │
         │ 1:N
         ▼
    publication_content

Publication Content shall remain separate from Person and Family genealogy.

A GEDCOM replacement shall therefore not discard Publication Content merely
because the current working genealogy changes.

Generated page placement of Publication Content shall remain derived and
shall not be stored in this table unless an approved persistent requirement
explicitly requires it.

---

## PS-055 Theme Property Table

**Classification: REQUIRED**

Table:

    theme_property

Purpose:

Stores the current editable Theme configuration as controlled property
values.

Theme Property may define approved visual and layout intent such as:

- page-related visual preferences;
- permitted orientation;
- margins;
- fonts;
- font sizes;
- text styles;
- colors;
- Person Box dimensions;
- borders;
- spacing;
- connector appearance; and
- other approved Theme properties.

The exact supported property names, value representation, constraints and
validation rules shall be defined by the applicable Theme and physical
database specifications.

Version 1 shall not require separate persistent Theme identity, Theme
Version, Theme inheritance or Publication Theme Override tables.

The current Theme is represented by the current set of Theme Property
values.

---

## PS-056 Theme Is Configuration, Not Genealogy

**Classification: SYSTEM-FIXED**

Theme Property is persistent Family Book configuration.

It is not part of the authoritative genealogy and shall not be stored in:

    person
    family
    family_child

Theme Property persists across ordinary generation and regeneration.

A complete GEDCOM replacement shall not discard Theme Property merely
because the current working genealogy changes.

Generated coordinates, page assignments and layout results shall not be
stored as Theme Property values.

---

## PS-057 Production Profile Table

**Classification: REQUIRED**

Table:

    production_profile

Purpose:

Identifies a reusable production environment, provider, printer or
production standard whose technical requirements constrain generated
output.

Production Profile represents the profile identity and descriptive
information required by the approved logical model.

It shall not use a separate Version entity merely to preserve historical
configuration states.

Where Production Profile configuration is changed, the current profile
configuration is updated according to the application workflow.

---

## PS-058 Production Profile Value Table

**Classification: REQUIRED**

Table:

    production_profile_value

Purpose:

Stores controlled technical requirements belonging to a Production
Profile.

Conceptually:

    production_profile
            │
            │ 1:N
            ▼
    production_profile_value

Examples may include approved production requirements concerning:

- required bleed;
- output standards;
- technical page requirements;
- production tolerances; or
- other provider-specific technical settings.

Production Profile Value shall represent technical production requirements,
not general visual Theme preferences.

The exact supported property names, value representations, units,
constraints and validation rules shall be defined in the relevant
Production Profile physical design.

---

## PS-059 Theme and Production Separation

**Classification: SYSTEM-FIXED**

Theme Property and Production Profile Value shall remain physically
separate because they represent different responsibilities.

Theme Property defines publication appearance and layout intent.

Production Profile Value defines technical requirements imposed by the
selected production environment.

For example:

    Production Profile Value
        → required bleed = 3 mm

while Theme and generation logic may determine how backgrounds or artwork
extend through the available bleed area.

The required bleed dimension shall therefore belong to Production Profile
configuration and shall not be duplicated as an independent Theme Property.

Where a mandatory Production Profile requirement conflicts with a Theme
preference, the mandatory production requirement shall constrain the
generated output.

---

## PS-060 Production Artifact Table

**Classification: STAGE 2 RECONCILED**

`production_artifact` registers only deliberately retained, immutable controlled PDF bytes and their generation provenance. Registration is an explicit operation, not an automatic consequence of rendering. Its immutable attributes include file reference, SHA-256 checksum, file size, renderer identity/version, timestamp, and effective generation state. Internal evaluation results, external preflight, human approval, derived readiness, and lifecycle events are stored or derived separately according to the authoritative physical schedule. An unregistered temporary PDF is not controlled production evidence.

---

## PS-061 Production Artifact Is Not Version History

**Classification: SYSTEM-FIXED**

Production Artifact shall not become a general historical snapshot system
for:

- genealogy;
- Publication;
- Publication Content;
- Theme Property;
- Production Profile; or
- Production Profile Value.

Version 1 shall not introduce configuration snapshot tables merely so an
old generated PDF can reconstruct every mutable database value that existed
at generation time.

The retained PDF, together with the immutable `generation_state` snapshot
and the justified Production Artifact evidence required to identify and
verify that exact output, constitutes the controlled output evidence defined
by the approved logical and physical models.

Dependent Production Finding evidence shall record detailed validation or
preflight findings where applicable.


---

## PS-062 Generated PDF Storage

**Classification: SYSTEM-FIXED**

The generated PDF shall not normally be stored as a binary object inside
SQLite.

The PDF shall normally exist as a generated output file.

The existence of a PDF file does not by itself require a Production
Artifact row.

Where the PDF is deliberately retained as a controlled production output,
Production Artifact may store the justified file reference and verification
information required by the approved workflow.

The PDF shall never become a source from which genealogy is edited or
reconstructed.

---

## PS-063 No Persistent Chart or Layout Tables

**Classification: NOT REQUIRED**

Version 1 shall not create persistent application-data tables such as:

    chart
    chart_person
    chart_coordinate
    connector
    page
    page_assignment
    layout_result
    svg_fragment

merely to persist generated publication layout.

The following remain derived:

- chart membership where derivable;
- repeated Person appearances;
- Person Box coordinates;
- Family coordinates;
- connector routes;
- page assignments;
- page breaks;
- chart orientation selected during generation;
- calculated dimensions;
- generated indexes;
- HTML;
- CSS; and
- SVG.

These values shall be generated when required.

---

## PS-064 Publication-Facing Identity

**Classification: REQUIRED**

Publication-facing Person and Family identifiers shall be stored with the
applicable Person and Family records rather than in a separate identity
mapping subsystem.

These identifiers shall remain independent of SQLite internal primary keys.

While the current working genealogy remains in effect, publication-facing
identifiers shall remain stable across regeneration and changes to
persistent Family Book configuration.

A complete successful GEDCOM replacement may establish new
publication-facing Person and Family identifiers.

Version 1 shall not require a table that maps publication-facing identifiers
from the replaced genealogy to identifiers in the new current working
genealogy.

---

## PS-065 Genealogy Replacement Boundary

**Classification: STAGE 2 RECONCILED**

A complete GEDCOM replacement atomically replaces only `import`, `person`, `family`, and `family_child`. Publication configuration, Theme, Production Profile, and all six retained Production Output tables survive replacement.

Retained output evidence:

    production_artifact
    production_evaluation
    production_finding
    production_preflight_run
    production_authorization
    production_artifact_event

Historical artifact evidence shall not be deleted as a side effect of importing new genealogy.

---

## PS-066 Schema Metadata

**Classification: REQUIRED**

The application shall maintain sufficient physical database metadata to
identify the schema version.

A lightweight infrastructure table may therefore be used:

    schema_version

unless the selected migration mechanism provides an equivalent
authoritative schema-version mechanism.

`schema_version` is a physical database infrastructure table.

It is not one of the ten persistent Family Book logical entities.

The application shall not maintain duplicate competing schema-version
authorities.

---

## PS-067 Application Table Inventory

**Classification: STAGE 2 RECONCILED**

The physical model consists of exactly **15 application-data tables**: `import`, `person`, `family`, `family_child`, `publication`, `publication_content`, `theme_property`, `production_profile`, `production_profile_value`, `production_artifact`, `production_evaluation`, `production_finding`, `production_preflight_run`, `production_authorization`, and `production_artifact_event`. Infrastructure `schema_version`, when installed, is not counted as application data. Ten FB-0600 logical entities remain unchanged; the additional tables are justified physical refinements.

---

## PS-068 Infrastructure Table Inventory

**Classification: PHYSICAL INFRASTRUCTURE**

The physical database may additionally contain:

| Table | Purpose | Category |
|---|---|---|
| `schema_version` | Identifies the installed physical schema version | Infrastructure |

The presence of `schema_version` does not change the ten-entity logical
model.

Therefore:

    10 logical entities
        =
    15 application-data tables

plus:

    physical infrastructure
        =
    schema_version, where required

---

## PS-069 Tables Explicitly Removed from the Earlier Design

**Classification: NOT REQUIRED**

The revised Version 1 physical schema shall not retain obsolete tables from
the earlier architecture such as:

    theme
    theme_version
    theme_version_value
    publication_theme_override
    production_profile_version
    production_artifact_theme_override

or equivalent tables whose only purpose is to recreate the removed:

- Theme version hierarchy;
- Theme inheritance model;
- Publication Theme override model;
- Production Profile version hierarchy; or
- historical configuration snapshot architecture.

These concepts are not part of the frozen Version 1 Logical Database
Design.

They shall not be reintroduced during physical implementation without an
approved logical-design change.

---

## PS-070 Other Tables Explicitly Not Required

**Classification: NOT REQUIRED**

The Version 1 physical design does not require:

    person_name
    sex
    gender
    birth
    death
    event
    event_type
    person_event
    family_event
    source
    citation
    repository
    note
    marriage_status
    gedcom_record
    gedcom_tag
    gedcom_value
    gedcom_node
    chart
    chart_person
    chart_coordinate
    connector
    page
    page_assignment
    layout_result
    svg_fragment
    pdf_document

These tables shall not be introduced unless a subsequently approved
requirement establishes a genuine need for them.

---

## PS-071 Version 1 Physical Structure Summary

The Version 1 application-data structure is conceptually:

    import
       │
       ▼
    ┌───────────────────────────────────┐
    │     Current Working Genealogy     │
    │                                   │
    │  person                           │
    │     ▲                             │
    │     │                             │
    │  family ─────► family_child ──────┘
    └────────────────┬──────────────────┘
                     │
                     │ used by
                     ▼
                publication
                     │
                     └────► publication_content


                theme_property


            production_profile
                     │
                     ▼
          production_profile_value


          production_artifact
          controlled-output evidence
              ├── production_evaluation ── production_finding
              ├── production_preflight_run
              ├── production_authorization
              └── production_artifact_event

    -------------------------------------

          Physical Infrastructure

              schema_version

The configuration and genealogy are combined by application and generation
logic when producing the Family Book.

Conceptually:

    Current Working Genealogy
               +
          Publication
               +
      Publication Content
               +
        Theme Property
               +
    Selected Production Profile
               +
    Production Profile Values
               │
               ▼
        Generation / Layout
               │
               ▼
         HTML + CSS + SVG
          /             \
         ▼               ▼
    Browser Preview     Prince
                           │
                           ▼
                       PDF Output
                           │
                 controlled retention
                     where required
                           │
                           ▼
                 Production Artifact

The database shall remain smaller than the application.

The authoritative genealogy remains in the source GEDCOM.

SQLite stores the current working genealogy and explicitly required
persistent Family Book information.

The application derives charts, layouts, pages and rendered publication
output from that information.

Generated information shall not become persistent database state merely
because it exists during generation.

A deliberately retained controlled output is represented through the
limited Production Artifact responsibility defined by the approved logical
model together with its dependent Production Finding evidence where
detailed validation or preflight findings are retained.


---

# Chapter 3 – Person Table

## PS-072 Person Table Purpose

**Classification: IMPORTED GENEALOGY**

The `person` table shall contain one working record for each supported
individual in the current working genealogy imported from the authoritative
GEDCOM source.

The Person row exists so that Family Book can:

- reconstruct genealogy relationships;
- generate family charts;
- generate Person Boxes;
- generate the Person index; and
- perform publication processing.

The `person` table forms part of the replaceable current working genealogy.

It is not the authoritative source for genealogy maintenance.

Corrections to imported Person genealogy shall normally be made in the
authoritative genealogy source and supplied through a subsequent GEDCOM
import.

A successful complete GEDCOM replacement may replace all existing Person
rows with newly imported Person rows.

---

## PS-073 Table Name

**Classification: SYSTEM-FIXED**

The physical table name shall be:

    person

---

## PS-074 Person Primary Key

**Classification: REQUIRED**

Each Person shall have an internal SQLite primary key:

    person_id INTEGER PRIMARY KEY

`person_id` is the application's internal database identity for a Person
within the current working genealogy.

It shall not be:

- imported from GEDCOM;
- displayed as the publication-facing Person ID;
- derived from the GEDCOM identifier; or
- interpreted as identity that must survive complete GEDCOM replacement.

While the current working genealogy remains in effect, `person_id` provides
stable relational identity for references to that Person within the
database.

A successful complete GEDCOM replacement may delete and recreate Person
rows and may therefore establish different `person_id` values.

No mapping between old and new `person_id` values is required by Version 1.

---

## PS-075 GEDCOM Person Identifier

**Classification: REQUIRED FOR IMPORT TRACEABILITY**

Each Person shall retain the GEDCOM cross-reference identifier belonging
to that Person in the current imported genealogy.

Column:

    gedcom_id TEXT NOT NULL

Example:

    @I247@

The GEDCOM identifier represents source identity within the current GEDCOM
genealogy.

It is distinct from:

    person_id

and from:

    publication_id

The GEDCOM identifier shall not be used as the SQLite primary key.

Its stability across separate GEDCOM exports or complete GEDCOM
replacements shall not be assumed.

---

## PS-076 Person-to-Import Relationship

**Classification: NOT REQUIRED**

The `person` table shall not require a per-row foreign key such as:

    gedcom_import_id

The Version 1 database maintains one current working genealogy rather than
multiple historical genealogies simultaneously.

The current `import` record provides provenance for the current working
genealogy as a whole.

Therefore every current Person implicitly belongs to the genealogy
established by the current Import.

A separate Import foreign key on every Person row would not distinguish
multiple simultaneously valid import contexts in Version 1 and is
therefore unnecessary.

When a successful complete GEDCOM replacement occurs:

- the current Person rows are replaced;
- the current Family rows are replaced;
- the current Family Child rows are replaced; and
- the current Import provenance is replaced as part of the same controlled
  operation.

The previous Person-to-Import association therefore does not need to be
preserved through a per-Person foreign key.

---

## PS-077 GEDCOM Person Identifier Uniqueness

**Classification: REQUIRED**

Because the `person` table contains Persons from only the current working
genealogy, each GEDCOM Person identifier shall be unique directly within
that table.

The database shall enforce:

    UNIQUE (gedcom_id)

This prevents two current Person rows from representing the same GEDCOM
individual.

The earlier compound uniqueness rule:

    UNIQUE (gedcom_import_id, gedcom_id)

is not required because multiple historical import populations do not
coexist in the Version 1 Person table.

A complete GEDCOM replacement may reuse a GEDCOM identifier that existed
in the replaced genealogy.

Such reuse shall not imply that the old and new Person are the same
persistent Family Book database entity.

---

## PS-078 Sex

**Classification: REQUIRED**

Column:

    sex TEXT NOT NULL

Permitted values:

    M
    F

The database shall enforce:

    CHECK (sex IN ('M', 'F'))

No `UNKNOWN` value shall be introduced in Version 1.

---

## PS-079 Name Storage Principle

**Classification: SYSTEM-FIXED**

The database shall preserve the Person name information required to produce the Family Book Person Box and index.

Name information shall remain part of the Person record.

Version 1 shall not create a separate `person_name` table.

---

## PS-080 Given Name

**Classification: PERSON DATA**

Column:

    given_name TEXT

This field stores the Person's given/personal name component where available from the supported GEDCOM data.

Example:

    أحمد

---

## PS-081 Surname

**Classification: PERSON DATA**

Column:

    surname TEXT

This field stores the surname/family-name component where available from the supported GEDCOM data.

Example:

    التجريبي

The application shall not manufacture a surname when the source genealogy does not contain one.

---

## PS-082 Original Name

**Classification: SOURCE FIDELITY**

The physical design shall preserve the original supported Person name representation where required by the GEDCOM Import Specification.

Column:

    name_original TEXT

Example GEDCOM-derived representation:

    Ahmad /Al-Tajribi/

This value exists for source fidelity and import verification.

It shall not automatically determine how the name is displayed in the Family Book.

---

## PS-083 Display Name Is Derived

**Classification: DERIVED**

The final Person Box display name shall not require a separate authoritative `display_name` column.

The displayed name shall be produced from the authoritative Person name information according to the applicable Theme and publication rules.

This prevents the database from maintaining two competing authoritative representations of the same name.

---

## PS-084 Birth Date Requirement

**Classification: PERSON DATA**

The `person` table shall preserve the supported birth-date information
imported from the authoritative GEDCOM source.

The physical representation shall support:

- exact dates;
- partial dates;
- qualified dates;
- date ranges;
- Gregorian source dates;
- Hijri source dates; and
- absence of a birth date.

The stored structured components shall represent the authoritative source
calendar.

The database shall not manufacture missing date components or persist a
calculated alternate-calendar representation merely because that
representation may be displayed in the Family Book.

The complete physical rules for genealogical dates are defined in
Chapter 3A.

---

## PS-085 Birth Date Qualifier

**Classification: REQUIRED**

Column:

    birth_date_qualifier TEXT

The qualifier shall preserve the semantic nature of the imported birth-date
expression.

Permitted Version 1 values are:

    EXACT
    ABT
    BEF
    AFT
    BET

Where no birth date is available, the qualifier may be `NULL`.

The detailed qualifier semantics are defined in Chapter 3A.

---

## PS-086 Birth Calendar

**Classification: DATE FIDELITY**

Column:

    birth_calendar TEXT

Where a supported birth date exists, this column identifies the calendar
of the authoritative source representation.

Permitted Version 1 values shall include:

    GREGORIAN
    HIJRI

This column identifies the calendar of the stored structured birth-date
components.

It shall not identify a calendar representation calculated only for
display.

---

## PS-087 Birth Primary Date Components

**Classification: PERSON DATA**

Columns:

    birth_year INTEGER
    birth_month INTEGER
    birth_day INTEGER

These columns represent the primary birth-date value in the calendar
identified by:

    birth_calendar

Therefore, if:

    birth_calendar = GREGORIAN

the components represent a Gregorian date.

If:

    birth_calendar = HIJRI

the same components represent a Hijri date.

The database shall not maintain separate parallel fields such as:

    birth_hijri_year
    birth_hijri_month
    birth_hijri_day

merely to store a calculated second-calendar representation.

Month and day shall remain `NULL` where the source date does not provide
that precision.

---

## PS-088 Birth Date Range End

**Classification: PERSON DATA**

To support a qualified birth-date range, the Person table shall provide:

    birth_end_calendar TEXT
    birth_end_year INTEGER
    birth_end_month INTEGER
    birth_end_day INTEGER

These columns represent the second boundary of a birth-date expression
where:

    birth_date_qualifier = BET

For non-range birth dates, the end-date components shall normally remain
`NULL`.

The detailed range-integrity rules are defined in Chapter 3A.

---

## PS-089 Birth Original Date Representation

**Classification: SOURCE FIDELITY**

Column:

    birth_date_original TEXT

This column shall preserve the supported original GEDCOM birth-date
expression.

Examples include:

    12 MAR 1947
    1947
    MAR 1947
    ABT 1947
    BEF 1900
    BET 1940 AND 1945

The original expression exists for source fidelity, verification and
diagnosis of import interpretation.

It shall not replace the structured birth-date components required for
application processing.

---

## PS-090 Derived Birth Calendar Representation

**Classification: DERIVED**

Where the Family Book requires display of a birth date in a calendar other
than the authoritative source calendar, the alternate representation shall
be calculated by the application.

For example:

    authoritative source
        birth_calendar = GREGORIAN
        birth_year     = 1929

may be displayed with a corresponding Hijri representation.

Likewise, an authoritative Hijri birth date may be displayed with a
corresponding Gregorian representation.

The calculated representation shall not be persisted as a second
authoritative birth date merely because it is displayed.

Calendar conversion shall preserve source precision and qualification.

---

## PS-091 Death Date Requirement

**Classification: PERSON DATA**

The `person` table shall preserve supported death-date information using
the same source-calendar, precision, qualification and fidelity principles
as birth information.

Death information shall remain optional because a living Person does not
have a death date.

The complete physical rules for genealogical dates are defined in
Chapter 3A.

---

## PS-092 Death Date Qualifier

**Classification: REQUIRED**

Column:

    death_date_qualifier TEXT

Permitted Version 1 values are:

    EXACT
    ABT
    BEF
    AFT
    BET

Where no death date is available, the qualifier may be `NULL`.

---

## PS-093 Death Calendar

**Classification: DATE FIDELITY**

Column:

    death_calendar TEXT

Where a supported death date exists, this column identifies the calendar
of the authoritative source representation.

Permitted Version 1 values shall include:

    GREGORIAN
    HIJRI

It follows the same source-fidelity principle as:

    birth_calendar

---

## PS-094 Death Primary Date Components

**Classification: PERSON DATA**

Columns:

    death_year INTEGER
    death_month INTEGER
    death_day INTEGER

These components represent the authoritative death date in the calendar
identified by:

    death_calendar

The database shall not maintain separate parallel fields such as:

    death_hijri_year
    death_hijri_month
    death_hijri_day

merely to store a calculated alternate-calendar representation.

Missing components shall remain `NULL`.

---

## PS-095 Death Date Range End

**Classification: PERSON DATA**

To support a qualified death-date range, the Person table shall provide:

    death_end_calendar TEXT
    death_end_year INTEGER
    death_end_month INTEGER
    death_end_day INTEGER

These columns represent the second boundary where:

    death_date_qualifier = BET

For non-range death dates, the end-date components shall normally remain
`NULL`.

---

## PS-096 Death Original Date Representation

**Classification: SOURCE FIDELITY**

Column:

    death_date_original TEXT

This column shall preserve the supported original GEDCOM death-date
expression.

It follows the same source-fidelity principle as:

    birth_date_original

The original expression shall not replace the structured date components
required for application processing.

---

## PS-097 Genealogical Date Physical Authority

**Classification: SYSTEM-FIXED**

Chapter 3A defines the detailed Version 1 physical rules for genealogical
birth and death dates.

The Person table shall therefore use the following conceptual structure
for each supported genealogical date:

    qualifier
    calendar
    year
    month
    day

    end_calendar
    end_year
    end_month
    end_day

    original_expression

The primary structured components represent the authoritative source
calendar.

Alternate Gregorian or Hijri representations produced by calendar
conversion are derived information.

The database shall not maintain two parallel authoritative date structures
for the same genealogical date.

The database shall preserve:

- source calendar;
- source precision;
- qualification;
- range semantics where applicable; and
- original supported GEDCOM expression.

Missing precision shall never be invented.
---

## PS-098 Person Publication ID

**Classification: REQUIRED**

Each Person shall contain the publication-facing identifier required by
the approved Publication ID specification.

Column:

    publication_id TEXT NOT NULL

Example:

    P-001274

The Person Publication ID is distinct from:

    person_id
    gedcom_id

The Publication ID exists for stable publication-facing identification of
the Person while the current working genealogy remains in effect.

It shall not be derived from:

- the SQLite `person_id`;
- the GEDCOM `gedcom_id`; or
- chart position, page position, or generation order.

Changes to Publication configuration, Publication Content, Theme
configuration, Production Profile configuration, or ordinary regeneration
shall not change the Person Publication ID.

A complete successful GEDCOM replacement may establish new Person
Publication IDs for the newly imported current working genealogy.

Version 1 shall not require reconciliation between Person Publication IDs
belonging to the replaced genealogy and those assigned to the new current
working genealogy.

---

## PS-099 Person Publication ID Uniqueness

**Classification: REQUIRED**

A Person Publication ID shall be unique within the current working
genealogy.

The database shall enforce:

    UNIQUE (publication_id)

Because the `person` table contains only the current working genealogy,
no Import identifier or historical genealogy identifier is required as
part of this uniqueness constraint.

The database shall not permit two current Person rows to share the same
publication-facing identity.

A complete GEDCOM replacement may reuse a publication-facing identifier
that existed in the replaced genealogy.

Such reuse shall not imply persistent identity or reconciliation between
the old Person and the new Person.

---

## PS-100 No Family ID on Person

**Classification: DESIGN DECISION**

The `person` table shall not contain a single:

    family_id

column.

A Person may participate in more than one Family, for example as:

- A child in one Family.
- A spouse/parent in another Family.
- A spouse/parent in more than one Family where the genealogy requires it.

Family membership shall therefore be reconstructed through the Family relationships.

---

## PS-101 No Marriage Status

**Classification: NOT STORED**

The Person table shall not contain:

    marriage_status

because general marital status is not required for Family Book chart generation or display.

Family relationships provide the structural information required by the application.

---

## PS-102 No Notes

**Classification: NOT STORED**

The Person table shall not contain general genealogy notes.

Examples of excluded fields include:

    notes
    biography
    comments

unless a future approved Family Book requirement explicitly introduces such information.

---

## PS-103 No Sources or Citations

**Classification: NOT STORED**

The Person table shall not contain genealogy source or citation information.

Source research information is outside the Version 1 Family Book data scope.

---

## PS-104 No Address or Contact Information

**Classification: NOT STORED**

The Person table shall not store:

- Address.
- Telephone number.
- Email address.
- Social-media information.
- General contact information.

These are not required to reconstruct or publish the defined Family Book charts.

---

## PS-105 No Chart Geometry

**Classification: NOT STORED**

The Person table shall not contain:

- Chart number.
- Page number.
- X coordinate.
- Y coordinate.
- Box width.
- Box height.
- Connector position.

These are derived publication/layout properties.

---

## PS-106 No Repetition Counter

**Classification: NOT STORED**

The Person table shall not store how many times the Person appears in the generated charts.

Repetition is determined by the chart-generation process.

---

## PS-107 No Derived Age

**Classification: NOT STORED**

The Person table shall not store calculated values such as:

    age
    age_at_death

Such information can be derived from authoritative dates where required.

---

## PS-108 Person Integrity

**Classification: REQUIRED**

A valid Person record shall contain at minimum:

    person_id
    gedcom_id
    sex
    publication_id

together with the Person name information required by the supported
GEDCOM import.

The database shall enforce:

    UNIQUE (gedcom_id)
    UNIQUE (publication_id)

and:

    CHECK (sex IN ('M', 'F'))

Genealogical date fields shall follow the integrity rules defined in
Chapter 3A.

Optional genealogical values shall remain `NULL` when genuinely
unavailable.

The database shall not create fictional placeholder values merely to
satisfy storage convenience.

The Person table shall not contain a per-row Import foreign key.

The current Import provides provenance for the current working genealogy
as a whole.

---

# Proposed `person` Table

The resulting Version 1 physical structure is conceptually:

    person
    ──────────────────────────────────────
    person_id                 INTEGER PK

    GEDCOM source identity
    ──────────────────────────────────────
    gedcom_id                 TEXT NOT NULL UNIQUE

    Person information
    ──────────────────────────────────────
    sex                       TEXT NOT NULL
    given_name                TEXT
    surname                   TEXT
    name_original             TEXT

    Birth
    ──────────────────────────────────────
    birth_date_qualifier      TEXT
    birth_calendar            TEXT
    birth_year                INTEGER
    birth_month               INTEGER
    birth_day                 INTEGER

    birth_end_calendar        TEXT
    birth_end_year            INTEGER
    birth_end_month           INTEGER
    birth_end_day             INTEGER

    birth_date_original       TEXT

    Death
    ──────────────────────────────────────
    death_date_qualifier      TEXT
    death_calendar            TEXT
    death_year                INTEGER
    death_month               INTEGER
    death_day                 INTEGER

    death_end_calendar        TEXT
    death_end_year            INTEGER
    death_end_month           INTEGER
    death_end_day             INTEGER

    death_date_original       TEXT

    Publication identity
    ──────────────────────────────────────
    publication_id            TEXT NOT NULL UNIQUE

The Person table shall not contain:

    gedcom_import_id
    birth_hijri_year
    birth_hijri_month
    birth_hijri_day
    death_hijri_year
    death_hijri_month
    death_hijri_day

The absence of separate `*_hijri_*` columns does not remove Hijri support.

Where the authoritative source date is Hijri, the ordinary structured
date components contain the Hijri values and the corresponding calendar
column identifies them as:

    HIJRI

Where the authoritative source date is Gregorian, the same structured
components contain Gregorian values and the calendar column identifies
them as:

    GREGORIAN

Alternate-calendar representations required for publication display are
derived by the application.

---

# Person Relationships

A Person participates in the current genealogy through relationships
rather than duplicated membership fields:

                       person
                      /      \
                     /        \
                    ▼          ▼
                family     family_child
               (spouse)       (child)
                    \          /
                     \        /
                      ▼      ▼
                       family

This permits one Person to participate naturally in multiple Family
structures.

The Person table shall not contain a single `family_id` merely to
represent Family membership.

---

# Person Information Displayed in Charts

The Person table contains the current working genealogical information
required to generate the approved Person Box.

For example:

    ┌──────────────────────────┐
    │ أحمد بن سالم التجريبي      │
    │ 1348 هـ – 1421 هـ       │
    │ 1929 – 2000             │
    │ P-00427                  │
    └──────────────────────────┘

The fact that both Hijri and Gregorian dates may appear in the generated
Person Box does not require both calendar representations to be stored.

The application may derive the alternate calendar representation from the
authoritative stored date where required by the publication rules.

The exact:

- font;
- language;
- date formatting;
- Hijri/Gregorian display;
- line arrangement;
- Person Box dimensions;
- border; and
- color

are Theme, Publication and generation concerns and shall not be encoded
into the Person record.

Generated chart position and repeated appearances shall likewise not
alter or duplicate the Person row.

---

## Design Principle

The Person table answers:

    "Who is this individual in the current working
     genealogy, what source information is required
     to represent them, and what is their current
     publication-facing identity?"

It does not answer:

    "Where does this Person appear?"
    "How many times does this Person appear?"
    "How should the Person Box look?"
    "Where should the Person Box be positioned?"
    "On which page should the Person appear?"

Those questions belong to genealogy traversal, automatic layout,
Publication, Theme and generation processing.

The authoritative genealogy remains in the GEDCOM source.

The Person row is the current working relational representation required
by Family Book and may be replaced when a new GEDCOM becomes the current
working genealogy.

---

# Chapter 3A – Genealogical Date Physical Design

## PS-109 Purpose

**Classification: PHYSICAL DESIGN**

The physical database shall preserve genealogical dates without:

- Inventing precision.
- Losing the original calendar.
- Confusing an imported date with a calculated date.
- Preventing the Family Book from displaying Gregorian and Hijri representations where available.

Version 1 requires this primarily for:

    Birth
    Death

---

## PS-110 Source Date Principle

**Classification: SYSTEM-FIXED**

A genealogical date stored in the current working genealogy shall preserve
the supported date representation imported from the authoritative GEDCOM
source.

For example, if the GEDCOM contains:

    12 MAR 1947

the stored source calendar is Gregorian.

If the GEDCOM contains a supported Hijri date, the stored source calendar
is Hijri.

The structured date fields in SQLite represent the supported source date
required by Family Book processing.

They do not make SQLite the authoritative genealogy source.

A calendar conversion produced by the Family Book application is derived
information.

The derived representation shall not replace or alter the stored source
representation merely because both calendars may be displayed in the
publication.

---

## PS-111 Original Date Preservation

**Classification: REQUIRED**

The original supported genealogical date representation shall be preserved.

For birth:

    birth_date_original

For death:

    death_date_original

Examples:

    12 MAR 1947
    1947
    MAR 1947

The original value permits the application to verify what was actually imported and prevents normalization from destroying source information.

---

## PS-112 Calendar Identity

**Classification: REQUIRED**

The application shall preserve the calendar to which the authoritative date belongs.

For birth:

    birth_calendar

For death:

    death_calendar

Version 1 shall support at minimum:

    GREGORIAN
    HIJRI

The database shall not infer the authoritative calendar merely from the existence of converted values.

---

## PS-113 Genealogical Date Expression

**Classification: REQUIRED**

A genealogical date shall be capable of representing both an exact/partial date and a qualified date expression.

Version 1 shall support at minimum:

    EXACT
    ABT
    BEF
    AFT
    BET

The meanings are:

    EXACT   Exact or unqualified date
    ABT     About / approximately
    BEF     Before
    AFT     After
    BET     Between two dates

The application shall preserve the meaning of the source date rather than reducing all dates to exact calendar values.

---

## PS-114 Date Qualifier

**Classification: REQUIRED**

Birth and death dates shall contain a qualifier identifying the nature of the date expression.

Columns:

    birth_date_qualifier
    death_date_qualifier

Permitted Version 1 values:

    EXACT
    ABT
    BEF
    AFT
    BET

An unqualified GEDCOM date shall be represented as:

    EXACT

---

## PS-115 Structured Primary Date

**Classification: REQUIRED**

The primary date value shall be represented using:

    calendar
    year
    month
    day

For birth:

    birth_calendar
    birth_year
    birth_month
    birth_day

For death:

    death_calendar
    death_year
    death_month
    death_day

The components represent the authoritative source calendar.

They do not automatically represent Gregorian values.

---

## PS-116 Partial Dates

**Classification: REQUIRED**

Date components shall be nullable so that source precision is preserved.

Examples:

    1947

shall be represented as:

    year  = 1947
    month = NULL
    day   = NULL

while:

    MAR 1947

shall be represented as:

    year  = 1947
    month = 3
    day   = NULL

and:

    12 MAR 1947

shall be represented as:

    year  = 1947
    month = 3
    day   = 12

Missing components shall not be invented.

---

## PS-117 Approximate Date

**Classification: REQUIRED**

A GEDCOM date such as:

    ABT 1947

shall preserve its approximate meaning.

Conceptually:

    birth_date_qualifier = ABT
    birth_calendar       = GREGORIAN
    birth_year           = 1947
    birth_month          = NULL
    birth_day            = NULL

The application shall not convert this to an exact birth date.

---

## PS-118 Before Date

**Classification: REQUIRED**

A GEDCOM date such as:

    BEF 1947

shall be represented conceptually as:

    birth_date_qualifier = BEF
    birth_calendar       = GREGORIAN
    birth_year           = 1947

The meaning remains:

    before 1947

and not:

    1947

---

## PS-119 After Date

**Classification: REQUIRED**

A GEDCOM date such as:

    AFT 1947

shall be represented conceptually as:

    birth_date_qualifier = AFT
    birth_calendar       = GREGORIAN
    birth_year           = 1947

The meaning remains:

    after 1947

---

## PS-120 Date Range

**Classification: REQUIRED**

A genealogical date range shall preserve both boundaries.

Example:

    BET 1940 AND 1945

The primary date components shall represent the first boundary.

Additional end-date components shall represent the second boundary.

For birth:

    birth_end_calendar
    birth_end_year
    birth_end_month
    birth_end_day

For death:

    death_end_calendar
    death_end_year
    death_end_month
    death_end_day

The end-date components shall normally be `NULL` unless the qualifier requires a range.

---

## PS-121 Range Integrity

**Classification: REQUIRED**

When:

    date_qualifier = BET

an end date shall be required.

For qualifiers:

    EXACT
    ABT
    BEF
    AFT

the end-date components shall normally remain `NULL`.

The application shall validate the logical relationship between the qualifier and the available date components.

---

## PS-122 Original Date Preservation

**Classification: REQUIRED**

The original supported GEDCOM date expression shall also be preserved.

Columns:

    birth_date_original
    death_date_original

Examples:

    12 MAR 1947
    ABT 1947
    BEF 1900
    AFT MAR 1920
    BET 1940 AND 1945

The original value provides source fidelity and permits verification of the structured interpretation.

---

## PS-123 Calendar Identity

**Classification: REQUIRED**

Each authoritative date boundary shall preserve its calendar.

Supported calendars shall include at minimum:

    GREGORIAN
    HIJRI

A calculated calendar conversion shall not change the authoritative calendar identity.

---

## PS-124 Derived Calendar Conversion

**Classification: DERIVED**

Conversion between Gregorian and Hijri calendars shall be derived by the application.

For example:

    Source:
        ABT 1929 Gregorian

may be displayed in the Family Book using an appropriate corresponding Hijri representation.

The calculated Hijri representation shall not become authoritative genealogy merely because it is displayed.

---

## PS-125 Qualified-Date Conversion

**Classification: REQUIRED**

Calendar conversion shall preserve the semantic qualification of the source date.

For example:

    ABT 1929

shall not become an exact Hijri date after conversion.

Likewise:

    BEF 1929

shall remain a "before" expression when displayed in another calendar.

The conversion process shall preserve uncertainty rather than creating false precision.

---

## PS-126 Range Conversion

**Classification: REQUIRED**

When a date range is converted between calendars, each boundary shall be converted independently while preserving the range relationship.

Conceptually:

    BET <date A> AND <date B>
              │             │
              ▼             ▼
         converted A   converted B

The result remains a range.

---

## PS-127 Date Precision

**Classification: DERIVED**

Date precision shall normally be determined from the available components.

Examples:

    year only
    month + year
    day + month + year

A separate precision column is not required for Version 1.

The qualifier describes uncertainty or range semantics and shall not be confused with precision.

For example:

    ABT 1947

has:

    qualifier = ABT
    precision = YEAR

These are two different properties.

---

## PS-128 No Invented Precision

**Classification: PROHIBITED**

The application shall never increase the precision of a genealogical date merely to facilitate storage or conversion.

Examples:

    1947

shall not become:

    1 JAN 1947

and:

    MAR 1947

shall not become:

    1 MAR 1947

Similarly:

    ABT 1947

shall not become an exact day, month, or year.

---

## PS-129 Date Validation

**Classification: REQUIRED**

The application shall validate:

- Calendar.
- Qualifier.
- Month range.
- Day validity where sufficient information exists.
- Range completeness.
- Range ordering where determinable.

SQLite `CHECK` constraints should enforce simple structural rules.

Calendar-specific validation may be performed by Python application logic.

---

## PS-130 Original Expression Is Ultimate Import Reference

**Classification: SOURCE FIDELITY**

The structured date fields exist to support application processing.

The `*_date_original` field preserves what the supported GEDCOM source actually contained.

If an import interpretation is later found to be incorrect, the original expression provides the information required to diagnose and correct that interpretation.

---

# Revised Physical Birth-Date Structure

    birth_date_qualifier
    birth_calendar
    birth_year
    birth_month
    birth_day

    birth_end_calendar
    birth_end_year
    birth_end_month
    birth_end_day

    birth_date_original

# Revised Physical Death-Date Structure

    death_date_qualifier
    death_calendar
    death_year
    death_month
    death_day

    death_end_calendar
    death_end_year
    death_end_month
    death_end_day

    death_date_original

# Chapter 4 – Family and Child Relationships

## PS-131 Purpose

**Classification: IMPORTED GENEALOGY**

The physical database shall contain the Family relationships imported from
the authoritative GEDCOM that are required to reconstruct the current
working genealogy for Family Book generation.

The relationship model shall support:

- a Family containing one or two spouses/parents;
- zero or more children;
- deterministic child order;
- a Person participating in multiple Families;
- remarriage and other repeated Family participation;
- the same Person being encountered through different genealogical paths;
  and
- Families with incomplete parent information where present in the GEDCOM.

The `family` and `family_child` tables form part of the replaceable current
working genealogy.

They provide the relational representation required by Family Book.

They shall not become an independent genealogy-maintenance source.

A successful complete GEDCOM replacement may replace all existing Family
and Family Child rows.

---

## PS-132 Family Table

**Classification: REQUIRED**

The physical table name shall be:

    family

Each row represents one supported Family relationship structure in the
current working genealogy.

A Family connects the applicable spouses/parents with its children.

It does not duplicate the Person information belonging to those
individuals.

The Family row forms part of the replaceable current working genealogy.

---

## PS-133 Family Primary Key

**Classification: REQUIRED**

Each Family shall have an internal SQLite primary key:

    family_id INTEGER PRIMARY KEY

`family_id` is the application's internal database identity for a Family
within the current working genealogy.

It shall be independent of:

- the GEDCOM Family identifier;
- Person identifiers;
- the Family publication-facing identifier; and
- generated chart or page identifiers.

It shall not be interpreted as identity that must survive complete GEDCOM
replacement.

A successful complete GEDCOM replacement may delete and recreate Family
rows and may therefore establish different `family_id` values.

No mapping between old and new `family_id` values is required by
Version 1.

---

## PS-134 GEDCOM Family Identifier

**Classification: REQUIRED FOR IMPORT TRACEABILITY**

Each Family shall retain its supported GEDCOM cross-reference identifier
from the current imported genealogy.

Column:

    gedcom_id TEXT NOT NULL

Example:

    @F27@

The GEDCOM Family identifier represents source identity within the current
GEDCOM genealogy.

It is distinct from:

    family_id

and from:

    publication_id

The GEDCOM identifier shall not be used as the SQLite primary key.

Its stability across separate GEDCOM exports or complete GEDCOM
replacements shall not be assumed.

Because the `family` table contains Families from only the current working
genealogy, the database shall enforce:

    UNIQUE (gedcom_id)

---

## PS-135 Family-to-Import Relationship

**Classification: NOT REQUIRED**

The `family` table shall not require a per-row foreign key such as:

    gedcom_import_id

The Version 1 database maintains one current working genealogy rather than
multiple historical genealogies simultaneously.

The current `import` record provides provenance for the current working
genealogy as a whole.

Therefore every current Family implicitly belongs to the genealogy
established by the current Import.

The earlier compound uniqueness rule:

    UNIQUE (gedcom_import_id, gedcom_id)

is not required.

The Family GEDCOM identifier is unique directly within the current
`family` table:

    UNIQUE (gedcom_id)

When a successful complete GEDCOM replacement occurs, the current Family
and Family Child rows are replaced together with the rest of the current
working genealogy.

------
## PS-135A Family Publication ID

**Classification: REQUIRED**

Each Family shall contain the publication-facing identifier required by
the approved Publication ID specification.

Column:

    publication_id TEXT NOT NULL

Example:

    F-000427

The Family Publication ID is distinct from:

    family_id
    gedcom_id

The Publication ID exists for stable publication-facing identification of
the Family while the current working genealogy remains in effect.

It shall not be derived from:

- the SQLite `family_id`;
- the GEDCOM `gedcom_id`;
- spouse identifiers;
- child identifiers;
- chart position;
- page position; or
- generation order.

The database shall enforce:

    UNIQUE (publication_id)

Changes to Publication configuration, Publication Content, Theme
configuration, Production Profile configuration, or ordinary regeneration
shall not change the Family Publication ID.

A complete successful GEDCOM replacement may establish new Family
Publication IDs for the newly imported current working genealogy.

Version 1 shall not require reconciliation between Family Publication IDs
belonging to the replaced genealogy and those assigned to the new current
working genealogy.

Because the `family` table contains only the current working genealogy,
no Import identifier or historical genealogy identifier is required as
part of the Publication ID uniqueness constraint.

A complete GEDCOM replacement may reuse a publication-facing Family
identifier that existed in the replaced genealogy.

Such reuse shall not imply persistent identity or reconciliation between
the old Family and the new Family.

------
## PS-136 Spouse References

**Classification: REQUIRED**

The `family` table shall contain two nullable Person references:

    spouse_1_id
    spouse_2_id

Each shall reference:

    person(person_id)

These fields represent the two spouse/parent positions belonging to the Family.

---

## PS-137 Spouse Position Is Structural

**Classification: SYSTEM-FIXED**

`spouse_1_id` and `spouse_2_id` are structural positions.

They shall not independently encode:

- Sex.
- Husband/wife terminology.
- Chart left/right position.
- Visual ordering.
- Marriage status.

The Person's sex is preserved in:

    person.sex

as part of the current working representation imported from the
authoritative GEDCOM source.

The chart-generation rules determine visual positioning.

---

## PS-138 Why Husband/Wife Columns Are Not Used

**Classification: DESIGN DECISION**

The physical schema shall not use columns named:

    husband_id
    wife_id

The database relationship does not need to encode gender through the foreign-key column name.

Using neutral spouse positions keeps:

    Person identity
    Person sex
    Family participation
    Chart presentation

as separate concerns.

---

## PS-139 Incomplete Family Parents

**Classification: REQUIRED**

A Family may contain only one known spouse/parent.

Therefore:

    spouse_1_id
    spouse_2_id

shall individually permit `NULL`.

Example:

    spouse_1_id = 217
    spouse_2_id = NULL

The database shall not create a fictional Person merely to fill the missing position.

---

## PS-140 Empty Family Prohibited

**Classification: REQUIRED**

A Family shall not exist without any meaningful family structure.

At least one spouse/parent or one child relationship shall exist for an authoritative Family.

Because this rule spans the `family` and `family_child` tables, it may be enforced primarily through application/import validation rather than a simple SQLite `CHECK` constraint.

---

## PS-141 Same Person Cannot Occupy Both Spouse Positions

**Classification: REQUIRED**

Where both spouse positions are populated:

    spouse_1_id != spouse_2_id

The same Person shall not occupy both spouse positions within one Family.

This rule should be protected through a database `CHECK` constraint.

---

## PS-142 Person May Participate in Multiple Families

**Classification: REQUIRED**

A Person may be a spouse/parent in more than one Family.

For example:

                Person A
                  /   \
                 /     \
                ▼       ▼
            Family 1  Family 2

This may represent remarriage or another valid family structure present in the genealogy.

No uniqueness constraint shall therefore prohibit a Person from appearing as a spouse in multiple Family records.

---

## PS-143 Person May Be Child and Parent

**Classification: REQUIRED**

A Person may simultaneously be:

- A child in one Family.
- A spouse/parent in another Family.

Conceptually:

    Family A
       │
       ▼
    Person X
       │
       ▼
    Family B
       │
       ▼
    Children

This relationship is fundamental to reconstructing successive generations.

---

## PS-144 No Family Relationship Stored on Person

**Classification: SYSTEM-FIXED**

The `person` table shall not contain columns such as:

    father_id
    mother_id
    parent_family_id
    spouse_id

Family relationships shall be represented through:

    family
    family_child

This prevents duplication and conflicting relationship information.

---

# Family Child Relationship

## PS-145 Family Child Table

**Classification: REQUIRED**

The physical table name shall be:

    family_child

Each row represents one supported relationship in the current working
genealogy:

    Family → Child Person

The relationship is imported from the authoritative GEDCOM source and
forms part of the replaceable current working genealogy.

---

## PS-146 Family Child Primary Key

**Classification: PHYSICAL DESIGN**

Each `family_child` row shall have an internal primary key:

    family_child_id INTEGER PRIMARY KEY

This provides stable identity for the relationship record.

---

## PS-147 Family Reference

**Classification: REQUIRED**

Column:

    family_id INTEGER NOT NULL

Reference:

    family(family_id)

Every child relationship shall belong to an existing Family.

---

## PS-148 Child Person Reference

**Classification: REQUIRED**

Column:

    child_person_id INTEGER NOT NULL

Reference:

    person(person_id)

Every child relationship shall reference an existing Person in the
current working genealogy.


---

## PS-149 Child Relationship Uniqueness

**Classification: REQUIRED**

The same Person shall not occur twice as a child of the same Family.

The database shall enforce:

    UNIQUE (family_id, child_person_id)

This prevents accidental duplicate child relationships.

---

## PS-150 Child Order

**Classification: REQUIRED**

The `family_child` table shall preserve deterministic sibling order.

Column:

    child_order INTEGER NOT NULL

The value shall be a positive integer.

Conceptually:

    1
    2
    3
    ...

This order provides stable ordering for chart generation and publication processing.

---

## PS-151 Child Order Uniqueness

**Classification: REQUIRED**

Within one Family, two children shall not occupy the same child-order position.

The database shall enforce:

    UNIQUE (family_id, child_order)

---

## PS-152 Child Order Meaning

**Classification: SYSTEM-FIXED**

`child_order` represents the deterministic sibling ordering preserved for
Family Book processing.

Where the authoritative GEDCOM source provides reliable sibling order,
the import process shall preserve that order.

The database shall not infer birth order solely from birth dates unless
the approved import rules explicitly require such inference.

---

## PS-153 Child Order Is Not Publication Coordinate

**Classification: SYSTEM-FIXED**

`child_order` is genealogical/structural ordering.

It is not:

- An X coordinate.
- A page position.
- A Person Box position.
- A guarantee of left-to-right rendering.

The chart-layout engine determines physical placement according to the applicable layout and RTL rules.

---

# Relationship Integrity

## PS-154 Parent Cannot Also Be Child of Same Family

**Classification: REQUIRED**

A Person referenced as:

    spouse_1_id

or:

    spouse_2_id

shall not simultaneously be recorded as a child of that same Family.

Such a relationship would be structurally invalid.

Because this rule spans two tables, it shall normally be enforced through application/import validation.

---

## PS-155 Multiple Parent Families

**Classification: CONTROLLED**

The database structure shall technically permit a Person to appear as a child in more than one Family where the imported genealogy legitimately requires this structure.

The application shall not automatically reject such data merely because a simpler genealogy normally associates a child with one biological parent Family.

The meaning and chart treatment shall follow the approved genealogy/import rules.

---

## PS-156 No Biological/Adoptive Relationship Expansion

**Classification: VERSION 1 BOUNDARY**

Version 1 shall not introduce a general relationship-type system merely to distinguish categories such as:

- Biological.
- Adoptive.
- Foster.
- Step.
- Guardian.

unless such distinction is explicitly required by the approved Family Book specifications.

The database shall preserve only the relationship distinctions needed to reconstruct the defined Family Book charts.

---

## PS-157 No Marriage Record Required

**Classification: VERSION 1 BOUNDARY**

A Family shall not require a separate marriage entity.

Version 1 therefore does not require:

    marriage
    marriage_event
    marriage_status

merely to connect two spouses/parents.

The Family entity itself provides the structural relationship required for chart generation.

---

## PS-158 No Marriage Date Required

**Classification: VERSION 1 BOUNDARY**

Marriage date shall not be stored unless an approved Family Book requirement explicitly requires it.

The defined Person Box and chart information does not require marriage date for Version 1.

---

## PS-159 No Divorce Information Required

**Classification: VERSION 1 BOUNDARY**

General divorce or marital-status information shall not be stored unless an approved Family Book requirement explicitly requires it.

The database exists to reconstruct the family structure required for the book, not to preserve every genealogical event.

---

# Repeated and Complex Genealogy

## PS-160 Repeated Individuals

**Classification: REQUIRED**

Complex genealogy may cause the same Person to be encountered through more than one genealogical path.

The database shall continue to represent that individual using one:

    person

record.

The chart-generation engine may create multiple appearances of that Person where required.

---

## PS-161 Repeated Family Participation

**Classification: REQUIRED**

The same Family may contribute to more than one generated chart or chart
branch.

This shall not create duplicate Family records.

Chart participation is derived from the current working genealogy.

---

## PS-162 Genealogical Cycles

**Classification: REQUIRED TO HANDLE SAFELY**

The database structure shall not rely on the assumption that genealogy
traversal can recurse indefinitely without encountering a previously
visited Person or Family.

The chart-generation engine shall maintain appropriate visited/path
information to prevent infinite traversal.

Such traversal state is derived processing state and shall not be stored
as part of the current working genealogy.

---

## PS-163 Database Does Not Resolve Chart Repetition

**Classification: SYSTEM-FIXED**

The physical database is responsible for preserving relationships.

It is not responsible for deciding:

- Where a repeated Person appears.
- Whether a repeated branch is expanded.
- How cross-references are shown.
- Which chart contains a repeated appearance.

Those decisions belong to the Chart Generation and Automatic Layout Specification.

---

# Referential Actions

## PS-164 Family Deletion Referential Behaviour

**Classification: PHYSICAL DESIGN**

Version 1 does not require an application feature for individually deleting
a Family.

The database shall nevertheless define safe referential behaviour if a
Family row is deleted as part of an approved database operation.

In such a case, its dependent `family_child` relationship rows shall be
deleted with it.

Therefore:

    family_child.family_id
        REFERENCES family(family_id)
        ON DELETE CASCADE

is appropriate.

Deleting a Family row removes its dependent Family Child relationship
structure.

It does not delete any Person rows.

This referential action defines database integrity behaviour and shall not
by itself be interpreted as requiring a user-facing or application-level
Family deletion function.

---

## PS-165 Person Deletion as Spouse


**Classification: GENEALOGY SAFETY**

Version 1 does not require an application feature for individually deleting
a Person. The following rule defines database referential safety if deletion
of a Person row is attempted as part of an approved database operation.


A Person referenced as a spouse by an existing Family shall not be silently deleted.

The Version 1 behaviour shall be:

    ON DELETE RESTRICT

for spouse references.

The Family relationship must first be deliberately resolved.

---

## PS-166 Person Deletion as Child

**Classification: GENEALOGY SAFETY**

A Person referenced by an existing `family_child` relationship shall not be silently deleted.

The Version 1 behaviour shall be:

    ON DELETE RESTRICT

The child relationship must first be deliberately resolved.

---

## PS-167 No Person Cascade Deletion

**Classification: SYSTEM-FIXED**

Deleting a Person shall never automatically cascade into deletion of:

- Families.
- Other Persons.
- Descendants.
- Ancestors.

Genealogy deletion shall be deliberate.

---

# Proposed `family` Table

The resulting Version 1 physical structure is conceptually:

    family
    ──────────────────────────────────────
    family_id              INTEGER PK

    GEDCOM source identity
    ──────────────────────────────────────
    gedcom_id              TEXT NOT NULL UNIQUE

    Relationships
    ──────────────────────────────────────
    spouse_1_id            INTEGER FK
    spouse_2_id            INTEGER FK

    Publication identity
    ──────────────────────────────────────
    publication_id         TEXT NOT NULL UNIQUE

Foreign keys:

    spouse_1_id
        REFERENCES person(person_id)
        ON DELETE RESTRICT

    spouse_2_id
        REFERENCES person(person_id)
        ON DELETE RESTRICT

Both spouse references are nullable because a supported Family may contain
only one known spouse/parent.

Where both spouse references are populated, the database shall enforce:

    CHECK (
        spouse_1_id IS NULL
        OR spouse_2_id IS NULL
        OR spouse_1_id <> spouse_2_id
    )

The database shall also enforce:

    UNIQUE (gedcom_id)

and:

    UNIQUE (publication_id)

The `family` table shall not contain:

    gedcom_import_id

because the current Import provides provenance for the current working
genealogy as a whole.

The Family row therefore maintains three distinct forms of identity:

    family_id
        → internal SQLite identity

    gedcom_id
        → source identity within the current GEDCOM

    publication_id
        → publication-facing Family identity

None of these identifiers shall be derived automatically from another.

A complete successful GEDCOM replacement may recreate all three forms of
Family identity according to the applicable import and Publication ID
rules.

---

# Proposed `family_child` Table

The resulting Version 1 physical structure is conceptually:

    family_child
    ──────────────────────────────────────
    family_child_id        INTEGER PK
    family_id              INTEGER NOT NULL FK
    child_person_id        INTEGER NOT NULL FK
    child_order            INTEGER NOT NULL

Foreign keys:

    family_id
        REFERENCES family(family_id)
        ON DELETE CASCADE

    child_person_id
        REFERENCES person(person_id)
        ON DELETE RESTRICT

Constraints:

    CHECK (
        child_order > 0
    )

    UNIQUE (
        family_id,
        child_person_id
    )

    UNIQUE (
        family_id,
        child_order
    )

The `family_child` table contains relationship information only.

It shall not duplicate:

- Person names;
- Person sex;
- Person dates;
- Person Publication IDs;
- Family Publication IDs; or
- generated chart-placement information.

The `family_id` foreign key identifies the Family.

The `child_person_id` foreign key identifies the Person occupying the
child relationship.

`child_order` preserves deterministic sibling ordering for Family Book
processing.

---

# Core Genealogy Model

The Version 1 current working genealogy is physically represented by:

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

The relationship structure is imported from the authoritative GEDCOM
source and represented relationally in SQLite for Family Book processing.

A child Person may later participate as a spouse/parent in another Family:

        family A
            │
            ▼
         Person X
            │
            ▼
        family B
            │
       ┌────┼────┐
       ▼    ▼    ▼
       P    P    P

This repeated chaining allows the application to reconstruct successive
generations from the current working genealogy.

A Person may participate in multiple Families without duplication of the
Person row.

A Family may contain multiple children without repeating child columns.

Repeated chart appearances do not create additional Person, Family or
Family Child records.

The database preserves the relationship structure required for genealogy
traversal.

The chart-generation and automatic-layout processes determine how that
structure appears in the generated publication.

---

# Example – Remarriage

One Person may participate in more than one Family:

                   Person A
                    /     \
                   /       \
                  ▼         ▼
              Family 1   Family 2
                 │          │
              children   children

The database requires:

    one Person A
    two Family records
    appropriate family_child records

It does not require duplicate copies of Person A.

---

# Example – Missing Parent

The genealogy may contain:

                 Unknown
                    │
                    │
              ┌─────┴─────┐
              │  Family   │
              └─────┬─────┘
                    │
             known parent
                    │
               children

Physically:

    spouse_1_id = <known person>
    spouse_2_id = NULL

No artificial "Unknown Person" record is required.

---

## Design Principle

The database records:

    Who belongs to which Family?

The chart-generation engine determines:

    How should that Family be drawn?

The database therefore preserves genealogy structure without storing publication geometry.

---

# Chapter 5 – GEDCOM Source and Genealogy Replacement

## PS-168 Purpose

**Classification: SYSTEM-FIXED**

The Family Book application shall use a GEDCOM file as the authoritative
source of genealogy information.

SQLite shall contain the current working relational representation of the
supported genealogy required for Family Book processing.

The application shall maintain one current working genealogy.

When an updated or different GEDCOM is supplied, Family Book shall replace
the current working genealogy as a complete unit.

The application shall not synchronize, merge, or reconcile genealogy
between successive GEDCOM files.

Persistent Family Book information that is independent of the replaceable
genealogy shall remain in the Family Book database.

---

## PS-169 One Current GEDCOM Genealogy

**Classification: SYSTEM-FIXED**

The Family Book database shall contain genealogy derived from one current
GEDCOM source.

The current working genealogy consists of:

    person
    family
    family_child

Its current source provenance is represented by:

    import

The database shall not combine Person, Family or Family Child records from
multiple GEDCOM versions into one current working genealogy.

Conceptually:

    current Import
          │
          ▼
    current GEDCOM
          │
          ▼
    ┌─────────────────────┐
    │ Working Genealogy   │
    │                     │
    │ person              │
    │ family              │
    │ family_child        │
    └─────────────────────┘

---

## PS-170 Genealogy Replacement Principle

**Classification: SYSTEM-FIXED**

When a different or updated GEDCOM is to become the current genealogy,
Family Book shall perform a complete genealogy replacement.

The application shall not attempt to:

- update existing Person rows individually;
- match old Persons to new Persons;
- merge old and new Family records;
- reconcile changed GEDCOM identifiers;
- preserve old SQLite Person or Family identifiers;
- preserve old Family Child relationship identifiers;
- maintain genealogy change history between GEDCOM versions; or
- combine portions of the old and new genealogy.

Conceptually:

    Existing Family Book Database
                 │
                 ├── persistent Family Book data
                 │         remains
                 │
                 └── current genealogy
                           │
                           │ replaced
                           ▼
                     Updated GEDCOM
                           │
                           ▼
                    new current
                 working genealogy

The Family Book database itself does not need to be discarded merely
because its genealogy is replaced.

---

## PS-171 No GEDCOM Merge Engine

**Classification: PROHIBITED**

Version 1 shall not implement a GEDCOM synchronization or merge engine.

Family Book shall not attempt to determine genealogy changes such as:

    Person added
    Person deleted
    Person renamed
    Family changed
    Relationship changed
    GEDCOM ID changed

by comparing an old GEDCOM with a new GEDCOM.

The incoming GEDCOM is interpreted as a complete authoritative genealogy
source for the replacement operation.

---

## PS-172 No Cross-Import Identity Requirement

**Classification: SYSTEM-FIXED**

Family Book shall not require Person or Family identity to survive a
complete GEDCOM replacement.

For example:

    old GEDCOM: @I127@
    new GEDCOM: @I163@

Family Book shall not attempt to determine whether these identifiers
represent the same Person.

Likewise, identical GEDCOM identifiers appearing in two different GEDCOM
files shall not by themselves establish persistent identity across the
replacement boundary.

The new current working genealogy shall be interpreted from the incoming
authoritative GEDCOM source without cross-import reconciliation.

---

## PS-173 SQLite Genealogy IDs Are Current-Genealogy Local

**Classification: SYSTEM-FIXED**

Internal identifiers such as:

    person_id
    family_id
    family_child_id

provide relational identity within the current working genealogy.

They are not permanent genealogy identifiers.

A successful complete GEDCOM replacement may delete and recreate the
corresponding rows and may therefore establish different internal
identifiers.

Version 1 shall not require mapping between internal identifiers belonging
to the replaced genealogy and those belonging to the new current working
genealogy.

---

## PS-174 Publication-Facing IDs Across Replacement

**Classification: SYSTEM-FIXED**

Person and Family publication-facing identifiers belong to the lifecycle
of the current working genealogy.

While that genealogy remains in effect, publication-facing identifiers
shall remain stable across:

- repeated generation;
- Publication configuration changes;
- Publication Content changes;
- Theme configuration changes;
- Production Profile configuration changes; and
- other ordinary Family Book processing.

A complete successful GEDCOM replacement may establish new Person and
Family publication-facing identifiers.

Version 1 shall not require cross-import reconciliation of publication-
facing identity.

Therefore publication-facing identity is:

    stable within current genealogy lifecycle

but not necessarily:

    stable across complete genealogy replacement

---

## PS-175 Validate Before Replacement

**Classification: REQUIRED**

An existing valid current working genealogy shall not be destroyed merely
because the user selects a new GEDCOM file.

The incoming GEDCOM shall first undergo sufficient parsing and validation
to determine whether it can establish a valid replacement genealogy.

Conceptually:

    Select new GEDCOM
            │
            ▼
      Parse / Validate
          /     \
       FAIL     PASS
        │         │
        ▼         ▼
     Report     Prepare
      error    replacement
        │
        ▼
    Existing
    genealogy
    untouched

A failed initial validation shall leave the current working genealogy and
its current Import provenance unchanged.

Persistent Family Book configuration shall likewise remain unchanged.

---

## PS-176 Replacement Preparation

**Classification: REQUIRED**

A GEDCOM that passes initial parsing and validation shall be prepared as a
complete candidate replacement before it becomes the current working
genealogy.

Preparation shall include, as applicable:

- constructing candidate Person records;
- constructing candidate Family records;
- constructing candidate Family Child relationships;
- resolving Person and Family references;
- assigning required publication-facing identifiers;
- preserving supported GEDCOM source identifiers;
- preserving supported genealogical dates and source fidelity;
- establishing deterministic child order;
- collecting Import provenance; and
- validating the resulting relationship structure.

The candidate genealogy shall not become partially visible as the current
working genealogy during preparation.

---

## PS-177 Atomic Genealogy Replacement

**Classification: REQUIRED**

Installation of a prepared replacement genealogy shall be atomic.

The replacement operation shall ensure that the database contains either:

1. the previously valid current working genealogy; or
2. the completely installed new current working genealogy.

It shall never expose a mixture of both.

Conceptually:

    Prepared replacement
            │
            ▼
       BEGIN ATOMIC
        REPLACEMENT
            │
            ├── replace Import provenance
            ├── replace Person rows
            ├── replace Family rows
            ├── replace Family Child rows
            └── verify required integrity
                     │
                ┌────┴────┐
              FAIL       PASS
                │           │
                ▼           ▼
             ROLLBACK     COMMIT
                │           │
                ▼           ▼
             previous     new current
             genealogy     genealogy
             remains       active

SQLite transactions or an equivalent safe mechanism shall be used to
provide the required atomicity.

---

## PS-178 Genealogy Replacement Boundary

**Classification: SYSTEM-FIXED**

The genealogy replacement boundary consists of:

    import
    person
    family
    family_child

These tables represent the current source provenance and current working
genealogy.

A successful complete GEDCOM replacement may replace their entire
contents.

The following persistent Family Book configuration lies outside the
genealogy replacement boundary:

    publication
    publication_content
    theme_property
    production_profile
    production_profile_value

The following retained production-output evidence also lies outside the
automatic genealogy replacement boundary:

    production_artifact
    production_evaluation
    production_finding
    production_preflight_run
    production_authorization
    production_artifact_event

All six Production Output tables remain retained. Internal findings belong
to their evaluations; external preflight reports remain distinct.

A GEDCOM replacement shall not delete or recreate these persistent
Family Book configuration or retained production-output records merely
because the current genealogy changes.

---

## PS-179 Import Table

**Classification: REQUIRED**

The physical table name shall be:

    import

The `import` table stores provenance for the GEDCOM source that established
the current working genealogy.

It does not represent a general history of every attempted or previous
GEDCOM import.

Version 1 maintains one current Import provenance record corresponding to
the current working genealogy.

The application shall enforce this one-current-Import-provenance rule.

The database shall contain only the Import provenance corresponding to the
current successful working genealogy.

---

## PS-180 Import Primary Key

**Classification: PHYSICAL DESIGN**

The `import` table shall contain:

    import_id INTEGER PRIMARY KEY

`import_id` is an internal identifier for the current Import provenance
record.

Person and Family rows shall not require an `import_id` foreign key because
only one current genealogy exists in Version 1.

The Import relationship to the current genealogy is therefore contextual
at the database level rather than repeated on every Person and Family row.

---

## PS-181 Original Filename

**Classification: REQUIRED**

Column:

    original_filename TEXT NOT NULL

Example:

    family-2026.ged

The filename provides human-readable source traceability.

It shall not be used as Person, Family or genealogy identity.

---

## PS-182 Source Hash

**Classification: REQUIRED**

Column:

    source_hash TEXT NOT NULL

The application shall calculate a cryptographic hash of the GEDCOM source
file.

The hash identifies the exact file content used to establish the current
working genealogy.

Two files with different filenames but identical contents will therefore
have the same source hash.

The source hash is provenance information.

It shall not be interpreted as persistent Person or Family identity.

---

## PS-183 GEDCOM Version

**Classification: TRACEABILITY**

Where available from the GEDCOM header:

    gedcom_version TEXT

shall preserve the declared GEDCOM version.

This information may be used for:

- validation;
- diagnostics;
- compatibility checks; and
- import traceability.

---

## PS-184 Character Encoding

**Classification: TRACEABILITY**

Where available or reliably detected:

    character_encoding TEXT

shall preserve source encoding information relevant to import processing.

Imported Family Book text shall use the application's Unicode
representation.

The source encoding metadata exists for provenance and diagnostics and
shall not determine the application's internal text representation.

---

## PS-185 Source Application

**Classification: OPTIONAL TRACEABILITY**

Where reliably available from the GEDCOM header:

    source_application TEXT

may preserve the identity of the genealogy application that produced the
GEDCOM.

This information is diagnostic and provenance information only.

---

## PS-186 Import Timestamp

**Classification: REQUIRED**

Column:

    imported_at TEXT NOT NULL

shall record when the GEDCOM successfully became the source of the current
working genealogy.

A consistent machine-readable timestamp representation shall be used.

An attempted import that fails and never becomes the current genealogy
shall not replace the successful current Import timestamp.

---

## PS-187 Import Statistics

**Classification: TRACEABILITY**

The `import` table may retain compact statistics describing the successful
current import where useful for validation and diagnostics.

Examples may include:

    person_count
    family_count
    family_child_count

Such values are provenance and verification information.

They shall not replace the actual relational data in:

    person
    family
    family_child

The final set of retained statistics shall remain limited to values that
provide a justified operational or diagnostic purpose.

---

## PS-188 Original GEDCOM Retention

**Classification: FILE MANAGEMENT**

The complete GEDCOM source shall remain external to SQLite.

The `.ged` file shall not be stored as a database BLOB or duplicated as a
large database text field merely for archival convenience.

The application may retain a controlled external copy of the GEDCOM where
required by the approved file-management workflow.

SQLite shall retain the justified Import provenance rather than duplicate
the complete source file.

---

## PS-189 GEDCOM Record Identifiers

**Classification: REQUIRED FOR CURRENT GENEALOGY**

GEDCOM cross-reference identifiers such as:

    @I37@
    @F12@

shall be preserved with the corresponding current Person and Family rows
where required for:

- source traceability;
- relationship resolution;
- diagnostics; and
- supported genealogy processing.

They are meaningful within the current GEDCOM source.

They are not required to remain stable across a complete GEDCOM
replacement.

---

## PS-190 No Import History

**Classification: NOT REQUIRED**

Version 1 shall not maintain a historical genealogy archive inside the
Family Book database.

The database shall not retain previous:

- Import provenance records merely as import history;
- Person populations;
- Family populations;
- Family Child relationship populations;
- GEDCOM versions; or
- import-to-import genealogy change history.

When a new GEDCOM successfully replaces the current genealogy, the old
working genealogy ceases to be current database state.

This does not require deletion of unrelated persistent Family Book
configuration or deliberately retained Production Artifact evidence.

---

## PS-191 No Genealogy Editing

**Classification: SYSTEM-FIXED**

Family Book shall not provide general-purpose maintenance of imported
genealogy.

Changes to genealogy information such as:

- Person identity;
- names;
- sex;
- birth or death information;
- Family relationships; and
- parent-child relationships

shall normally be made in the authoritative genealogy system.

The corrected or updated genealogy shall then be exported as a new GEDCOM
and supplied to Family Book through the replacement workflow.

Conceptually:

    genealogy incorrect
           │
           ▼
    correct genealogy
    in source system
           │
           ▼
      export GEDCOM
           │
           ▼
    replace current
    working genealogy
           │
           ▼
      generate again

Family Book-specific persistent configuration remains separate from
genealogy maintenance.

---

## PS-191A Unsupported GEDCOM Information

**Classification: SYSTEM-FIXED**

Information present in GEDCOM but outside the approved Family Book import
requirements shall not automatically be persisted.

The importer may report unsupported or ignored information where useful.

SQLite shall contain only the supported working genealogy required by the
approved Family Book design.

The existence of additional information in GEDCOM shall not by itself
justify additional database tables or columns.

---

## PS-191B Import Validation

**Classification: REQUIRED**

Before a replacement genealogy is committed, the application shall
validate at minimum:

- supported GEDCOM structure;
- required Person information;
- required sex information;
- Person cross-reference integrity;
- Family cross-reference integrity;
- spouse/parent references;
- child references;
- duplicate supported GEDCOM identifiers;
- Family Child uniqueness;
- deterministic child order;
- required publication-facing identity;
- genealogical date representation;
- required relationship consistency; and
- database referential integrity.

Additional validation shall follow the approved GEDCOM Import
Specification.

Validation failure shall prevent the candidate genealogy from becoming
the current working genealogy.

---

# Proposed `import` Table

The resulting Version 1 physical structure is conceptually:

    import
    ──────────────────────────────────────

    import_id
        INTEGER PRIMARY KEY

    Source provenance
    ──────────────────────────────────────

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

    Optional validated statistics
    ──────────────────────────────────────

    person_count
        INTEGER

    family_count
        INTEGER

    family_child_count
        INTEGER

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

The database shall contain only the current successful Import provenance
required for the current working genealogy.

The `import` table is not an import-history table.

The optional count fields may remain `NULL` where the applicable validated
statistic is not stored.

Where populated, each count shall be non-negative.

The exact timestamp format and source-hash algorithm shall be defined by
the implementation or applicable supporting specification.

---

# Current Source Relationship

The physical model is:

                      import
                        │
                        │ provenance
                        ▼
              ┌───────────────────────┐
              │ Current Working       │
              │ Genealogy             │
              │                       │
              │ person                │
              │ family                │
              │ family_child          │
              └───────────┬───────────┘
                          │
                          │ used with
                          ▼
              Persistent Family Book
                    Configuration
                          │
                          ▼
                 Generation / Layout
                          │
                          ▼
                  HTML + CSS + SVG
                          │
                          ▼
                        Prince
                          │
                          ▼
                      PDF Output

The relationship from `import` to the working genealogy is conceptual
provenance.

It does not require an `import_id` foreign key on every Person, Family or
Family Child row because only one current genealogy exists.

---

# Persistent Family Book Data During Replacement

GEDCOM replacement affects the current genealogy but not unrelated
persistent Family Book configuration.

Conceptually:

   FAMILY BOOK DATABASE
─────────────────────────────────────────────────────

REPLACEABLE                  PERSISTENT
───────────                  ──────────

import                       publication
person                       publication_content
family                       theme_property
family_child                 production_profile
                             production_profile_value
                             production_artifact*
                             production_evaluation*
                             production_finding*
                             production_preflight_run*
                             production_authorization*
                             production_artifact_event*

* Production Artifact represents deliberately retained
  controlled-output evidence and is not automatically
  removed by genealogy replacement.

* Production Output evidence includes internal evaluation and findings,
  external preflight runs, human authorizations, and lifecycle events;
  all are retained independently of GEDCOM replacement.

When a new GEDCOM is successfully installed:

    REPLACEABLE
        → replaced atomically

    PERSISTENT
        → retained

This boundary prevents genealogy replacement from destroying authored
publication content or reusable Family Book configuration.

---

# GEDCOM Replacement Workflow

When an updated genealogy is required:

    Genealogy Application
             │
             ▼
       Updated GEDCOM
             │
             ▼
      Parse + Validate
             │
        ┌────┴────┐
        │         │
      Invalid    Valid
        │         │
        ▼         ▼
      Reject     Prepare
               Candidate
               Genealogy
                   │
                   ▼
              Validate
               Candidate
                   │
              ┌────┴────┐
              │         │
            Invalid    Valid
              │         │
              ▼         ▼
            Reject    Begin
                     Atomic
                   Replacement
                        │
             ┌──────────┼──────────┐
             │          │          │
             ▼          ▼          ▼
          Import      Person     Family
                                   │
                                   ▼
                              Family Child
                                   │
                                   ▼
                            Final Integrity
                                Validation
                                   │
                              ┌────┴────┐
                              │         │
                            Fail      Success
                              │         │
                              ▼         ▼
                          Rollback     Commit
                              │         │
                              ▼         ▼
                           Previous    New
                           Genealogy  Genealogy
                           Remains    Becomes
                           Current    Current

There is deliberately no:

    old genealogy
          +
    new genealogy
          │
          ▼
        MERGE

Persistent Family Book configuration remains outside this replacement
operation.

---

## Design Principle

The GEDCOM is the authoritative genealogy source.

SQLite contains the current working relational representation required to
make the Family Book.

A new GEDCOM means a new current working genealogy, not necessarily a new
Family Book database.

The genealogy side of the database is replaceable.

The Family Book-specific configuration side is persistent.

Family Book shall not synchronize, merge or independently maintain
genealogy.

The intended workflow is therefore:

    authoritative genealogy
             │
             ▼
           GEDCOM
             │
             ▼
    current working genealogy
             +
    persistent Family Book configuration
             │
             ▼
          generate
             │
             ▼
    press-ready publication

When genealogy changes:

    correct source
         ↓
    export GEDCOM
         ↓
    replace genealogy
         ↓
    generate again

This keeps genealogy maintenance, Family Book configuration and generated
publication output as separate responsibilities.

---

# Chapter 6 – Publication Table

## PS-192 Purpose

**Classification: FAMILY BOOK PERSISTENT DATA**

The `publication` table shall represent the persistent Family Book
publication being produced from the current working genealogy.

The Publication is the persistent root of Family Book-specific
configuration.

It exists independently of the replaceable genealogy.

Conceptually:

    Authoritative GEDCOM
            │
            ▼
      Working Genealogy
            │
            │
            ├───────────────────────┐
            │                       │
            ▼                       ▼
       Publication            Family Book
       Configuration          Content / Rules
            │                       │
            └───────────┬───────────┘
                        ▼
                  Generation
                        │
                        ▼
                 Press-Ready PDF

Publication information belongs to the Family Book application.

It does not modify or become part of the authoritative GEDCOM genealogy.

A complete GEDCOM replacement shall not automatically replace the
Publication.

---

## PS-193 Publication Table

**Classification: REQUIRED**

The physical table name shall be:

    publication

For Version 1, one Family Book database shall represent one Family Book
publication.

The database shall therefore contain one Publication.

The design shall not introduce multi-publication management unless a
future approved requirement establishes a need for it.

---

## PS-194 Publication Primary Key

**Classification: REQUIRED**

The Publication shall have an internal SQLite primary key:

    publication_id INTEGER PRIMARY KEY

This identifier provides relational identity for the persistent
Publication within the Family Book database.

It shall not be confused with:

- `person.publication_id`; or
- `family.publication_id`.

Those identifiers are publication-facing genealogy identifiers.

`publication.publication_id` is the database primary key of the
Publication entity.

Because the Publication survives complete GEDCOM replacement, its
`publication_id` may remain unchanged while the current working genealogy
is replaced.

---

## PS-195 Publication as Persistent Root

**Classification: SYSTEM-FIXED**

The Publication shall remain persistent across ordinary Family Book
operations, including:

- GEDCOM replacement;
- publication regeneration;
- Theme changes;
- Production Profile changes;
- Publication Content changes;
- preview generation; and
- final PDF generation.

A new GEDCOM shall not by itself create a new Publication.

The Publication represents the Family Book project being produced.

The genealogy used by that Publication may be replaced independently.

Conceptually:

    Publication
        │
        │ persists
        │
        ├──────── GEDCOM A
        │             │
        │             ▼
        │        Genealogy A
        │
        │          replaced
        │
        └──────── GEDCOM B
                      │
                      ▼
                 Genealogy B

The Publication remains the same persistent Family Book entity.

---

## PS-196 Publication Content Separation

**Classification: SYSTEM-FIXED**

Authored textual or structural publication material shall not be stored
directly in the `publication` table merely because it belongs to the
Family Book.

Such material belongs to:

    publication_content

Examples include:

- title;
- subtitle;
- introduction;
- acknowledgements;
- dedication;
- explanatory text.

The exact supported Version 1 Publication Content inventory is defined by
PS-220E and enforced by the applicable physical database constraints.

Additional Publication Content categories shall require an approved
Family Book specification change.

The Publication table identifies and configures the Family Book.

The Publication Content table stores the authored content belonging to
that Publication.

---

## PS-197 Publication Title

**Classification: PUBLICATION CONTENT**

The principal Family Book title shall not be stored as a dedicated:

    publication.title

column.

The title is authored publication content and shall be represented through
the approved `publication_content` model.

Example content:

    كتاب العائلة

The visual presentation of the title shall be controlled by Theme and
publication-generation rules.

The title content itself shall remain separate from its visual
presentation.

---

## PS-198 Publication Subtitle

**Classification: PUBLICATION CONTENT**

A Publication subtitle, where required, shall be represented through:

    publication_content

rather than a dedicated:

    publication.subtitle

column.

Where no subtitle exists, no fictional placeholder content shall be
created merely to satisfy database structure.

---

## PS-199 Publication Language

**Classification: SYSTEM-FIXED**

Family Book Version 1 shall produce publications solely in:

    Arabic

Arabic is a fixed characteristic of the application.

It shall not be stored as a configurable Publication property.

The application shall not provide a publication-language selection option.

Support for publication languages other than Arabic is outside Version 1
scope.

---

## PS-200 Reading Direction

**Classification: SYSTEM-FIXED**

Family Book Version 1 shall use:

    Right-to-Left (RTL)

reading direction.

RTL is a fixed system characteristic resulting from the Arabic-only
publication requirement.

Reading direction shall not be stored in the `publication` table and shall
not be exposed as configurable Publication data.

RTL requirements shall be applied consistently where relevant to:

- book structure;
- page progression;
- Person information;
- Family charts;
- index presentation;
- headers and footers;
- HTML generation;
- CSS;
- SVG text and layout;
- browser preview; and
- final PDF generation.

Individual technical elements may internally require different directional
treatment where necessary for correct rendering.

Such technical treatment shall not alter the Arabic RTL publication model.

---

## PS-201 Theme Relationship

**Classification: SYSTEM-FIXED**

The Publication shall use the current Family Book Theme configuration.

Version 1 shall not require:

    theme_id

in the `publication` table.

The Theme is represented by the controlled current set of:

    theme_property

records.

The Publication therefore does not select a Theme entity through a foreign
key.

Conceptually:

    publication
         │
         │ uses
         ▼
    current Theme configuration
         │
         ▼
    theme_property

The exact Theme property model is defined in the Theme physical-design
chapter.

---

## PS-202 Production Profile Selection

**Classification: REQUIRED**

The Publication shall reference the Production Profile selected for final
production output.

Column:

    production_profile_id INTEGER NOT NULL

Reference:

    production_profile(production_profile_id)

The Production Profile determines the approved technical production
requirements.

The Publication shall reference the Production Profile rather than
duplicate its technical properties.

## PS-202A Publication Production Profile Foreign-Key Behaviour

**Classification: PHYSICAL DESIGN**

The foreign-key relationship:

    publication.production_profile_id
        → production_profile.production_profile_id

shall use:

    ON DELETE RESTRICT

A Production Profile currently selected by a Publication shall not be
deleted while that reference exists.

The application shall require the Publication to be deliberately reassigned
to another valid Production Profile before deletion of the referenced
Production Profile is permitted.

Deletion of a Production Profile shall not cascade into deletion of the
Publication.

---

## PS-203 Separation of Publication Concerns

**Classification: SYSTEM-FIXED**

Publication identity/configuration, authored content, visual configuration
and technical production configuration shall remain separate concepts.

Conceptually:

                       publication
                      /     |      \
                     /      |       \
                    ▼       ▼        ▼
          publication_   theme_   production_
            content     property    profile
                                     │
                                     ▼
                            production_profile_
                                  value

The Publication answers:

    "Which Family Book publication are we producing?"

Publication Content answers:

    "What authored publication material belongs in the book?"

Theme Property answers:

    "How should the book look?"

Production Profile and Production Profile Value answer:

    "How must the final output be technically produced?"

A property shall not be duplicated between these areas merely for
convenience.

---

## PS-204 Book Structure

**Classification: PUBLICATION FUNCTION**

The Publication shall follow the approved Family Book structure defined by
the applicable Publication / Book Structure specification.

Where a section or structural rule is fixed by specification, it shall be
implemented by publication-generation logic and templates.

Fixed publication structure shall not be repeatedly stored as database
configuration.

Only structure or content that is explicitly persistent and configurable
according to an approved requirement shall require database
representation.

---

## PS-205 Fixed Sections Are Not Configuration Flags

**Classification: DESIGN DECISION**

The `publication` table shall not contain configuration fields such as:

    include_cover
    include_title_page
    include_index
    include_charts

where those components are mandatory under the approved Family Book
structure.

A mandatory publication rule belongs to the specification and application
implementation.

It shall not become an unnecessary Boolean database setting.

---

## PS-206 Arabic Is Not a Theme Option

**Classification: SYSTEM-FIXED**

The Arabic-only nature of Family Book shall not be controlled by Theme
configuration.

Theme properties may control visual characteristics of Arabic text,
including:

- font family;
- font size;
- font weight;
- line height;
- text alignment;
- color; and
- spacing.

Theme configuration shall not determine whether the Publication is Arabic.

Arabic is a system-level requirement.

---

## PS-207 RTL Is Not a Theme Option

**Classification: SYSTEM-FIXED**

The fundamental RTL publication direction shall not be enabled or disabled
through Theme configuration.

Theme properties may define visual characteristics operating within the
RTL publication model.

They shall not convert Family Book into an LTR publication.

---

## PS-208 Person and Family Publication IDs

**Classification: PUBLICATION FUNCTION**

Person and Family publication-facing identifiers shall be generated
according to the approved Publication ID and indexing rules.

The relevant columns are:

    person.publication_id
    family.publication_id

These identifiers shall remain stable while the current working genealogy
remains in effect.

They shall therefore survive:

- repeated generation;
- Publication configuration changes;
- Publication Content changes;
- Theme changes;
- Production Profile changes; and
- other ordinary processing.

They are not required to survive complete GEDCOM replacement.

A successful complete GEDCOM replacement may assign new Person and Family
publication-facing identifiers.

Version 1 shall not attempt to reconcile those identifiers across the
genealogy replacement boundary.

Publication-facing identifiers shall not be derived merely from:

    person_id
    family_id

because those are internal relational identifiers.

---

## PS-209 Publication ID Counter

**Classification: NOT REQUIRED**

The `publication` table shall not contain persistent counters such as:

    next_publication_id
    next_person_number
    next_family_number
    next_index_number

unless implementation demonstrates that such persistent state is genuinely
required.

Where the next publication-facing identifier can be determined reliably
from the current working genealogy, it shall be derived rather than
persisted as Publication configuration.

---

## PS-210 Generated Chart Structure

**Classification: DERIVED**

The Publication table shall not store generated chart structure.

Derived chart information includes:

- chart membership;
- Person appearances;
- repeated Person appearances;
- Family appearances;
- generation placement;
- branch allocation;
- Person Box coordinates;
- connector geometry;
- chart dimensions; and
- automatic-layout calculations.

This information shall be generated from the current working genealogy and
approved chart-generation rules.

---

## PS-211 Generated Page Structure

**Classification: DERIVED**

The Publication table shall not store generated page-placement information
merely because the publication generator requires it.

Derived information includes:

- calculated page breaks;
- chart placement coordinates;
- generated page numbers;
- calculated chart continuation;
- rendering coordinates; and
- pagination decisions.

Such information belongs to publication generation and rendering.

---

## PS-212 Generated Page Count

**Classification: DERIVED**

The Publication table shall not require an authoritative:

    page_count

column.

The final page count is a result of publication generation and pagination.

It may be obtained from the generated Publication Artifact or generation
process where required by the application interface or production
workflow.

---

## PS-213 Generated HTML, CSS and SVG

**Classification: DERIVED**

The Publication table shall not store generated:

    HTML
    CSS
    SVG

as persistent Publication configuration.

These representations shall be generated from:

    current working genealogy
              +
         publication
              +
    publication_content
              +
       theme_property
              +
     production_profile
              +
      publication rules

They may exist as temporary or generated application artifacts where
required for preview and rendering.

---

## PS-214 Generated PDF

**Classification: GENERATED ARTIFACT**

The final PDF shall not be stored as a binary object in the `publication`
table.

The PDF is a generated publication artifact.

Conceptually:

    working genealogy
           +
      publication
           +
    publication_content
           +
     theme_property
           +
    production_profile
           │
           ▼
     Publication Model
           │
           ▼
      HTML/CSS/SVG
           │
           ▼
         Prince
           │
           ▼
      Press-Ready PDF

Where controlled output evidence must be retained, its metadata and
external-file relationship belong to:

    production_artifact

rather than to the Publication row itself.

---

## PS-215 Output Filename

**Classification: DERIVED / OPERATIONAL**

The final output filename shall not define Publication identity.

The application may generate an appropriate default filename from
Publication Content or other approved information.

The filename may be selected or changed during production without changing
the underlying Publication.

Therefore an output filename is not required as a persistent
`publication` property.

Where a retained generated output requires filename or path information,
that information belongs to the applicable Production Artifact record.

---

## PS-216 Creation Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    created_at TEXT NOT NULL

The application shall record when the persistent Publication record was
created.

The value shall use a consistent machine-readable timestamp
representation.

GEDCOM replacement shall not alter `created_at`.

---

## PS-217 Modification Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    updated_at TEXT NOT NULL

The application shall record the most recent modification of persistent
Publication configuration.

Regeneration of derived charts, previews or PDFs shall not by itself
require modification of this timestamp.

Replacement of the current genealogy shall likewise not by itself modify
the Publication timestamp unless persistent Publication configuration is
also changed.

Changes to separately stored Publication Content, Theme Property or
Production Profile data shall follow the timestamp rules applicable to
those entities.

---

## PS-218 Publication Status

**Classification: NOT REQUIRED FOR VERSION 1**

Version 1 shall not introduce a general Publication workflow-status model
such as:

    DRAFT
    REVIEW
    APPROVED
    PUBLISHED
    ARCHIVED

unless an approved application-workflow requirement establishes such
states.

Generating a PDF does not by itself justify introducing workflow
management into the Publication table.

---

## PS-219 User Ownership

**Classification: NOT REQUIRED FOR VERSION 1**

The Publication shall not require fields such as:

    user_id
    owner_id
    created_by
    modified_by

unless multi-user authentication or ownership becomes an approved
requirement.

The fact that Family Book is accessed through a browser does not itself
create a requirement for user ownership.

---

## PS-220 Generic Publication Notes

**Classification: NOT REQUIRED**

The Publication shall not contain a generic:

    notes

field without an approved Family Book requirement for such information.

Approved authored textual material shall use the Publication Content model.

Generic free-text fields shall not be introduced merely because they may
theoretically become useful.

---
## PS-220A Publication Content Table

**Classification: REQUIRED**

The physical table name shall be:

    publication_content

The table shall store approved persistent authored textual content belonging
to the Family Book Publication.

Publication Content may include approved content such as:

- publication title;
- publication subtitle;
- dedication;
- introduction;
- acknowledgements; and
- other authored textual material explicitly defined by the approved
  Family Book specifications.

Publication Content shall not store:

- generated genealogy content;
- generated page geometry;
- page numbers;
- calculated layout positions;
- Theme configuration;
- Production Profile configuration;
- generated PDF content;
- arbitrary notes or unrestricted CMS content.

Each Publication Content row shall belong to one Publication.

Version 1 shall keep the Publication Content model deliberately compact.

---

## PS-220B Publication Content Primary Key

**Classification: REQUIRED**

Column:

    publication_content_id INTEGER PRIMARY KEY

`publication_content_id` shall provide the internal relational identity of
each persistent Publication Content row.

The identifier shall have no publication-facing meaning.

It shall not be derived from:

- the Publication ID;
- the content type;
- the authored text;
- generated page placement; or
- any GEDCOM identifier.

The identifier shall remain stable while the Publication Content row exists.

---

## PS-220C Publication Content Relationship

**Classification: REQUIRED**

Column:

    publication_id INTEGER NOT NULL

Foreign key:

    publication_content.publication_id
        → publication.publication_id

Each Publication Content row shall belong to exactly one Publication.

A Publication may have zero or more Publication Content rows, subject to
the approved content-type rules.

Publication Content shall persist independently of the replaceable working
genealogy.

GEDCOM replacement shall therefore not delete, recreate or otherwise modify
Publication Content merely because the working genealogy is replaced.

---

## PS-220D Publication Content Type

**Classification: REQUIRED**

Column:

    content_type TEXT NOT NULL

`content_type` shall identify the semantic purpose of the authored
Publication Content row.

The value shall use a controlled Family Book vocabulary.

Version 1 shall not permit users to create arbitrary content types.

The controlled vocabulary shall be defined by the approved Family Book
specifications and shall correspond only to supported authored publication
content.

The content type shall not encode:

- page number;
- generated page position;
- visual styling;
- Theme properties;
- Production Profile properties; or
- generated layout information.

---
## PS-220E Controlled Publication Content Types

**Classification: SYSTEM-FIXED**

Version 1 `publication_content.content_type` shall use the controlled
vocabulary:

    TITLE
    SUBTITLE
    INTRODUCTION
    ACKNOWLEDGEMENTS
    DEDICATION
    EXPLANATORY_TEXT
    BACK_COVER_TEXT
    REFERENCES

BACK_COVER_TEXT represents the authored text associated with the logical Back Cover. The content belongs to the Publication subsystem. Its visual presentation is controlled by Theme, while Publisher is responsible for composing it into the logical Back Cover.

These values represent the approved authored Publication Content categories
supported by Version 1.

The application shall not permit arbitrary user-defined content types.

An additional Publication Content type shall require an approved Family Book
specification change.

A generic value such as:

    OTHER

shall not be used to bypass the controlled vocabulary.

---

## PS-220F Publication Content Text

**Classification: REQUIRED**

Column:

    content_text TEXT NOT NULL

`content_text` shall store the authored textual content represented by the
Publication Content row.

The column may contain short authored content, such as a title or subtitle,
or longer authored prose, such as an introduction, dedication,
acknowledgements or explanatory text.

Version 1 shall store the authored content as text.

The Publication Content model shall not introduce separate storage for:

- HTML;
- Markdown;
- rich-text document structures;
- CSS;
- presentation markup; or
- generated layout information.

Visual presentation of Publication Content belongs to the applicable Theme
configuration and generation logic.

An absent optional Publication Content item shall normally be represented by
the absence of the corresponding row rather than by fictional placeholder
content.

---

## PS-220G Publication Content Uniqueness

**Classification: PHYSICAL DESIGN**

Each Publication shall contain at most one Publication Content row for each
supported `content_type`.

The database shall enforce:

    UNIQUE (publication_id, content_type)

Therefore, a Publication shall not contain multiple rows of the same content
type, such as multiple:

    TITLE
    SUBTITLE
    INTRODUCTION
    ACKNOWLEDGEMENTS
    DEDICATION
    EXPLANATORY_TEXT

rows.

Optional Publication Content shall be represented by the presence or absence
of the applicable content-type row.

The uniqueness constraint shall not imply that every supported content type
is mandatory.

Mandatory versus optional Publication Content shall be determined by the
applicable Family Book specification and application validation rules.

---

## PS-220H Publication Content Type Constraint

**Classification: PHYSICAL DESIGN**

SQLite shall enforce the Version 1 controlled Publication Content vocabulary.

Constraint:

CHECK (
    content_type IN (
        'TITLE',
        'SUBTITLE',
        'INTRODUCTION',
        'ACKNOWLEDGEMENTS',
        'DEDICATION',
        'EXPLANATORY_TEXT',
        'BACK_COVER_TEXT',
        'REFERENCES'
    )
)

The database constraint shall correspond to the controlled vocabulary defined
by PS-220E.

A value outside the approved vocabulary shall not be persisted.

Changes to the controlled vocabulary shall require an approved specification
and schema change rather than arbitrary runtime extension.

---

## PS-220I Publication Content Creation Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    created_at TEXT NOT NULL

The application shall record when the persistent Publication Content row was
created.

The value shall use the application's standard machine-readable timestamp
representation.

Modification of the authored content shall not alter `created_at`.

GEDCOM replacement shall not alter `created_at`.

---

## PS-220J Publication Content Modification Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    updated_at TEXT NOT NULL

The application shall record the most recent modification of the persistent
Publication Content row.

The timestamp shall be updated when the authored content represented by the
row is modified.

The value shall use the application's standard machine-readable timestamp
representation.

Generation or regeneration of previews, charts or PDFs shall not by itself
modify `updated_at`.

GEDCOM replacement shall not alter `updated_at` unless the Publication
Content itself is explicitly modified.

---

## PS-220K Publication Content Deletion Behavior

**Classification: PHYSICAL DESIGN**

The foreign-key relationship:

    publication_content.publication_id
        → publication.publication_id

shall use:

    ON DELETE CASCADE

Publication Content has no independent meaning without its owning
Publication.

Therefore, deliberate deletion of a Publication shall also delete its
associated Publication Content rows.

This cascade shall apply only to deletion of the owning Publication.

GEDCOM replacement shall not delete the Publication and therefore shall not
trigger deletion of Publication Content.

Deletion of replaceable genealogy rows shall have no effect on
Publication Content.

---

## PS-220L Publication Content Indexing

**Classification: PHYSICAL DESIGN**

The database shall support efficient retrieval of Publication Content
belonging to a Publication.

The uniqueness constraint:

    UNIQUE (publication_id, content_type)

shall provide the primary composite index required for Version 1 access to
Publication Content by Publication and content type.

Version 1 shall not require additional indexes on:

    content_type
    content_text
    created_at
    updated_at

unless demonstrated query or performance requirements justify them.

Indexes shall not be added merely because a column exists.

---

## PS-220M Proposed `publication_content` Table

**Classification: PHYSICAL DESIGN**

The resulting Version 1 physical structure is conceptually:

    publication_content
    ─────────────────────────────────────────

    publication_content_id
        INTEGER PRIMARY KEY

    publication_id
        INTEGER NOT NULL
        FOREIGN KEY
            → publication(publication_id)
            ON DELETE CASCADE

    content_type
        TEXT NOT NULL

    content_text
        TEXT NOT NULL

    created_at
        TEXT NOT NULL

    updated_at
        TEXT NOT NULL

    UNIQUE (
        publication_id,
        content_type
    )

    CHECK (
        content_type IN (
            'TITLE',
            'SUBTITLE',
            'INTRODUCTION',
            'ACKNOWLEDGEMENTS',
            'DEDICATION',
            'EXPLANATORY_TEXT',
            'BACK_COVER_TEXT',
            'REFERENCES'
        )
    )

This table stores the approved persistent authored textual content belonging
to the Family Book Publication.

It shall not store generated genealogy, generated layout state, visual Theme
configuration, Production Profile configuration or generated artifact
content.

The physical structure shall preserve the separation:

    publication
        → Publication identity and persistent configuration

    publication_content
        → authored publication text

    theme_property
        → configurable visual presentation

    production_profile / production_profile_value
        → technical production requirements

    production_artifact
        → retained generated output and generation evidence

---


## PS-221 Relationship to Current Genealogy

**Classification: SYSTEM-FIXED**

The Publication belongs to the Family Book database.

The current working genealogy is the genealogy currently used by that
Publication.

The `publication` table shall not require foreign keys such as:

    import_id
    gedcom_source_id

The relationship is inherent in the Version 1 database model:

    one Family Book database
             │
             ├── one Publication
             │
             └── one current working genealogy

The Publication survives when the current working genealogy is replaced.

---

## PS-221A One Publication Per Family Book Database

**Classification: VERSION 1 RULE**

A Version 1 Family Book database shall contain one Publication.

Conceptually:

    Family Book Database
    │
    ├── Replaceable Genealogy
    │     ├── import
    │     ├── person
    │     ├── family
    │     └── family_child
    │
    ├── Publication
    │     ├── publication
    │     └── publication_content
    │
    ├── Theme
    │     └── theme_property
    │
    ├── Production
    │     ├── production_profile
    │     └── production_profile_value
    │
    └── Retained Output Evidence
          └── production_artifact
                ├── production_evaluation ── production_finding
                ├── production_preflight_run
                ├── production_authorization
                └── production_artifact_event

The application shall enforce the one-Publication rule.

Multi-publication management shall not be introduced without an approved
future requirement.

---

## PS-221B GEDCOM Replacement Preserves Publication

**Classification: SYSTEM-FIXED**

A successful complete GEDCOM replacement shall replace:

    import
    person
    family
    family_child

as defined by the genealogy replacement workflow.

It shall not automatically replace:

    publication
    publication_content
    theme_property
    production_profile
    production_profile_value
    production_artifact
    production_evaluation
    production_finding
    production_preflight_run
    production_authorization
    production_artifact_event

Conceptually:

    BEFORE

    Publication ────────────────┐
                                │
    GEDCOM A                    │
       │                        │
       ▼                        │
    Genealogy A                 │
                                │
              replacement       │
                   │            │
                   ▼            │
    GEDCOM B                    │
       │                        │
       ▼                        │
    Genealogy B                 │
                                │
    Publication ◄───────────────┘
       remains

The Publication therefore represents the persistent Family Book project,
not a disposable GEDCOM import session.

---

# Proposed `publication` Table

The resulting Version 1 physical structure is conceptually:

    publication
    ──────────────────────────────────────

    publication_id
        INTEGER PRIMARY KEY

        production_profile_id
        INTEGER NOT NULL
        FOREIGN KEY
            → production_profile(production_profile_id)
            ON DELETE RESTRICT

    created_at
        TEXT NOT NULL

    updated_at
        TEXT NOT NULL

The Publication table deliberately remains small.

It shall not contain:

    title
    subtitle
    language
    reading_direction
    theme_id
    import_id
    gedcom_source_id
    output_filename
    page_count
    workflow_status
    notes

because those values respectively:

- belong to Publication Content;
- are fixed system rules;
- are represented by the current Theme Property configuration;
- are inherent in the one-current-genealogy database model;
- belong to generated or retained output handling;
- are derived; or
- have no approved Version 1 requirement.

---

# Publication Relationships

Conceptually:

                          publication
                         /     |      \
                        /      |       \
                       ▼       ▼        ▼
             publication_   current   production_
                content      theme      profile
                              │            │
                              ▼            ▼
                           theme_     production_
                          property   profile_value

                              ▲
                              │
                       used together with
                              │
                              ▼
                     Working Genealogy
                              │
                ┌─────────────┼─────────────┐
                │             │             │
                ▼             ▼             ▼
              person        family     family_child
                              │
                              ▼
                     Publication Model
                              │
                              ▼
                        HTML/CSS/SVG
                              │
                      ┌───────┴───────┐
                      ▼               ▼
                   Browser          Prince
                                      │
                                      ▼
                               Press-Ready PDF
                                      │
                                      ▼
                              production_artifact
                              where retention is
                                  required

The Publication does not own the current genealogy through foreign keys.

The Publication and current genealogy coexist within the same Version 1
Family Book database and are combined by the application during
generation.

---

# Information Stored by `publication`

The `publication` table stores only:

    Publication relational identity
    selected Production Profile
    creation timestamp
    modification timestamp

These values persist because they identify and configure the persistent
Family Book Publication itself.

Authored content is stored separately in:

    publication_content

Visual configuration is stored separately in:

    theme_property

Technical Production Profile properties are stored separately in:

    production_profile
    production_profile_value

---

# Information Not Stored by `publication`

The table deliberately does not contain:

    title
    subtitle
    other authored publication content
    language
    reading direction
    genealogy
    GEDCOM provenance
    Person information
    Family relationships
    GEDCOM contents
    Theme properties
    theme_id
    Production Profile properties
    chart membership
    chart coordinates
    connector geometry
    page coordinates
    page count
    HTML
    CSS
    SVG
    PDF binary data
    workflow status
    user ownership
    generic notes

These values either:

- are fixed by specification;
- belong to another entity;
- come from the authoritative GEDCOM;
- are represented elsewhere in the Family Book database; or
- are derived during publication generation.

---

## Design Principle

The `publication` table shall contain only the persistent identity and
direct configuration necessary for the Family Book Publication itself.

Family Book Version 1 is:

    Arabic only
    RTL only
    one Family Book database
    one current working genealogy
    one Publication
    one current Theme Property configuration

These are system architecture rules rather than user-selectable
Publication properties.

The Publication persists independently of genealogy replacement.

The complete Family Book is produced by combining:

    Authoritative GEDCOM
            │
            ▼
      Working Genealogy
            +
       Publication
            +
    Publication Content
            +
      Theme Property
            +
    Production Profile
            +
     Production Rules
            │
            ▼
    Publication Generation
            │
            ▼
       HTML/CSS/SVG
            │
            ▼
          Prince
            │
            ▼
     Press-Ready PDF

When genealogy changes:

    correct authoritative genealogy
                │
                ▼
          export GEDCOM
                │
                ▼
       replace working genealogy
                │
                ▼
       persistent Publication
             remains
                │
                ▼
          generate again

This separation allows the genealogy to be replaced without destroying the
Family Book's authored content, visual configuration, production
configuration or retained controlled-output evidence.

---

# Chapter 7 – Theme Physical Design

## PS-222 Purpose

**Classification: PHYSICAL DESIGN**

This chapter defines how Family Book Version 1 shall persist the visual
configuration used to generate the Publication.

The Theme controls configurable visual characteristics such as:

- page presentation;
- Person Box appearance;
- typography;
- relationship-line appearance;
- spacing;
- colors and styling; and
- approved Publication-element appearance.

The Theme shall not contain:

- genealogy;
- authored Publication Content;
- automatic chart-layout results;
- generated coordinates;
- generated HTML, CSS or SVG;
- press-production requirements; or
- generated PDF output.

Version 1 shall use one current Theme configuration.

The physical Theme model shall therefore use one table:

    theme_property

The Theme model shall not require separate Theme identities, Theme
Versions, inheritance layers or Publication-specific Theme overrides.

---

## PS-223 Theme Architecture

**Classification: SYSTEM-FIXED**

The Version 1 Theme architecture shall be:

    theme_property
        │
        ├── controlled property definition
        │
        └── current configured value
                 │
                 ▼
           Current Theme
                 │
                 ▼
          Publication
          Generation

The current Theme is the complete set of active Theme Property values.

The following tables are not required:

    theme
    theme_version
    theme_version_value
    publication_theme_override

The following concepts are likewise not part of the Version 1 physical
model:

    Base Theme
    Theme Version
    Theme inheritance
    Publication Theme override
    Effective Theme resolution
    reset-to-base
    Theme Version immutability

A Theme configuration change updates the applicable current Theme Property
value.

---

## PS-224 Theme Property Table

**Classification: REQUIRED**

The physical table name shall be:

    theme_property

Each row shall represent one controlled Theme property recognized by
Family Book.

A Theme Property row shall contain both:

1. the controlled definition of the property; and
2. its current configured value.

This avoids separate definition and value tables while preserving a
strict, typed Theme vocabulary.

---

## PS-225 Theme Property Primary Key

**Classification: REQUIRED**

Each Theme Property shall have an internal SQLite primary key:

    theme_property_id INTEGER PRIMARY KEY

This identifier provides relational identity for the property definition.

Application and generation logic shall normally identify Theme properties
through their stable property codes rather than depending on numeric
primary-key values.

---

## PS-226 Property Code

**Classification: REQUIRED**

Column:

    code TEXT NOT NULL

Each Theme Property shall have one stable, system-defined code.

Examples:

    PAGE.BACKGROUND_COLOR
    PERSON_BOX.PREFERRED_WIDTH
    PERSON_BOX.BORDER_WIDTH
    TYPOGRAPHY.BODY_FONT
    RELATIONSHIP_LINES.LINE_THICKNESS
    SPACING.SIBLING_GAP

The database shall enforce:

    UNIQUE (code)

Property codes are part of the controlled Family Book Theme vocabulary.

Users shall not invent arbitrary property codes through the ordinary Theme
configuration interface.

---

## PS-227 Property Group

**Classification: REQUIRED**

Column:

    property_group TEXT NOT NULL

The approved Version 1 Theme property groups shall be:

    PAGE
    CHART
    PERSON_BOX
    TYPOGRAPHY
    RELATIONSHIP_LINES
    SPACING
    COLORS_STYLING
    PUBLICATION_ELEMENTS

The database shall restrict `property_group` to this approved Version 1 set
through an appropriate `CHECK` constraint.

Additional Theme property groups shall require a controlled specification,
application and schema change.

The property group exists primarily for:

- semantic organization;
- configuration-interface grouping;
- validation; and
- maintainability.

It shall not determine generated layout by itself.

---

## PS-228 Property Data Type

**Classification: REQUIRED**

Column:

    data_type TEXT NOT NULL

Version 1 shall support the controlled Theme data types:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM
    COLOR
    FONT

The database shall restrict `data_type` to the approved set.

The property definition determines which physical value column shall hold
the current value.

---

## PS-229 Property Unit

**Classification: PHYSICAL DESIGN**

Column:

    unit TEXT

Where a Theme Property represents a physical measurement, `unit` shall
identify its canonical unit.

Supported physical units may include:

    mm
    pt

Where a property has no physical measurement unit:

    unit = NULL

The unit is part of the controlled property definition.

Users shall not change the unit independently of the property definition.

For example:

    PERSON_BOX.PREFERRED_WIDTH
        data_type = DECIMAL
        unit      = mm

The current value stores the numeric quantity only.

---

## PS-230 Property Classification

**Classification: REQUIRED**

Column:

    classification TEXT NOT NULL

The classification records the approved configuration status of the Theme
property.

Persistent Theme properties shall be limited to classifications that
represent values legitimately stored as Theme configuration.

The approved Version 1 persistent Theme classifications shall be:

    USER_CONFIGURABLE
    USER_CONFIGURABLE_SYSTEM_ENFORCED
    OPTIONAL_USER_CONFIGURABLE

The database shall restrict `classification` to this approved Version 1 set.

Concepts classified by the controlling specifications as:

    AUTOMATIC
    SYSTEM_FIXED
    PRESS_OUTPUT
    PROHIBITED

shall not be turned into editable Theme values merely for convenience.

Additional persistent Theme classifications shall require a controlled
specification, application and schema change.

This classification boundary is fundamental to keeping Theme
configuration separate from automatic layout and technical production.

---

## PS-231 Current Typed Value

**Classification: REQUIRED**

The `theme_property` table shall provide typed value columns:

    value_boolean INTEGER
    value_integer INTEGER
    value_decimal REAL
    value_text    TEXT

The applicable physical column shall be determined by:

    data_type

The mapping shall be:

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

A property shall not store its value redundantly in multiple physical
columns.

---

## PS-232 Exactly-One-Value Rule

**Classification: REQUIRED**

Each active Theme Property shall contain exactly one populated value column
among:

    value_boolean
    value_integer
    value_decimal
    value_text

Conceptually:

    exactly one IS NOT NULL

The database shall enforce this through an appropriate `CHECK` constraint.

For example:

    data_type     = DECIMAL
    value_decimal = 45.0

with all other value columns `NULL` is structurally valid.

A row containing:

    value_decimal = 45.0
    value_text    = '45'

is invalid.

An active Theme Property with all value columns `NULL` is invalid.

Where a Theme Property legitimately has no current value, the property
shall not be active.

---

## PS-233 Boolean Value Constraint

**Classification: REQUIRED**

Where:

    value_boolean

is populated, permitted values shall be:

    0
    1

The database shall enforce:

    value_boolean IS NULL
    OR
    value_boolean IN (0, 1)

SQLite integer Boolean representation shall be used consistently.

---

## PS-234 Property Type and Value Matching

**Classification: APPLICATION-ENFORCED**

The application shall verify that the populated value column matches the
property's:

    data_type

For example:

    BOOLEAN → value_boolean
    INTEGER → value_integer
    DECIMAL → value_decimal
    COLOR   → value_text
    FONT    → value_text

The database shall enforce the structural exactly-one-value rule.

The application shall enforce the semantic relationship between the
controlled property definition and its value.

Complex database triggers shall not be introduced merely to duplicate
property-definition logic that is more clearly enforced by the
application.

---

## PS-235 Display Order

**Classification: APPLICATION METADATA**

Column:

    display_order INTEGER

`display_order` may define the normal order in which Theme Properties are
presented within their groups in the configuration interface.

It shall not determine:

- chart position;
- page position;
- rendering order; or
- genealogy traversal.

If no explicit display order is required, the application may use a
deterministic system-defined order.

---

## PS-236 Active Property

**Classification: REQUIRED**

Column:

    active INTEGER NOT NULL

Permitted values:

    0
    1

The database shall enforce:

    CHECK (active IN (0, 1))

An active property participates in the current Theme.

An inactive property remains identifiable where compatibility or controlled
migration requires it but shall not be offered as a normal current Theme
setting.

A property code shall not be reused with a different meaning merely
because the previous property was deactivated.

---

## PS-237 Modification Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    updated_at TEXT NOT NULL

The timestamp shall record the most recent modification of the current
Theme Property row.

A consistent machine-readable timestamp representation shall be used.

Generation of a preview or PDF shall not by itself modify this timestamp.

---

## PS-238 Controlled Property Vocabulary

**Classification: SYSTEM-FIXED**

The Theme Property vocabulary belongs to the Family Book application and
its approved specifications.

Users may modify approved current values.

Users shall not ordinarily modify the controlled definition fields:

    code
    property_group
    data_type
    unit
    classification

Changes to those fields represent controlled application/schema
development.

They are not ordinary Theme configuration.

---

## PS-239 No Arbitrary Key/Value Configuration

**Classification: SYSTEM-FIXED**

The Theme model shall not become an unrestricted key/value store.

A user shall not be able to create arbitrary settings such as:

    MY_SETTING
    RANDOM_WIDTH
    SPECIAL_OPTION

without the property first being defined by the approved Family Book
design.

Every Theme Property shall have known:

- meaning;
- group;
- data type;
- unit where applicable;
- classification;
- validation rules; and
- generation behaviour.

This preserves a controlled Theme vocabulary while retaining a compact
physical model.

---

# 7.1 – Theme Responsibility Boundary

## PS-240 Theme Responsibility

**Classification: SYSTEM-FIXED**

Theme configuration shall answer:

    "How should configurable visual aspects of the Family Book look?"

Theme configuration may influence:

- dimensions that represent design preferences;
- typography;
- borders;
- line appearance;
- spacing preferences;
- colors;
- backgrounds;
- visual treatment of publication elements; and
- other approved presentation characteristics.

Theme configuration shall not answer:

    "Who is related to whom?"
    "Where must this Person Box finally be placed?"
    "How many pages will the book contain?"
    "What bleed does the printer require?"
    "What PDF standard must be produced?"

Those questions belong to other system responsibilities.

---

## PS-241 Theme Does Not Store Genealogy

**Classification: SYSTEM-FIXED**

Theme Properties shall not contain:

- Person names;
- Person sex;
- genealogical dates;
- Family relationships;
- GEDCOM identifiers;
- Person Publication IDs;
- Family Publication IDs; or
- genealogy traversal state.

Genealogy belongs to the current working genealogy.

Theme configuration determines presentation only.

---

## PS-242 Theme Does Not Store Publication Content

**Classification: SYSTEM-FIXED**

Theme configuration shall not contain authored Publication Content such
as:

- title;
- subtitle;
- dedication;
- introduction;
- acknowledgements; or
- explanatory prose.

Such information belongs to:

    publication_content

Theme Properties may control how that content is visually presented.

They shall not contain the authored content itself.

---

## PS-243 Theme Does Not Store Generated Layout

**Classification: SYSTEM-FIXED**

Theme configuration shall not persist generated layout results.

It shall not contain:

- Person Box coordinates;
- chart coordinates;
- connector paths;
- generated page positions;
- calculated page breaks;
- generated chart dimensions;
- branch-placement results; or
- collision-resolution results.

Those values are derived by the automatic layout and publication-generation
process.

---

## PS-244 Theme Versus Automatic Layout

**Classification: SYSTEM-FIXED**

Theme Properties may provide design inputs and constraints used by the
automatic layout engine.

For example, Theme may define:

    preferred Person Box width
    minimum Person Box width
    Person Box padding
    preferred sibling gap
    preferred generation gap
    relationship-line thickness

The automatic layout engine may then calculate:

    actual Person Box positions
    actual branch spacing
    actual connector routes
    actual chart dimensions
    page fragmentation or continuation

The Theme provides design parameters.

The layout engine produces geometry.

Generated geometry shall not be written back into Theme Properties.

---

## PS-245 Preferred Versus Calculated Values

**Classification: DESIGN PRINCIPLE**

Where a Theme value represents a design preference rather than a guaranteed
final result, its property meaning and code shall make that distinction
clear where necessary.

For example:

    PERSON_BOX.PREFERRED_WIDTH

may provide a preferred design width.

The automatic layout engine may apply approved constraints when determining
the actual generated layout.

The database shall not misrepresent calculated output as persistent Theme
configuration.

---

# 7.2 – Theme and Production Boundary

## PS-246 Theme Versus Production Profile

**Classification: SYSTEM-FIXED**

Theme and Production Profile shall remain separate.

Theme answers:

    "How should the publication look?"

Production Profile answers:

    "What technical conditions must the final production output satisfy?"

Theme may contain design values such as:

- colors;
- fonts;
- Person Box styling;
- visual spacing;
- line appearance; and
- decorative treatment.

Production Profile may contain technical requirements such as:

- required bleed;
- trim requirements;
- PDF standard;
- production color requirements;
- output-resolution requirements; and
- other press or output constraints.

A technical production requirement shall not be duplicated as a Theme
Property merely because Theme generation must take it into account.

---

## PS-247 Bleed Boundary

**Classification: SYSTEM-FIXED**

Required production bleed belongs to:

    production_profile_value

It shall not be duplicated as an authoritative Theme Property.

Theme configuration may determine how approved artwork or backgrounds
visually extend through the bleed area made available by the selected
Production Profile.

Conceptually:

    Production Profile
          │
          └── required bleed dimension
                    │
                    ▼
             page-generation area
                    │
                    ▼
                 Theme
                    │
                    └── visual treatment
                        within available area

The Production Profile determines the required production dimension.

The Theme determines visual treatment.

---

## PS-248 Trim and Page Production Requirements

**Classification: SYSTEM-FIXED**

Technical trim and press-output requirements belong to the Production
Profile where configurable.

Theme Properties shall not duplicate technical production requirements.

Theme may define visual page characteristics that operate within the
approved production geometry.

The generation process shall combine both sets of information.

---

## PS-249 Production Requirements Override Theme Preferences

**Classification: SYSTEM-FIXED**

Where a Theme preference conflicts with a mandatory Production Profile
requirement, the Production Profile requirement shall govern technical
output validity.

The application shall not silently generate technically invalid output in
order to preserve a Theme preference.

Where necessary, the application shall:

- reject an invalid configuration;
- constrain the Theme value;
- report the conflict; or
- apply another explicitly approved resolution rule.

---

# 7.3 – Page Theme Properties

## PS-250 Page Property Group

**Classification: THEME**

Page-related configurable visual properties shall use:

    property_group = PAGE

These properties concern the visual treatment of publication pages rather
than press-production requirements.

---

## PS-251 Page Background

**Classification: USER_CONFIGURABLE**

The Theme may define the page background color.

Example property:

    PAGE.BACKGROUND_COLOR

Suggested definition:

    data_type = COLOR
    unit      = NULL

The value shall use the approved Family Book color representation.

The exact permitted color syntax shall be validated by the application.

---

## PS-252 Page Decorative Treatment

**Classification: OPTIONAL_USER_CONFIGURABLE**

Where approved by the Theme Specification, Theme Properties may define
visual page decoration such as:

- decorative borders;
- ornamental elements;
- approved background treatments; and
- other non-production page styling.

Such properties shall not encode generated page geometry or technical
press marks.

---

# 7.4 – Person Box Theme Properties

## PS-253 Person Box Property Group

**Classification: THEME**

Person Box visual properties shall use:

    property_group = PERSON_BOX

The Theme may control approved Person Box design characteristics.

The Person Box remains a generated representation of a Person.

It is not a stored genealogy entity.

---

## PS-254 Preferred Person Box Width

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

The Theme may define:

    PERSON_BOX.PREFERRED_WIDTH

Suggested definition:

    data_type = DECIMAL
    unit      = mm

The value represents a preferred design width used by the automatic layout
engine.

It does not store the final generated width of every Person Box.

---

## PS-255 Minimum Person Box Width

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Where required by the approved layout model, the Theme may define:

    PERSON_BOX.MINIMUM_WIDTH

Suggested definition:

    data_type = DECIMAL
    unit      = mm

The application shall validate the relationship between preferred and
minimum width.

For example:

    preferred_width >= minimum_width

where applicable.

---

## PS-256 Person Box Padding

**Classification: USER_CONFIGURABLE**

The Theme may define approved Person Box internal padding.

Properties may include controlled values such as:

    PERSON_BOX.PADDING_TOP
    PERSON_BOX.PADDING_RIGHT
    PERSON_BOX.PADDING_BOTTOM
    PERSON_BOX.PADDING_LEFT

or another approved compact representation.

Physical spacing values shall use the canonical unit defined by each
property.

---

## PS-257 Person Box Border

**Classification: USER_CONFIGURABLE**

The Theme may define Person Box border characteristics including approved:

    border width
    border style
    border color
    corner treatment

Example codes may include:

    PERSON_BOX.BORDER_WIDTH
    PERSON_BOX.BORDER_STYLE
    PERSON_BOX.BORDER_COLOR

These properties control visual appearance.

They shall not alter Person identity or genealogy.

---

## PS-258 Person Box Background

**Classification: USER_CONFIGURABLE**

The Theme may define:

    PERSON_BOX.BACKGROUND_COLOR

and other approved Person Box background styling.

The application shall validate supported color values.

---

## PS-259 Person Box Text Arrangement

**Classification: THEME / GENERATION BOUNDARY**

Theme Properties may control approved visual characteristics of text inside
a Person Box.

The actual Person information displayed is derived from the Person record
and publication rules.

Theme shall not contain duplicate Person text.

The generation engine shall combine:

    Person data
        +
    Publication rules
        +
    Theme typography and spacing
        │
        ▼
    generated Person Box

---

# 7.5 – Typography Theme Properties

## PS-260 Typography Property Group

**Classification: THEME**

Typography properties shall use:

    property_group = TYPOGRAPHY

Typography configuration may control approved visual characteristics of
Arabic publication text.

---

## PS-261 Font Family

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Theme Properties may define approved font families for roles such as:

    TYPOGRAPHY.BODY_FONT
    TYPOGRAPHY.PERSON_NAME_FONT
    TYPOGRAPHY.HEADING_FONT
    TYPOGRAPHY.INDEX_FONT

Suggested definition:

    data_type = FONT

The application shall validate that a configured font is available and
suitable for the required Arabic text.

---

## PS-262 Font Size

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Theme Properties may define approved font sizes.

Examples:

    TYPOGRAPHY.BODY_FONT_SIZE
    TYPOGRAPHY.PERSON_NAME_FONT_SIZE
    TYPOGRAPHY.HEADING_FONT_SIZE
    TYPOGRAPHY.INDEX_FONT_SIZE

Suggested definition:

    data_type = DECIMAL
    unit      = pt

The application shall enforce any minimum, maximum or cross-property
constraints required by the Theme Specification.

---

## PS-263 Font Weight

**Classification: USER_CONFIGURABLE**

Where supported, Theme Properties may define approved font weights.

Example:

    TYPOGRAPHY.PERSON_NAME_FONT_WEIGHT

Suggested definition:

    data_type = ENUM

Permitted values shall be controlled by the applicable property definition
and font capabilities.

---

## PS-264 Line Height

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Theme may define approved line-height values where required for consistent
publication typography.

The application shall ensure that line-height configuration remains
compatible with the selected font and text role.

---

## PS-265 Text Color

**Classification: USER_CONFIGURABLE**

Theme may define approved text colors.

Examples:

    TYPOGRAPHY.BODY_TEXT_COLOR
    TYPOGRAPHY.PERSON_NAME_COLOR

Suggested definition:

    data_type = COLOR

Color syntax and production suitability shall be validated by the
application and applicable production rules.

---

## PS-266 Arabic Typography

**Classification: SYSTEM-FIXED BOUNDARY**

Theme may configure the visual presentation of Arabic text.

Theme shall not configure whether the Publication is Arabic.

Arabic is fixed by the Family Book Version 1 architecture.

Likewise, the fundamental RTL publication model shall not be represented as
a user-configurable Theme switch.

---

# 7.6 – Relationship Line Theme Properties

## PS-267 Relationship Line Property Group

**Classification: THEME**

Relationship-line properties shall use:

    property_group = RELATIONSHIP_LINES

These properties control visual characteristics of generated genealogy
connectors.

They shall not store the connector geometry itself.

---

## PS-268 Relationship Line Thickness

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Theme may define:

    RELATIONSHIP_LINES.LINE_THICKNESS

Suggested definition:

    data_type = DECIMAL
    unit      = pt

The value controls the visual stroke thickness used by the generated
relationship connectors.

---

## PS-269 Relationship Line Color

**Classification: USER_CONFIGURABLE**

Theme may define:

    RELATIONSHIP_LINES.LINE_COLOR

Suggested definition:

    data_type = COLOR

The property controls visual appearance only.

---

## PS-270 Relationship Line Style

**Classification: USER_CONFIGURABLE**

Where approved, Theme may define:

    RELATIONSHIP_LINES.LINE_STYLE

Suggested definition:

    data_type = ENUM

Permitted values shall be controlled by the approved Theme Specification.

The Theme shall not allow arbitrary SVG or CSS fragments to be stored as
line styles.

---

## PS-271 Connector Routing Is Automatic

**Classification: AUTOMATIC**

The Theme shall not persist:

- connector coordinates;
- path control points;
- routing decisions;
- collision avoidance results; or
- generated SVG path data.

Those are automatic layout outputs.

Theme may influence connector appearance.

The layout engine determines connector geometry.

---

# 7.7 – Spacing Theme Properties

## PS-272 Spacing Property Group

**Classification: THEME**

Configurable design spacing shall use:

    property_group = SPACING

Theme spacing properties provide inputs to publication generation and
automatic layout.

They do not store generated positions.

---

## PS-273 Sibling Gap

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Theme may define a preferred sibling spacing property such as:

    SPACING.SIBLING_GAP

Suggested definition:

    data_type = DECIMAL
    unit      = mm

The value represents a design spacing input.

Automatic layout may apply additional constraints where necessary.

---

## PS-274 Generation Gap

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Theme may define:

    SPACING.GENERATION_GAP

Suggested definition:

    data_type = DECIMAL
    unit      = mm

This value provides a design input for spacing between generated
genealogical generations.

It shall not store the final calculated coordinate difference between
specific Persons.

---

## PS-275 Family and Branch Spacing

**Classification: USER_CONFIGURABLE_SYSTEM_ENFORCED**

Where approved by the Theme and layout specifications, additional
controlled spacing properties may define preferred separation between:

- Family structures;
- chart branches;
- repeated structures; and
- other generated visual groups.

Each such property shall have a precise system-defined meaning.

Generic arbitrary spacing keys shall not be introduced.

---

# 7.8 – Colors and Styling

## PS-276 Colors and Styling Property Group

**Classification: THEME**

General approved visual styling properties shall use:

    property_group = COLORS_STYLING

This group shall be used only where a property does not belong more
naturally to a specific visual component group.

---

## PS-277 Color Representation

**Classification: APPLICATION-ENFORCED**

Theme colors shall be stored using a controlled textual representation in:

    value_text

because:

    COLOR → value_text

The exact supported syntax shall be defined by the application and
applicable specifications.

The application shall reject malformed or unsupported color values.

Theme configuration shall not store arbitrary CSS expressions merely to
represent a color.

---

## PS-278 Production Color Suitability

**Classification: CROSS-BOUNDARY VALIDATION**

A syntactically valid Theme color is not automatically guaranteed to be
valid for every Production Profile.

Where a selected Production Profile imposes technical color requirements,
the generation or validation process shall verify that Theme colors can be
used correctly for that production target.

Theme remains responsible for the design choice.

Production Profile remains responsible for technical output requirements.

---

# 7.9 – Publication Element Appearance

## PS-279 Publication Element Property Group

**Classification: THEME**

Visual properties for approved non-genealogy publication elements may use:

    property_group = PUBLICATION_ELEMENTS

Examples may include visual treatment of:

- title page;
- section headings;
- index;
- headers;
- footers; and
- other approved book elements.

The group shall contain presentation properties only.

---

## PS-280 Publication Content Separation

**Classification: SYSTEM-FIXED**

A Theme Property may control:

    title font
    title size
    title color
    title spacing

but shall not contain:

    the title text

Likewise, Theme may control visual presentation of an introduction but
shall not contain the introduction itself.

Authored text belongs to:

    publication_content

Visual presentation belongs to:

    theme_property

---

## PS-281 Index Appearance

**Classification: THEME**

Theme may define approved visual characteristics of the generated Person
index.

These may include:

- typography;
- spacing;
- heading treatment;
- visual separators; and
- other approved appearance settings.

Theme shall not store generated index entries or page numbers.

Those are derived from the current working genealogy and final
pagination.

---

## PS-282 Header and Footer Appearance

**Classification: THEME / CONTENT BOUNDARY**

Theme may define approved visual characteristics of headers and footers.

Where header or footer text is authored persistent content, that content
shall belong to the applicable Publication Content model.

Where header or footer information is generated, it shall be produced by
the publication-generation rules.

Theme shall contain presentation settings only.

---

# 7.10 – System-Fixed and Automatic Concepts

## PS-283 Arabic Language

**Classification: SYSTEM-FIXED**

The Theme shall not contain a property that enables or disables Arabic
publication language.

Family Book Version 1 is Arabic-only.

Arabic language is therefore not Theme configuration.

---

## PS-284 RTL Direction

**Classification: SYSTEM-FIXED**

The Theme shall not contain a general property such as:

    RTL_ENABLED

Family Book Version 1 uses an RTL publication model.

Theme may control visual properties operating within that model.

It shall not change the fundamental reading direction.

---

## PS-285 Genealogy Traversal

**Classification: AUTOMATIC**

Theme shall not control genealogy traversal rules such as:

- which Person is related to which Family;
- parent-child membership;
- generation discovery;
- cycle detection; or
- repeated Person detection.

Those are genealogy and generation responsibilities.

---

## PS-286 Automatic Chart Placement

**Classification: AUTOMATIC**

Theme shall not contain persistent properties representing calculated
chart placement.

The automatic layout engine shall calculate placement using:

- current working genealogy;
- approved chart rules;
- Theme design inputs;
- page constraints; and
- applicable Production Profile requirements.

Calculated placement remains derived.

---

## PS-287 Pagination

**Classification: AUTOMATIC**

Theme shall not persist:

- generated page numbers;
- final page count;
- calculated page breaks; or
- chart continuation pages.

Pagination is a result of publication generation and rendering.

Theme may provide visual inputs relevant to pagination but shall not store
the result.

---

# 7.11 – Generated Presentation Artifacts

## PS-288 CSS Generation

**Classification: DERIVED**

Theme Properties may be transformed into CSS during publication
generation.

Generated CSS shall not be stored as the authoritative Theme
configuration.

Conceptually:

    theme_property
          │
          ▼
    Theme Resolver /
      Generator
          │
          ▼
        CSS

The Theme Property values remain the persistent source.

---

## PS-289 SVG Styling

**Classification: DERIVED**

Theme Properties may influence generated SVG presentation, including:

- Person Box appearance;
- relationship-line appearance;
- text styling; and
- other approved chart visuals.

Generated SVG shall not be stored in `theme_property`.

SVG remains a generated representation.

---

## PS-290 No Arbitrary CSS Storage

**Classification: SYSTEM-FIXED**

The Theme database model shall not use arbitrary user-entered CSS as its
primary configuration mechanism.

Approved Theme Properties shall expose controlled design concepts.

The application shall generate the required CSS.

This preserves validation, portability and predictable rendering.

---

## PS-291 No Arbitrary SVG Storage

**Classification: SYSTEM-FIXED**

The Theme shall not persist arbitrary generated SVG fragments as Theme
configuration.

Controlled Theme Properties shall describe visual intent.

The generation engine shall construct the required SVG representation.

---

# 7.12 – Theme Validation

## PS-292 Validation Layers

**Classification: REQUIRED**

Theme validity shall be protected through appropriate responsibilities
across:

    SQLite
    Python application
    controlling specifications

SQLite shall enforce structural integrity where practical.

The Python application shall enforce semantic and cross-property rules.

The browser interface shall not be relied upon as the sole validation
layer.

---

## PS-293 Database-Enforced Theme Integrity

**Classification: REQUIRED**

SQLite shall enforce where practical:

- primary-key integrity;
- unique Theme Property codes;
- the approved Version 1 property-group vocabulary;
- the approved Version 1 data-type vocabulary;
- the approved persistent Theme classification vocabulary;
- the Boolean value domain;
- the active-state Boolean domain; and
- the exactly-one-value structure for active Theme Properties.

The final DDL shall implement the applicable constraints.

---

## PS-294 Application-Enforced Theme Integrity

**Classification: REQUIRED**

The application shall enforce semantic rules including:

- data-type/value-column matching;
- valid units for each property;
- numeric ranges;
- ENUM membership;
- color syntax;
- font availability;
- Arabic font suitability;
- cross-property relationships;
- automatic-layout compatibility;
- Production Profile compatibility; and
- property-specific rules defined by the Theme Specification.

---

## PS-295 Cross-Property Constraints

**Classification: APPLICATION-ENFORCED**

Where two or more Theme Properties have a required logical relationship,
the application shall validate that relationship before accepting the
configuration.

For example, where applicable:

    preferred width >= minimum width

Similar relationships may apply to:

- spacing;
- typography;
- dimensions;
- border characteristics; and
- other approved property combinations.

Such relationships shall not be left solely to the browser interface.

---

## PS-296 Numeric Range Validation

**Classification: APPLICATION-ENFORCED**

Numeric Theme Properties shall be validated against approved minimum and
maximum values where applicable.

The existence of a:

    REAL

or:

    INTEGER

column does not imply that every numeric value is meaningful.

Property-specific ranges shall be defined by the controlling Theme
Specification or application property definition.

---

## PS-297 ENUM Validation

**Classification: APPLICATION-ENFORCED**

Properties with:

    data_type = ENUM

shall accept only values belonging to the approved enumeration for that
specific property.

The permitted enumeration shall not be inferred merely from the generic
`ENUM` data type.

---

## PS-298 Font Validation

**Classification: APPLICATION-ENFORCED**

Properties with:

    data_type = FONT

shall be validated for:

- availability;
- supported use;
- Arabic glyph coverage where required;
- compatibility with the generation environment; and
- applicable production requirements.

A font name shall not be considered valid merely because it is stored as
text.

---

## PS-299 Color Validation

**Classification: APPLICATION-ENFORCED**

Properties with:

    data_type = COLOR

shall be validated against the approved Family Book color representation.

Where Production Profile requirements impose additional restrictions,
those requirements shall be checked during production validation.

---

# 7.13 – Theme Configuration Lifecycle

## PS-300 Current-State Theme Model

**Classification: SYSTEM-FIXED**

Version 1 stores the current Theme configuration.

It does not maintain Theme Version history.

When a Theme Property value is changed, the current property row is
updated.

Conceptually:

    old current value
          │
          ▼
       EDIT
          │
          ▼
    new current value

The application shall not create a Theme Version merely because a property
was edited.

---

## PS-301 No Theme Version History

**Classification: NOT REQUIRED**

Version 1 shall not maintain:

- Theme Version numbers;
- historical Theme value sets;
- Theme change history;
- Theme inheritance history; or
- named Theme snapshots

inside the Family Book database unless a future approved requirement
introduces such functionality.

The database is intended to represent the current Family Book
configuration.

---

## PS-302 No Publication Theme Overrides

**Classification: NOT REQUIRED**

Because Version 1 contains one Publication and one current Theme
configuration, a separate Publication override layer is unnecessary.

The application shall not create:

    publication_theme_override

Changing a configurable Theme Property changes the current Theme used by
the Publication.

---

## PS-303 No Base Theme Resolution

**Classification: NOT REQUIRED**

The application shall not calculate an Effective Theme through:

    Base Theme
       +
    Publication overrides

The current Theme is already represented directly by the current active
Theme Property values.

Conceptually:

    active theme_property values
                │
                ▼
          Current Theme

No inheritance resolution is required.

---

## PS-304 Theme and GEDCOM Replacement

**Classification: SYSTEM-FIXED**

The Theme lies outside the genealogy replacement boundary.

A successful complete GEDCOM replacement shall not automatically replace
or reset:

    theme_property

The same Theme configuration may therefore be applied to the newly
imported current working genealogy.

---

## PS-305 Theme and Publication Persistence

**Classification: SYSTEM-FIXED**

Theme configuration is persistent Family Book data.

It shall survive:

- ordinary regeneration;
- preview generation;
- PDF generation;
- Publication Content changes;
- Production Profile changes; and
- complete GEDCOM replacement.

Theme changes shall likewise not alter genealogy.

---

# 7.14 – Controlled Property Management

## PS-306 Property Definition Ownership

**Classification: CONTROLLED DEVELOPMENT**

Theme Property definitions belong to the Family Book application and
approved Theme Specification.

Ordinary Theme editing shall modify values, not property definitions.

The application/schema process shall ensure that required Theme Property
definitions exist.

---

## PS-307 Property Definition Changes

**Classification: CONTROLLED DEVELOPMENT**

Changes to:

    code
    property_group
    data_type
    unit
    classification

shall be treated as controlled application/schema changes.

Such changes shall not be permitted through ordinary Theme configuration.

---

## PS-308 Property Deprecation

**Classification: CONTROLLED DEVELOPMENT**

Where a future Family Book specification no longer uses an existing Theme
Property, the preferred treatment shall be:

    active = 0

rather than casually reusing the property code for another meaning.

Controlled schema migration may physically remove obsolete properties
where historical compatibility is not required.

The meaning of an existing property code shall not silently change.

---

## PS-309 Adding New Theme Properties

**Classification: CONTROLLED DEVELOPMENT**

Future Theme Properties may be added where an approved Family Book
requirement establishes a genuine configurable visual concept.

A new property shall define at minimum:

- stable code;
- property group;
- data type;
- unit where applicable;
- classification;
- initial current value;
- validation rules; and
- generation behaviour.

A new database table shall not be created merely because a new Theme
Property is introduced.

---

# 7.15 – Physical Table Definition

## PS-310 Proposed `theme_property` Table

**Classification: PHYSICAL DESIGN**

The resulting Version 1 physical structure is conceptually:

    theme_property
    ──────────────────────────────────────

    theme_property_id
        INTEGER PRIMARY KEY

    Property definition
    ──────────────────────────────────────

    code
        TEXT NOT NULL UNIQUE

    property_group
        TEXT NOT NULL

    data_type
        TEXT NOT NULL

    unit
        TEXT

    classification
        TEXT NOT NULL

    Current value
    ──────────────────────────────────────

    value_boolean
        INTEGER

    value_integer
        INTEGER

    value_decimal
        REAL

    value_text
        TEXT

    Application metadata
    ──────────────────────────────────────

    display_order
        INTEGER

    active
        INTEGER NOT NULL

    updated_at
        TEXT NOT NULL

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

The database constraints above enforce:

- unique Theme Property codes;
- the approved Version 1 property-group vocabulary;
- the approved Version 1 data-type vocabulary;
- the approved persistent Theme classification vocabulary;
- the Boolean value domain;
- the active-state Boolean domain; and
- the exactly-one-value structure for active Theme Properties.

An inactive Theme Property may retain an existing value or may contain no
current value.

The database shall not attempt to determine whether the populated physical
value column corresponds semantically to the declared `data_type`.

Semantic validation shall remain the responsibility of the application,
including:

- data-type/value-column matching;
- valid units;
- numeric ranges;
- ENUM membership;
- COLOR validation;
- FONT validation;
- property-specific rules; and
- cross-property relationships.

---

## PS-311 Exactly-One-Value Constraint Concept

**Classification: PHYSICAL DESIGN**

For every active Theme Property, the database shall enforce the equivalent
of:

    exactly one of:

        value_boolean
        value_integer
        value_decimal
        value_text

    is NOT NULL

Conceptually:

    (value_boolean IS NOT NULL)
        +
    (value_integer IS NOT NULL)
        +
    (value_decimal IS NOT NULL)
        +
    (value_text IS NOT NULL)
        = 1

An inactive Theme Property may retain an existing value or may contain no
current value.

The exact SQLite syntax shall be defined in the final DDL.

---

## PS-312 Property Group Constraint

**Classification: PHYSICAL DESIGN**

The database shall restrict:

    property_group

to the approved Version 1 values:

    PAGE
    PERSON_BOX
    TYPOGRAPHY
    RELATIONSHIP_LINES
    SPACING
    COLORS_STYLING
    PUBLICATION_ELEMENTS

Additional groups shall require controlled schema/specification change.

---

## PS-313 Data Type Constraint

**Classification: PHYSICAL DESIGN**

The database shall restrict:

    data_type

to:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM
    COLOR
    FONT

Additional Theme data types shall require controlled application/schema
change.

---

## PS-314 Classification Constraint

**Classification: PHYSICAL DESIGN**

The persistent Theme Property table shall restrict:

    classification

to approved persistent Theme classifications:

    USER_CONFIGURABLE
    USER_CONFIGURABLE_SYSTEM_ENFORCED
    OPTIONAL_USER_CONFIGURABLE

Automatic, system-fixed, press-output and prohibited concepts shall remain
outside the persisted configurable Theme vocabulary.

---

## PS-315 Theme Property Indexes

**Classification: PHYSICAL DESIGN**

The:

    PRIMARY KEY (theme_property_id)

and:

    UNIQUE (code)

constraints shall provide the principal required indexes.

Additional indexes shall not be introduced merely by habit.

If actual implementation access patterns justify retrieval by:

    property_group
    active
    display_order

an additional index may be introduced.

---

## PS-316 No Theme Foreign Keys

**Classification: SYSTEM-FIXED**

Because Version 1 contains one current Theme configuration, the
`theme_property` table shall not require foreign keys to:

    theme
    theme_version
    publication

Likewise, `publication` shall not require:

    theme_id
    base_theme_version_id

The Publication uses the current Theme configuration represented by the
active `theme_property` rows.

---

# 7.16 – Theme Resolution for Generation

## PS-317 Current Theme Retrieval

**Classification: APPLICATION PROCESSING**

For publication generation, the application shall retrieve the current
active Theme Property set.

Conceptually:

    current active
    theme_property rows
             │
             ▼
       validate values
             │
             ▼
       Theme Model
             │
             ▼
    publication generation

No Base Theme or override-resolution query is required.

---

## PS-318 Theme Model in Application Memory

**Classification: DERIVED**

The application may transform database Theme Property rows into a
convenient in-memory Theme model.

For example:

    PERSON_BOX.PREFERRED_WIDTH
        → 45.0 mm

    TYPOGRAPHY.BODY_FONT
        → approved Arabic font

    RELATIONSHIP_LINES.LINE_THICKNESS
        → 0.75 pt

This in-memory representation is derived from `theme_property`.

It does not require another persistent database table.

---

## PS-319 Generation Inputs

**Classification: SYSTEM-FIXED**

The publication-generation process shall combine:

    current working genealogy
              +
         publication
              +
    publication_content
              +
       theme_property
              +
     production_profile
              +
    production_profile_value
              +
       system rules
              │
              ▼
        generation model
              │
              ▼
         HTML/CSS/SVG
              │
              ▼
            Prince
              │
              ▼
        press-ready PDF

Each source retains its own responsibility.

---

## PS-320 Theme Is Not Generated Output

**Classification: SYSTEM-FIXED**

Theme Property values are persistent design inputs.

Generated:

    CSS
    SVG
    coordinates
    page breaks
    page count
    PDF

are outputs.

The database shall not copy those generated outputs back into
`theme_property`.

---

## PS-321 Theme Physical Integrity Principle

**Classification: FROZEN PHYSICAL DESIGN**

The Version 1 Theme physical model shall use one controlled table:

    theme_property

The table combines:

    controlled property definition
               +
       current configured value

SQLite shall protect structural integrity.

The Python application shall protect semantic integrity.

The Theme model shall remain strict without introducing unnecessary
relational layers.

The design deliberately avoids:

    Theme identity tables
    Theme Version tables
    Theme value tables
    Publication Theme override tables
    inheritance
    version resolution
    duplicate current-value storage

while preserving:

    controlled property codes
    property groups
    typed values
    canonical units
    configuration classification
    validation
    clear system boundaries

---

# Theme Physical Relationship Summary

The Version 1 Theme structure is:

    theme_property
    ──────────────────────────────────────
    PK  theme_property_id
    UQ  code

        property_group
        data_type
        unit
        classification

        value_boolean
        value_integer
        value_decimal
        value_text

        display_order
        active
        updated_at

There is no:

    theme
    theme_version
    theme_version_value
    publication_theme_override

and no:

    publication.theme_id
    publication.base_theme_version_id

The current active Theme Property set is the current Theme.

---

# Theme Responsibility Summary

The architectural boundaries are:

    GENEALOGY
        │
        └── who and how related
                │
                ▼
           person / family /
             family_child


    PUBLICATION CONTENT
        │
        └── what authored material
            appears in the book
                │
                ▼
         publication_content


    THEME
        │
        └── how configurable visual
            aspects should look
                │
                ▼
          theme_property


    AUTOMATIC LAYOUT
        │
        └── where generated objects
            are actually positioned
                │
                ▼
          derived geometry


    PRODUCTION PROFILE
        │
        └── what technical output
            requirements must be met
                │
                ▼
       production_profile
       production_profile_value


    GENERATED OUTPUT
        │
        └── rendered representation
                │
                ▼
          HTML / CSS / SVG
                │
                ▼
              Prince
                │
                ▼
               PDF

These responsibilities shall remain separate.

---

# Theme and Production Example

For example:

    theme_property

    PERSON_BOX.PREFERRED_WIDTH
        = 45 mm

    PAGE.BACKGROUND_COLOR
        = approved design color

    TYPOGRAPHY.BODY_FONT
        = approved Arabic font

while:

    production_profile_value

    REQUIRED_BLEED
        = production-required value

The Theme controls the design.

The Production Profile controls the technical production requirement.

During generation:

    Production Profile
           +
         Theme
           │
           ▼
    publication geometry
    and visual treatment
           │
           ▼
       final output

The required bleed dimension shall not be duplicated into Theme merely
because Theme artwork may extend through that area.

---

# Theme and Automatic Layout Example

Theme may provide:

    PERSON_BOX.PREFERRED_WIDTH = 45 mm
    SPACING.SIBLING_GAP        = 8 mm
    SPACING.GENERATION_GAP     = 14 mm

The automatic layout engine may calculate:

    Person A
        x = ...
        y = ...

    Person B
        x = ...
        y = ...

    Connector
        path = ...

The first set is persistent Theme configuration.

The second set is derived layout output.

Only the first belongs in:

    theme_property

---

## Design Principle

The Theme database model answers:

    "What are the current approved configurable visual
     values used to present this Family Book?"

It does not answer:

    "Which Theme Version is selected?"
    "Which Base Theme does this inherit from?"
    "Which Publication overrides this property?"
    "Where is this Person Box positioned?"
    "What bleed does the printer require?"
    "What CSS or SVG has already been generated?"

Those questions either no longer exist in the simplified Version 1
architecture or belong to other application responsibilities.

The Theme is therefore represented by:

    one controlled property vocabulary
                +
    one current value for each active property
                │
                ▼
          current Theme

This gives Family Book the visual configurability it requires without
turning Theme persistence into a Theme-management subsystem.

---
# Chapter 8 – Production Profile Physical Design

## PS-322 Purpose

**Classification: PHYSICAL DESIGN**

This chapter defines how Family Book Version 1 shall persist technical
production requirements used to generate press-ready Publication output.

Production Profile configuration answers:

    "What technical conditions must the generated publication satisfy?"

Examples include:

- PDF standard;
- finished-page requirements;
- bleed;
- printer marks;
- output intent / ICC profile requirements;
- maximum total ink coverage;
- minimum image resolution;
- minimum printable line width;
- transparency requirements;
- overprint requirements;
- font requirements;
- preflight requirements; and
- human approval requirements.

Production Profile configuration shall remain separate from:

- genealogy;
- Publication Content;
- Theme configuration;
- automatic layout;
- generated PDF characteristics;
- preflight results; and
- retained Production Artifacts.

---

## PS-323 Production Profile Architecture

**Classification: SYSTEM-FIXED**

The Version 1 Production Profile architecture shall use two tables:

    production_profile
            │
            │ 1
            │
            │ N
            ▼
    production_profile_value

The `production_profile` table represents the reusable Production Profile.

The `production_profile_value` table stores the controlled technical
requirements belonging to that Profile.

The following tables are not required:

    production_profile_version
    icc_profile

Version 1 shall not introduce Production Profile Versions.

A Production Profile represents its current approved configuration.

---

## PS-324 Reusable Production Profiles

**Classification: REQUIRED**

Family Book may contain multiple Production Profiles.

Examples may include:

    Development PDF
    Generic PDF/X-4
    Printer A
    Printer B

Each Profile may define a different approved set of technical production
requirements.

A Publication shall select one Production Profile through:

    publication.production_profile_id

Therefore:

    publication
         │
         ▼
    production_profile
         │
         ▼
    production_profile_value

The Publication shall not copy Production Profile requirements into the
`publication` table.

---

# 8.1 – Production Profile Table

## PS-325 Production Profile Table

**Classification: REQUIRED**

The physical table name shall be:

    production_profile

The table shall represent the stable identity and descriptive metadata of a
reusable Production Profile.

Technical production requirements shall be stored separately in:

    production_profile_value

---

## PS-326 Production Profile Primary Key

**Classification: REQUIRED**

Each Production Profile shall have an internal SQLite primary key:

    production_profile_id INTEGER PRIMARY KEY

This identifier shall provide relational identity for the Profile.

It shall be referenced by:

    publication.production_profile_id
    production_profile_value.production_profile_id

---

## PS-327 Production Profile Name

**Classification: REQUIRED**

Column:

    name TEXT NOT NULL

Each Production Profile shall have a human-readable name.

Examples:

    Generic PDF/X-4
    Printer A – Standard Family Book
    Development Profile

The database shall enforce:

    UNIQUE (name)

The Profile name is human-readable identification.

The relational identity remains:

    production_profile_id

---

## PS-328 Production Profile Description

**Classification: OPTIONAL METADATA**

Column:

    description TEXT

The description may explain:

- intended use;
- production context;
- printer-specific purpose;
- important technical assumptions; or
- other useful Profile-level information.

The description shall not replace controlled technical Profile values.

---

## PS-329 Printer Name

**Classification: OPTIONAL METADATA**

Column:

    printer_name TEXT

The optional printer name may identify the printing provider associated
with the Production Profile.

A NULL value is permitted for Profiles that are:

- generic;
- development-oriented;
- not associated with a particular printer; or
- intended for more than one compatible printer.

The printer name itself shall not determine production behaviour.

Technical behaviour shall be defined by controlled Production Profile
Values.

---

## PS-330 Production Profile Creation Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    created_at TEXT NOT NULL

The application shall record when the Production Profile was created.

The value shall use the application's standard machine-readable timestamp
representation.

---

## PS-331 Production Profile Modification Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    updated_at TEXT NOT NULL

The application shall record the most recent modification of the Production
Profile or its effective technical configuration according to the
application's timestamp policy.

Generation of a PDF shall not by itself modify the Production Profile.

---

# 8.2 – Production Profile Value Table

## PS-332 Production Profile Value Table

**Classification: REQUIRED**

The physical table name shall be:

    production_profile_value

Each row shall represent one controlled technical production requirement
belonging to one Production Profile.

Conceptually:

    Production Profile
          │
          ├── PDF_STANDARD
          ├── REQUIRED_BLEED
          ├── MINIMUM_IMAGE_DPI
          ├── MINIMUM_LINE_WIDTH
          ├── ICC_PROFILE_REFERENCE
          └── ...

Different Production Profiles may contain different values for the same
controlled production property.

---

## PS-333 Production Profile Value Primary Key

**Classification: REQUIRED**

Each Production Profile Value shall have an internal SQLite primary key:

    production_profile_value_id INTEGER PRIMARY KEY

This identifier provides relational identity for the stored Profile value.

Application and generation logic shall normally identify production
requirements through their stable property codes.

---

## PS-334 Production Profile Foreign Key

**Classification: REQUIRED**

Column:

    production_profile_id INTEGER NOT NULL

Reference:

    production_profile(production_profile_id)

The relationship shall be:

    production_profile
            1
            │
            │
            N
    production_profile_value

Every Production Profile Value shall belong to exactly one Production
Profile.

---

## PS-335 Production Property Code

**Classification: REQUIRED**

Column:

    code TEXT NOT NULL

Each Production Profile Value shall use a stable, system-defined code.

Examples may include:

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

The database shall enforce:

    UNIQUE (
        production_profile_id,
        code
    )

A Production Profile shall therefore contain at most one current value for
a given production-property code.

---

## PS-336 Controlled Production Vocabulary

**Classification: SYSTEM-FIXED**

Production property codes shall belong to a controlled Family Book
production vocabulary.

Users shall not create arbitrary production requirement codes through the
ordinary configuration interface.

Every supported production property shall have known:

- meaning;
- group;
- data type;
- unit where applicable;
- validation rules;
- generation behaviour; and
- preflight relevance.

This prevents `production_profile_value` from becoming an unrestricted
key/value store.

---

## PS-337 Production Property Group

**Classification: REQUIRED**

Column:

    property_group TEXT NOT NULL

The approved Version 1 groups shall be:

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

The group provides semantic organization and configuration-interface
structure.

The database shall restrict `property_group` to this approved Version 1 set.

Additional groups shall require a controlled specification, application and
schema change.

---

## PS-338 Production Property Data Type

**Classification: REQUIRED**

Column:

    data_type TEXT NOT NULL

The approved Version 1 data types shall be:

    BOOLEAN
    INTEGER
    DECIMAL
    TEXT
    ENUM

The database shall restrict `data_type` to this approved Version 1 set.

The data type determines which physical value column shall contain the
current value.

Additional Production Profile data types shall require a controlled
specification, application and schema change.

---

## PS-339 Production Property Unit

**Classification: REQUIRED WHERE APPLICABLE**

Column:

    unit TEXT

Physical production requirements shall use canonical units.

Examples include:

    mm
    pt
    dpi
    percent

Where a property has no physical measurement unit:

    unit = NULL

The unit belongs to the controlled property definition.

Users shall not independently redefine the unit of a production property.

---

## PS-340 Typed Production Values

**Classification: REQUIRED**

The `production_profile_value` table shall provide:

    value_boolean INTEGER
    value_integer INTEGER
    value_decimal REAL
    value_text    TEXT

The mapping shall be:

    BOOLEAN
        → value_boolean

    INTEGER
        → value_integer

    DECIMAL
        → value_decimal

    TEXT
    ENUM
        → value_text

A Production Profile Value shall not store the same value redundantly in
multiple physical columns.

---

## PS-341 Exactly-One-Value Rule

**Classification: REQUIRED**

Each Production Profile Value shall contain exactly one populated value
column among:

    value_boolean
    value_integer
    value_decimal
    value_text

Conceptually:

    exactly one IS NOT NULL

The database shall enforce this through an appropriate `CHECK` constraint.

---

## PS-342 Boolean Value Constraint

**Classification: REQUIRED**

Where:

    value_boolean

is populated, permitted values shall be:

    0
    1

The database shall enforce:

    value_boolean IS NULL
    OR
    value_boolean IN (0, 1)

SQLite integer Boolean representation shall be used consistently.

---

## PS-343 Property Type and Value Matching

**Classification: APPLICATION-ENFORCED**

The application shall verify that the populated physical value column
matches the production property's controlled:

    data_type

For example:

    BOOLEAN → value_boolean
    INTEGER → value_integer
    DECIMAL → value_decimal
    ENUM    → value_text

SQLite shall enforce structural value integrity.

The application shall enforce semantic property-definition integrity.

---

## PS-344 Production Profile Value Timestamp

**Classification: OPERATIONAL METADATA**

Column:

    updated_at TEXT NOT NULL

The timestamp shall record the most recent modification of the Production
Profile Value.

Generation or validation of a PDF shall not by itself modify this value.

---

# 8.3 – PDF Standard Requirements

## PS-345 PDF Standard

**Classification: PRODUCTION REQUIREMENT**

A Production Profile may define:

    PDF_STANDARD

Suggested definition:

    property_group = PDF
    data_type      = ENUM
    unit           = NULL

Supported values shall be controlled by the production specification and
generation capability.

Examples may include approved PDF/X standards such as:

    PDF/X-4

where required by the selected production workflow.

The application shall not accept arbitrary unsupported PDF-standard names.

---

## PS-346 PDF Standard Is a Requirement

**Classification: DESIGN PRINCIPLE**

The value:

    PDF_STANDARD = PDF/X-4

means:

    "The generated PDF is required to comply with PDF/X-4."

It does not prove that a particular generated PDF actually complies.

Actual compliance shall be determined through generation validation and
preflight.

This distinction shall be preserved throughout the Production Profile
model.

---

## PS-347 PDF Version and Feature Compatibility

**Classification: APPLICATION-ENFORCED**

Where a selected PDF standard constrains:

- PDF version;
- transparency;
- color management;
- font embedding;
- output intent; or
- other PDF features,

the application shall ensure that the generation configuration is
compatible with that standard.

Conflicting Production Profile requirements shall be rejected before final
production where practical.

---

# 8.4 – Finished Page Requirements

## PS-348 Finished Page Dimensions

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

Where a printer or production workflow requires a specific finished page
size, the Production Profile may define:

    FINISHED_WIDTH
    FINISHED_HEIGHT

Suggested definition:

    property_group = PAGE
    data_type      = DECIMAL
    unit           = mm

Where the production workflow does not impose a single finished page size,
these values need not be present.

---

## PS-349 Mixed Orientation

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

Where relevant, a Production Profile may define:

    MIXED_ORIENTATION_ALLOWED

Suggested definition:

    property_group = PAGE
    data_type      = BOOLEAN
    unit           = NULL

This property defines whether the technical production workflow permits
mixed page orientation.

It does not determine the actual orientation of a particular generated
page.

---

## PS-350 Page Geometry Boundary

**Classification: SYSTEM-FIXED**

Production Profile may define technical page constraints.

Theme may define visual page treatment.

Automatic layout and generation determine actual page content placement.

These responsibilities shall remain separate.

---

# 8.5 – Bleed Requirements

## PS-351 Bleed Is Production Configuration

**Classification: PRODUCTION REQUIREMENT**

Required bleed is a technical production requirement.

It belongs to:

    production_profile_value

It shall not be stored as authoritative Theme configuration.

---

## PS-352 Bleed Units

**Classification: SYSTEM-FIXED**

Bleed dimensions shall use:

    mm

as their canonical persisted unit.

Generation logic may convert millimetres to another internal unit where
required.

The persisted production requirement remains expressed in millimetres.

---

## PS-353 Bleed Sides

**Classification: PRODUCTION REQUIREMENT**

Where independent bleed values are required, controlled properties shall
include:

    BLEED_TOP
    BLEED_RIGHT
    BLEED_BOTTOM
    BLEED_LEFT

Suggested definition:

    property_group = BLEED
    data_type      = DECIMAL
    unit           = mm

This supports both symmetrical and asymmetrical production requirements.

---

## PS-354 Uniform Bleed

**Classification: APPLICATION BEHAVIOUR**

Where the production workflow specifies a uniform bleed on all sides, the
application may provide a simplified interface that applies one entered
value to:

    BLEED_TOP
    BLEED_RIGHT
    BLEED_BOTTOM
    BLEED_LEFT

The physical model shall nevertheless retain unambiguous side-specific
requirements where those controlled properties are used.

---

## PS-355 Bleed Values Must Be Non-Negative

**Classification: APPLICATION-ENFORCED**

Bleed values shall not be negative.

The application shall enforce:

    bleed >= 0

for each applicable side.

Additional maximum limits may be defined by the production specification.

---

## PS-356 BleedBox Is Derived

**Classification: DERIVED**

The Production Profile shall store the required bleed dimensions.

It shall not store the generated PDF:

    BleedBox

as Profile state.

The PDF BleedBox shall be generated from:

    finished page geometry
            +
      bleed requirements

and shall be validated against the resulting PDF.

---

## PS-357 Theme and Bleed

**Classification: CROSS-BOUNDARY RULE**

Theme may determine how visual artwork behaves within the available bleed
area.

For example, a page background may extend through the bleed area.

Theme shall not redefine the required bleed dimension.

The required dimension remains authoritative in the selected Production
Profile.

---

# 8.6 – Printer Marks

## PS-358 Printer Marks Requirement

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

Where required, a Production Profile may define:

    PRINTER_MARKS

Suggested definition:

    property_group = MARKS
    data_type      = ENUM
    unit           = NULL

Permitted values shall be controlled by the approved production
specification.

Examples may distinguish:

- no printer marks;
- approved crop marks; or
- another explicitly supported marks configuration.

---

## PS-359 Printer Marks Are Not Theme Decoration

**Classification: SYSTEM-FIXED**

Printer marks are technical production elements.

They shall not be treated as Theme decoration.

Theme controls publication design.

Production Profile controls required technical marks.

---

# 8.7 – Color and Output Intent

## PS-360 Output Intent Requirement

**Classification: PRODUCTION REQUIREMENT**

Where the selected PDF standard or printer requires a specific output
intent, the Production Profile shall identify the required ICC resource.

The actual ICC binary shall not be stored in SQLite merely to satisfy the
relational model.

---

## PS-361 ICC Profile Reference

**Classification: PRODUCTION REQUIREMENT**

A controlled property may define:

    ICC_PROFILE_REFERENCE

Suggested definition:

    property_group = COLOR
    data_type      = TEXT
    unit           = NULL

The value shall identify the application-managed ICC resource required for
production.

It may represent an approved logical resource name or other controlled
application reference.

The exact reference format shall be defined by the application.

---

## PS-362 ICC Profile Checksum

**Classification: OPTIONAL INTEGRITY REQUIREMENT**

Where reproducible identification of the ICC resource is required, a
Production Profile may define:

    ICC_PROFILE_CHECKSUM

Suggested definition:

    property_group = COLOR
    data_type      = TEXT
    unit           = NULL

The checksum may be used to verify that the application-managed ICC file is
the expected resource.

The ICC binary itself remains outside SQLite.

---

## PS-363 No ICC Profile Table

**Classification: SYSTEM-FIXED**

Version 1 shall not require:

    icc_profile

as a separate database table.

The Production Profile shall persist only the controlled information
necessary to identify and validate the required application-managed ICC
resource.

---

## PS-364 Maximum Total Ink Coverage

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

Where required, the Production Profile may define:

    MAXIMUM_TOTAL_INK_COVERAGE

Suggested definition:

    property_group = COLOR
    data_type      = DECIMAL
    unit           = percent

The application and preflight process shall interpret the value according
to the approved production specification.

---

## PS-365 Theme Color and Production Color Boundary

**Classification: SYSTEM-FIXED**

Theme controls design color choices.

Production Profile controls technical production color requirements.

A Theme color may therefore be visually valid but technically unsuitable
for a selected Production Profile.

Production validation shall detect such conflicts where applicable.

---

# 8.8 – Image Requirements

## PS-366 Minimum Image Resolution

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

A Production Profile may define:

    MINIMUM_IMAGE_DPI

Suggested definition:

    property_group = IMAGE
    data_type      = INTEGER
    unit           = dpi

The value represents the minimum permitted effective image resolution
under the applicable production rules.

---

## PS-367 Effective Resolution

**Classification: VALIDATION RESULT**

The Production Profile stores the minimum required resolution.

It shall not store the effective DPI of every generated image.

Effective resolution is a characteristic of generated output and shall be
evaluated during generation or preflight.

Conceptually:

    Profile requirement
        MINIMUM_IMAGE_DPI = X

    Generated artifact
        actual effective DPI = Y

    Validation
        Y >= X ?

The requirement and the measured result shall remain separate.

---

## PS-368 Image Requirement Validation

**Classification: APPLICATION / PREFLIGHT**

Where image requirements apply, the application or preflight process shall
validate generated output against the selected Production Profile.

Failure shall be reported as an output-validation issue.

The Profile itself shall not be modified merely because an artifact failed
validation.

---

# 8.9 – Line Requirements

## PS-369 Minimum Printable Line Width

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

A Production Profile may define:

    MINIMUM_LINE_WIDTH

Suggested definition:

    property_group = LINE
    data_type      = DECIMAL
    unit           = pt

The value represents the minimum technical printable line width permitted
by the selected production workflow.

---

## PS-370 Theme Line Width Versus Production Minimum

**Classification: CROSS-BOUNDARY VALIDATION**

Theme may define visual line thicknesses such as:

    RELATIONSHIP_LINES.LINE_THICKNESS

Production Profile may define:

    MINIMUM_LINE_WIDTH

The Theme value is a design choice.

The Production Profile value is a technical minimum.

Where:

    Theme line width < production minimum

the configuration shall be rejected, constrained or otherwise resolved
according to an approved rule before final production.

---

# 8.10 – Transparency and Overprint

## PS-371 Transparency Policy

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

Where required, the Production Profile may define:

    TRANSPARENCY_POLICY

Suggested definition:

    property_group = TRANSPARENCY
    data_type      = ENUM
    unit           = NULL

Permitted values shall be controlled by the approved production
specification and supported generation workflow.

---

## PS-372 Transparency Requirement Versus Result

**Classification: DESIGN PRINCIPLE**

The Production Profile specifies what transparency behaviour is permitted
or required.

Whether the generated PDF actually satisfies that policy is a validation
result.

The Production Profile shall not store generated transparency-analysis
results.

---

## PS-373 Overprint Policy

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

Where required, the Production Profile may define:

    OVERPRINT_POLICY

Suggested definition:

    property_group = OVERPRINT
    data_type      = ENUM
    unit           = NULL

The permitted values and interpretation shall be controlled by the
approved production specification.

---

## PS-374 Overprint Validation

**Classification: PREFLIGHT**

Actual overprint behaviour in the generated PDF shall be evaluated where
required during preflight.

The Production Profile stores the rule.

Preflight evaluates the artifact.

---

# 8.11 – Font Production Requirements

## PS-375 Font Embedding Policy

**Classification: PRODUCTION REQUIREMENT**

A Production Profile may define:

    FONT_EMBEDDING_POLICY

Suggested definition:

    property_group = FONT
    data_type      = ENUM
    unit           = NULL

The permitted values shall be controlled by the production specification.

Where the selected PDF standard requires font embedding, the Production
Profile and generation configuration shall enforce that requirement.

---

## PS-376 Theme Font Versus Production Font Requirements

**Classification: CROSS-BOUNDARY RULE**

Theme selects approved visual font families.

Production Profile defines technical font requirements.

For example:

    Theme
        → BODY_FONT = approved Arabic font

    Production Profile
        → FONT_EMBEDDING_POLICY = required

Both shall be satisfied.

A visually suitable font shall not be used if it cannot satisfy the
selected Production Profile.

---

## PS-377 Arabic Font Suitability

**Classification: APPLICATION-ENFORCED**

Because Family Book Version 1 is Arabic-only, configured fonts shall also
be validated for required Arabic support.

This is independent of technical production validation such as embedding.

A font may therefore need to satisfy both:

    Arabic presentation suitability
              +
    production technical requirements

---

# 8.12 – Preflight Requirements

## PS-378 Preflight Requirement

**Classification: PRODUCTION CONTROL**

The selected Production Profile may require technical preflight before an
artifact is considered acceptable for production.

Preflight shall evaluate the generated artifact against applicable Profile
requirements.

---

## PS-379 Preflight Profile Reference

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

Where an external or controlled preflight definition is used, the
Production Profile may define:

    PREFLIGHT_PROFILE_REFERENCE

Suggested definition:

    property_group = PREFLIGHT
    data_type      = TEXT
    unit           = NULL

The value shall identify the approved preflight configuration.

It shall not contain the generated preflight report itself.

---

## PS-380 Preflight Results Are Not Profile Values

**Classification: SYSTEM-FIXED**

The Production Profile shall not store results such as:

    preflight_passed
    actual_page_count
    actual_pdf_standard
    actual_bleedbox
    actual_image_dpi
    actual_font_embedding
    actual_output_intent

These describe a generated artifact or validation event.

They are not Production Profile requirements.

---

## PS-381 Requirement Versus Validation

**Classification: FROZEN DESIGN PRINCIPLE**

The architecture shall preserve the distinction:

    Production Profile
        │
        └── required condition

    Generated Artifact
        │
        └── actual output

    Validation / Preflight
        │
        └── comparison of actual output
            against required condition

A requirement shall not be overwritten with an observed result.

An observed result shall not be mistaken for a requirement.

---

# 8.13 – Human Approval

## PS-382 Human Approval Requirement

**Classification: OPTIONAL PRODUCTION REQUIREMENT**

A Production Profile may define:

    HUMAN_APPROVAL_REQUIRED

Suggested definition:

    property_group = APPROVAL
    data_type      = BOOLEAN
    unit           = NULL

The value indicates whether human production approval is required in
addition to automated technical validation.

---

## PS-383 Human Approval Is Not Automated Compliance

**Classification: SYSTEM-FIXED**

Automated preflight and human approval are separate controls.

A technically valid artifact may still require human review.

Likewise, human approval shall not be used as a substitute for required
automated technical validation.

---

## PS-384 Approval Result Is Artifact State

**Classification: ARTIFACT / WORKFLOW BOUNDARY**

The Production Profile may specify that human approval is required.

It shall not store the approval result for a particular generated PDF.

Any retained approval evidence belongs to the applicable Production
Artifact or future approved production-control mechanism.

---

# 8.14 – Production Profile Lifecycle

## PS-385 Current-State Production Profile Model

**Classification: SYSTEM-FIXED**

Version 1 stores the current configuration of each Production Profile.

It does not maintain Production Profile Versions.

When an approved Production Profile requirement changes, the corresponding
current Profile Value is updated.

---

## PS-386 No Production Profile Version Table

**Classification: NOT REQUIRED**

Version 1 shall not create:

    production_profile_version

A change to a Production Profile shall not automatically create a new
version row.

Version history is outside the Version 1 physical model unless introduced
by a future approved requirement.

---

## PS-387 No Version Status Lifecycle

**Classification: NOT REQUIRED**

Version 1 shall not require Production Profile Version statuses such as:

    DRAFT
    ACTIVE
    SUPERSEDED

because Production Profile Versions are not part of the physical model.

The database stores current reusable Production Profile configurations.

---

## PS-388 Publication Selects Production Profile

**Classification: REQUIRED**

The Publication shall reference:

    production_profile_id

not:

    production_profile_version_id

Relationship:

    production_profile
            1
            │
            │
            N
       publication

For Family Book Version 1, one Publication selects one Production Profile
at a time.

---

## PS-389 Production Profile and GEDCOM Replacement

**Classification: SYSTEM-FIXED**

Production Profiles lie outside the genealogy replacement boundary.

A successful complete GEDCOM replacement shall not automatically replace:

    production_profile
    production_profile_value

The selected Production Profile shall likewise remain associated with the
persistent Publication unless explicitly changed.

---

## PS-390 Production Profile and Theme Changes

**Classification: SYSTEM-FIXED**

Changing Theme configuration shall not modify Production Profile
requirements.

Changing Production Profile requirements shall not modify Theme values.

Compatibility between the two shall be validated where necessary.

---

# 8.15 – Controlled Production Property Management

## PS-391 Production Property Definition Ownership

**Classification: CONTROLLED DEVELOPMENT**

Production property definitions belong to the Family Book application and
approved production specifications.

Ordinary Production Profile editing shall modify values.

It shall not allow uncontrolled changes to the meaning of production
property codes.

---

## PS-392 Production Property Definition Changes

**Classification: CONTROLLED DEVELOPMENT**

Changes to the controlled meaning of:

    code
    property_group
    data_type
    unit

shall be treated as controlled application/schema changes.

They shall not be exposed as ordinary Production Profile configuration.

---

## PS-393 Adding Production Properties

**Classification: CONTROLLED DEVELOPMENT**

A new Production Profile property may be introduced where an approved
production requirement establishes a genuine need.

A new property shall define at minimum:

- stable code;
- property group;
- data type;
- unit where applicable;
- validation rules;
- generation behaviour; and
- preflight relevance where applicable.

A new database column or table shall not be created merely because another
controlled Production Profile requirement is introduced.

---

## PS-394 Optional Production Properties

**Classification: PHYSICAL DESIGN**

Not every Production Profile must contain every possible controlled
production property.

For example, a generic Development Profile may not require:

    ICC_PROFILE_REFERENCE

while a specific printer Profile may require it.

The absence of a property shall have a defined application meaning.

The application shall distinguish between:

    property not applicable / not required

and:

    required property accidentally missing

according to the controlled Production Profile definition.

---

# 8.16 – Validation and Integrity

## PS-395 Validation Layers

**Classification: REQUIRED**

Production Profile integrity shall be protected across:

    SQLite
    Python application
    controlling production specifications

SQLite shall enforce structural integrity where practical.

The Python application shall enforce semantic, cross-property and
production-specific rules.

The browser interface shall not be the sole validation layer.

---

## PS-396 Database-Enforced Integrity

**Classification: REQUIRED**

SQLite shall enforce where practical:

- primary keys;
- foreign keys;
- Production Profile name uniqueness;
- Profile/property-code uniqueness;
- the approved Version 1 property-group vocabulary;
- the approved Version 1 data-type vocabulary;
- Boolean domains;
- exactly-one-value structure; and
- required non-null fields.

---

## PS-397 Application-Enforced Integrity

**Classification: REQUIRED**

The application shall enforce semantic rules including:

- data-type/value-column matching;
- valid units;
- numeric ranges;
- ENUM membership;
- required properties;
- cross-property relationships;
- PDF-standard compatibility;
- Theme compatibility;
- ICC-resource availability;
- ICC checksum validation where required;
- preflight-resource availability; and
- other production-specific constraints.

---

## PS-398 Cross-Property Validation

**Classification: APPLICATION-ENFORCED**

Production requirements may depend on one another.

For example:

    PDF_STANDARD
        may require
    ICC_PROFILE_REFERENCE

or a specific Production Profile may require:

    FINISHED_WIDTH
    FINISHED_HEIGHT
    BLEED_TOP
    BLEED_RIGHT
    BLEED_BOTTOM
    BLEED_LEFT

as a coherent set.

The application shall validate such relationships before final production.

---

## PS-399 Numeric Range Validation

**Classification: APPLICATION-ENFORCED**

Numeric Production Profile Values shall be validated against meaningful
ranges.

Examples include:

    bleed >= 0
    minimum_image_dpi > 0
    minimum_line_width > 0

and applicable limits for:

    maximum_total_ink_coverage
    finished dimensions

The existence of a numeric database column shall not imply that every
numeric value is valid.

---

## PS-400 ENUM Validation

**Classification: APPLICATION-ENFORCED**

Production properties with:

    data_type = ENUM

shall accept only values belonging to the approved enumeration for that
specific property.

Examples may include controlled values for:

    PDF_STANDARD
    PRINTER_MARKS
    TRANSPARENCY_POLICY
    OVERPRINT_POLICY
    FONT_EMBEDDING_POLICY

The permitted enumeration shall be defined by the applicable production
property.

---

# 8.17 – Production Profile and Generation

## PS-401 Production Profile Retrieval

**Classification: APPLICATION PROCESSING**

For publication generation, the application shall retrieve:

1. the Production Profile selected by the Publication; and
2. its controlled Production Profile Values.

Conceptually:

    publication
        │
        ▼
    production_profile
        │
        ▼
    production_profile_value
        │
        ▼
    validated Production Model
        │
        ▼
    publication generation

---

## PS-402 Production Model in Application Memory

**Classification: DERIVED**

The application may transform Production Profile Values into a convenient
in-memory production model.

For example:

    PDF_STANDARD
        → PDF/X-4

    BLEED_TOP
        → 3 mm

    MINIMUM_IMAGE_DPI
        → 300 dpi

    MINIMUM_LINE_WIDTH
        → approved value

This in-memory representation is derived from:

    production_profile
    production_profile_value

It does not require another persistent database table.

---

## PS-403 Generation Inputs

**Classification: SYSTEM-FIXED**

Final publication generation shall combine:

    current working genealogy
              +
         publication
              +
    publication_content
              +
       theme_property
              +
     production_profile
              +
    production_profile_value
              +
       system rules
              │
              ▼
        generation model
              │
              ▼
         HTML/CSS/SVG
              │
              ▼
            Prince
              │
              ▼
        press-ready PDF

Production Profile requirements shall be applied during generation and
validation.

---

## PS-404 Prince Configuration

**Classification: DERIVED / APPLICATION PROCESSING**

Where Prince configuration is required to satisfy Production Profile
requirements, the application shall derive the appropriate generation
configuration from the selected Profile.

The database shall not persist arbitrary Prince command lines or generated
configuration merely because they were used for a particular generation
run.

Controlled external-resource references may be persisted where required by
the Production Profile.

---

## PS-405 Production Profile Is Not Generated Output

**Classification: SYSTEM-FIXED**

Production Profile Values are persistent technical requirements.

Generated:

    PDF boxes
    PDF metadata
    output intent objects
    embedded fonts
    image resolutions
    line widths
    page count
    preflight results

are characteristics or results of generated output.

They shall not be copied back into `production_profile_value` as though
they were Profile configuration.

---

# 8.18 – Production Artifact Boundary

## PS-406 Production Profile Versus Production Artifact

**Classification: SYSTEM-FIXED**

Production Profile and Production Artifact shall remain separate.

Production Profile answers:

    "What must the output satisfy?"

Production Artifact answers:

    "What output was generated and retained?"

Conceptually:

    production_profile
            +
    production_profile_value
            │
            ▼
       requirements
            │
            ▼
        generation
            │
            ▼
           PDF
            │
            ▼
    production_artifact
      where retained

---

## PS-407 Artifact Evidence Does Not Change Requirements

**Classification: SYSTEM-FIXED**

Generation of a Production Artifact shall not modify the Production
Profile merely to record what happened.

For example, if an artifact contains:

    312 pages

the Production Profile shall not acquire:

    PAGE_COUNT = 312

unless page count is independently an approved production requirement.

Observed artifact facts and Profile requirements shall remain separate.

---

## PS-408 Failed Validation Does Not Modify Profile

**Classification: SYSTEM-FIXED**

Where a generated artifact fails a Production Profile requirement, the
failure shall be reported against the generated output or validation
process.

The application shall not automatically weaken the Production Profile to
make the artifact appear valid.

---

# 8.19 – Physical Table Definitions

## PS-409 Proposed `production_profile` Table

**Classification: PHYSICAL DESIGN**

The resulting Version 1 structure is conceptually:

    production_profile
    ──────────────────────────────────────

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

The table stores Production Profile identity and descriptive metadata.

Technical requirements belong to:

    production_profile_value

---

## PS-410 Proposed `production_profile_value` Table

**Classification: PHYSICAL DESIGN**

The resulting Version 1 structure is conceptually:

    production_profile_value
    ──────────────────────────────────────

    production_profile_value_id
        INTEGER PRIMARY KEY

    production_profile_id
        INTEGER NOT NULL
        FOREIGN KEY
            → production_profile(production_profile_id)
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

    UNIQUE (
        production_profile_id,
        code
    )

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

The database constraints above enforce the Version 1 controlled
property-group domain, controlled data-type domain, Boolean domain and
exactly-one-value structure.

Semantic property validation, including data-type/value-column matching,
units, numeric ranges and ENUM membership, shall remain
application-controlled.

---

## PS-411 Production Profile Value Foreign-Key Behaviour

**Classification: PHYSICAL DESIGN**

The foreign-key relationship:

    production_profile_value.production_profile_id
        → production_profile.production_profile_id

shall use:

    ON DELETE CASCADE

Every Production Profile Value shall belong to an existing Production
Profile.

A Production Profile Value has no independent meaning without its owning
Production Profile.

Therefore, deliberate deletion of a Production Profile shall also delete
its dependent Production Profile Value rows.

Orphan Production Profile Values shall not be permitted.

A Production Profile currently referenced by a Publication shall remain
protected from deletion by the applicable Publication foreign-key
restriction.

---

## PS-412 Production Profile Indexes

**Classification: PHYSICAL DESIGN**

The following constraints provide the principal required indexes:

    PRIMARY KEY (production_profile_id)
    UNIQUE (name)

and:

    PRIMARY KEY (production_profile_value_id)
    UNIQUE (production_profile_id, code)

Additional indexes shall not be introduced merely by habit.

Indexes shall be added where demonstrated application access patterns
justify them.

---

## PS-413 No Production Profile Version Foreign Keys

**Classification: SYSTEM-FIXED**

The database shall contain no references to:

    production_profile_version
    production_profile_version_id

Publication shall reference:

    production_profile.production_profile_id

Production Profile Values shall likewise reference:

    production_profile.production_profile_id

directly.

---

## PS-414 No ICC Profile Foreign Key

**Classification: SYSTEM-FIXED**

The database shall not require:

    icc_profile_id

or an:

    icc_profile

table.

Where an ICC resource is required, the Production Profile shall identify
the approved application-managed resource through controlled Profile
Values.

---

# 8.20 – Production Profile Persistence

## PS-415 Persistent Family Book Data

**Classification: FAMILY BOOK PERSISTENT DATA**

The following are persistent Family Book data:

    production_profile
    production_profile_value

They lie outside the replaceable genealogy boundary.

They shall therefore survive complete GEDCOM replacement.

---

## PS-416 Multiple Profiles Survive GEDCOM Replacement

**Classification: SYSTEM-FIXED**

A Family Book database may contain multiple reusable Production Profiles.

Complete GEDCOM replacement shall preserve all such Profiles and their
values.

For example:

    BEFORE GEDCOM REPLACEMENT

    Production Profiles
        ├── Development
        ├── Printer A
        └── Printer B

    Genealogy A

After successful replacement:

    Production Profiles
        ├── Development
        ├── Printer A
        └── Printer B

    Genealogy B

The production configuration remains intact.

---

## PS-417 Publication Selection Survives GEDCOM Replacement

**Classification: SYSTEM-FIXED**

Because the Publication itself survives complete GEDCOM replacement, its:

    production_profile_id

shall also remain unchanged unless the user explicitly selects another
Production Profile.

GEDCOM replacement shall not select a different Production Profile.

---

# Production Profile Physical Relationship Summary

The Version 1 Production Profile structure is:

    production_profile
    ──────────────────────────────────────
    PK  production_profile_id
    UQ  name

        description
        printer_name
        created_at
        updated_at

                1
                │
                │
                N
                ▼

    production_profile_value
    ──────────────────────────────────────
    PK  production_profile_value_id
    FK  production_profile_id
            → production_profile

        code
        property_group
        data_type
        unit

        value_boolean
        value_integer
        value_decimal
        value_text

        updated_at

    UQ (
        production_profile_id,
        code
    )

Publication selects:

    publication.production_profile_id
            │
            ▼
    production_profile.production_profile_id

There is no:

    production_profile_version
    icc_profile

and no:

    publication.production_profile_version_id

---

# Production Requirement Summary

Production Profile may define controlled requirements such as:

    PDF
    ├── PDF_STANDARD

    PAGE
    ├── FINISHED_WIDTH
    ├── FINISHED_HEIGHT
    └── MIXED_ORIENTATION_ALLOWED

    BLEED
    ├── BLEED_TOP
    ├── BLEED_RIGHT
    ├── BLEED_BOTTOM
    └── BLEED_LEFT

    MARKS
    └── PRINTER_MARKS

    COLOR
    ├── ICC_PROFILE_REFERENCE
    ├── ICC_PROFILE_CHECKSUM
    └── MAXIMUM_TOTAL_INK_COVERAGE

    IMAGE
    └── MINIMUM_IMAGE_DPI

    LINE
    └── MINIMUM_LINE_WIDTH

    TRANSPARENCY
    └── TRANSPARENCY_POLICY

    OVERPRINT
    └── OVERPRINT_POLICY

    FONT
    └── FONT_EMBEDDING_POLICY

    PREFLIGHT
    └── PREFLIGHT_PROFILE_REFERENCE

    APPROVAL
    └── HUMAN_APPROVAL_REQUIRED

The exact required property set for each approved Production Profile shall
be controlled by the applicable production specification and application
logic.

---

# Production Profile Responsibility Summary

The architectural boundaries are:

    THEME
      │
      └── visual design
              │
              ▼
       theme_property


    PRODUCTION PROFILE
      │
      └── technical requirements
              │
              ▼
       production_profile
       production_profile_value


    GENERATION
      │
      └── applies design and
          production requirements
              │
              ▼
        HTML / CSS / SVG
              │
              ▼
            Prince
              │
              ▼
             PDF


    VALIDATION / PREFLIGHT
      │
      └── compares actual output
        with required conditions
              │
              ▼
        production_finding
        detailed retained findings


    PRODUCTION ARTIFACT
      │
      └── identifies retained
          generated output

These responsibilities shall remain separate.

---

# Requirement Versus Result Example

Suppose the selected Production Profile contains:

    PDF_STANDARD
        = PDF/X-4

    BLEED_TOP
        = 3 mm

    BLEED_RIGHT
        = 3 mm

    BLEED_BOTTOM
        = 3 mm

    BLEED_LEFT
        = 3 mm

    MINIMUM_IMAGE_DPI
        = 300 dpi

These values mean:

    "The generated artifact is required to satisfy these conditions."

After generation, validation may observe:

    actual PDF standard
        = PDF/X-4 compliant

    actual BleedBox
        = correct

    lowest effective image resolution
        = 286 dpi

The result would therefore contain a validation failure because:

    286 < 300

The Production Profile remains:

    MINIMUM_IMAGE_DPI = 300

It shall not be changed to:

    286

merely because that was observed in the generated artifact.

---

## PS-418 Production Profile Physical Integrity Principle

**Classification: FROZEN PHYSICAL DESIGN**

Family Book Version 1 shall represent technical production configuration
using:

    production_profile
            +
    production_profile_value

The design deliberately avoids:

    Production Profile Version tables
    ICC resource tables
    duplicated explicit requirement columns
    generated-result storage within Production Profile configuration
    preflight-result storage within Production Profile configuration
    arbitrary unrestricted key/value configuration

while preserving:

    reusable Production Profiles
    controlled production-property codes
    typed values
    canonical units
    printer-specific requirements
    PDF requirements
    bleed requirements
    color/output-intent requirements
    image requirements
    line requirements
    transparency and overprint requirements
    font requirements
    preflight requirements
    human approval requirements

The Production Profile shall state what the output must satisfy.

The generated Production Artifact shall represent what was actually
produced.

Validation and preflight shall determine whether the produced artifact
satisfies the selected Production Profile.

This separation shall remain authoritative throughout Family Book Version
1.

---

# Chapter 9 – Production Artifact and Validation Physical Design

## PS-419 Purpose

**Classification: STAGE 2 REVISED**

This chapter defines the controlled Production Artifact and its separately retained technical evaluations, internal findings, external professional preflight runs, and human authorizations. The six Production Output persistence tables are `production_artifact`, `production_evaluation`, `production_finding`, `production_preflight_run`, `production_authorization`, and `production_artifact_event`. Readiness is derived, not stored as an independently editable artifact status. No Theme/Profile version tables or embedded PDF binary table are introduced.

---

## PS-420 Production Artifact Architecture

**Classification: STAGE 2 REVISED**

The controlled Production Output evidence architecture is `publication` → `production_artifact` → `production_evaluation` → `production_finding`, with independent `production_preflight_run` and `production_authorization` records referencing `production_artifact`. Each artifact has its own immutable PDF identity and generation evidence. External preflight evidence shall not be mislabeled as internal findings.

---

## PS-421 Artifact Historical Identity

**Classification: REQUIRED**

A Production Artifact is historical evidence of a particular generated
output.

Once created, its identity shall not be reused for a later generation.

Regeneration shall create a new Production Artifact.

Conceptually:

    Generation 1
        │
        ▼
    Artifact A

    Generation 2
        │
        ▼
    Artifact B

Artifact B shall not overwrite Artifact A merely because both were
generated from the same Publication.

---

# 9.1 – Production Artifact Table

## PS-422 Production Artifact Table

**Classification: REQUIRED**

The physical table name shall be:

    production_artifact

Each row shall represent one retained generated artifact associated with
the Publication.

The approved Version 1 artifact type shall be:

    PDF

The database shall restrict `artifact_type` to this approved Version 1
artifact-type vocabulary.

Additional artifact types may use the same physical table in a future
approved version, but shall require a controlled specification,
application and schema change.

---

## PS-423 Production Artifact Primary Key

**Classification: STAGE 2 REVISED**

`production_artifact_id INTEGER PRIMARY KEY` provides relational identity. It is referenced by `production_evaluation.production_artifact_id`, `production_preflight_run.production_artifact_id`, and `production_authorization.production_artifact_id`. Internal `production_finding` references `production_evaluation` rather than the artifact directly.

---

## PS-424 Publication Foreign Key

**Classification: REQUIRED**

Column:

    publication_id INTEGER NOT NULL

Reference:

    publication(publication_id)

Relationship:

    publication
         1
         │
         │
         N
    production_artifact

Every Production Artifact shall belong to exactly one Publication.

---

## PS-425 Artifact Type

**Classification: REQUIRED**

Column:

    artifact_type TEXT NOT NULL

Version 1 shall support the controlled artifact type:

    PDF

Additional artifact types shall require an approved application
requirement.

The database shall not be used to register arbitrary unrelated files as
Production Artifacts.

---

## PS-426 Artifact Purpose

**Classification: REQUIRED**

Column:

    artifact_purpose TEXT NOT NULL

Version 1 shall support the controlled purposes:

    PREVIEW
    DEVELOPMENT
    FINAL

The database shall restrict the value to the approved set.

Artifact purpose describes why the artifact was generated.

It does not by itself state whether the artifact is technically
press-ready.

---

## PS-427 Preview Artifact

**Classification: ARTIFACT PURPOSE**

A:

    PREVIEW

artifact is generated primarily for visual inspection during preparation
of the Family Book.

A Preview may intentionally omit or relax production requirements.

It shall not automatically be treated as press-ready.

---

## PS-428 Development Artifact

**Classification: ARTIFACT PURPOSE**

A:

    DEVELOPMENT

artifact is generated for development, technical testing, validation or
other controlled non-final purposes.

A Development artifact may undergo validation or preflight.

Its purpose remains distinct from final production output.

---

## PS-429 Final Artifact

**Classification: ARTIFACT PURPOSE**

A:

    FINAL

artifact is generated as a candidate for final production use.

`FINAL` means:

    intended final-production artifact

It does not automatically mean:

    technically compliant
    preflight passed
    human approved
    press-ready

Those conclusions shall be derived from the applicable Production Profile
requirements and artifact status.

---

# 9.2 – File Identity and Integrity

## PS-430 File Reference

**Classification: REQUIRED**

Column:

    file_reference TEXT NOT NULL

The file reference shall identify the retained artifact within the
application-managed storage system.

The database shall not store the PDF binary itself merely to maintain
artifact identity.

The exact file-reference format shall be controlled by the application.

---

## PS-431 Filename

**Classification: REQUIRED**

Column:

    filename TEXT NOT NULL

The original or application-assigned filename of the retained artifact
shall be stored for identification and operational use.

The filename shall not be treated as the sole artifact identity.

---

## PS-432 Artifact Checksum

**Classification: REQUIRED**

Column:

    checksum TEXT NOT NULL

The checksum shall identify the exact file bytes associated with the
Production Artifact record.

The application shall use one approved checksum algorithm consistently.

The checksum provides the integrity link between:

    artifact metadata
        and
    retained file bytes

---

## PS-433 Checksum Integrity Principle

**Classification: FROZEN DESIGN PRINCIPLE**

Validation, preflight and approval status apply only to the exact file
identified by the artifact checksum.

If the file bytes change:

    checksum changes

and previous validation, preflight or approval evidence shall not be
assumed to remain valid.

A modified PDF shall therefore be treated as a different generated
artifact rather than silently replacing the file associated with an
existing trusted artifact record.

---

## PS-434 File Size

**Classification: REQUIRED**

Column:

    file_size_bytes INTEGER NOT NULL

The value shall record the retained artifact file size in bytes.

The database shall enforce:

    file_size_bytes >= 0

The application shall determine and record the correct file size for the
retained artifact.

File size provides useful operational and integrity-supporting metadata.

It does not replace checksum verification.

---

## PS-435 File Storage Boundary

**Classification: SYSTEM-FIXED**

Production Artifact metadata belongs in SQLite.

The generated PDF file itself belongs to application-managed file storage.

Conceptually:

    SQLite
        │
        └── production_artifact
                │
                └── file_reference
                        │
                        ▼
                application-managed
                   artifact file

The database shall not depend on embedding large PDF binaries as ordinary
artifact rows.

---

# 9.3 – Generation Metadata

## PS-436 Generation Timestamp

**Classification: REQUIRED**

Column:

    generated_at TEXT NOT NULL

The timestamp shall record when the artifact was generated.

It shall use the application's standard machine-readable timestamp
representation.

The value represents artifact-generation time, not later validation,
preflight or approval time.

---

## PS-437 Renderer Name

**Classification: REQUIRED**

Column:

    renderer_name TEXT NOT NULL

The renderer used to generate the artifact shall be recorded.

For the approved Version 1 production architecture, this will normally
identify:

    Prince

The field is persisted because renderer identity may be relevant to
reproducibility and production diagnosis.

---

## PS-438 Renderer Version

**Classification: REQUIRED**

Column:

    renderer_version TEXT NOT NULL

The application shall record the renderer version used to generate the
artifact.

Two artifacts generated from apparently identical inputs may differ when
renderer versions differ.

Renderer version is therefore part of the artifact's generation evidence.

---

# 9.4 – Generation-State Snapshot

## PS-439 Generation-State Requirement

**Classification: REQUIRED**

Each Production Artifact shall preserve an immutable snapshot of the
output-affecting persistent configuration used to generate it.

This snapshot is required because current Family Book configuration may
change after artifact generation.

The snapshot shall be stored in:

    generation_state

with its schema identified by:

    generation_state_version

---

## PS-440 Why Generation State Is Required

**Classification: DESIGN PRINCIPLE**

The current:

    theme_property
    production_profile
    production_profile_value
    publication

records are mutable Family Book state.

For example, an artifact may be generated when:

    PERSON_BOX.PREFERRED_WIDTH = 45 mm
    BLEED_TOP                  = 3 mm

and the current configuration may later become:

    PERSON_BOX.PREFERRED_WIDTH = 48 mm
    BLEED_TOP                  = 5 mm

The historical artifact must continue to preserve evidence that its
generation used:

    45 mm
    3 mm

The current database configuration cannot provide that historical evidence
after it changes.

Therefore the artifact itself shall preserve the effective generation
state used at generation time.

---

## PS-441 Generation State Version

**Classification: REQUIRED**

Column:

    generation_state_version INTEGER NOT NULL

The value shall identify the schema/version used to interpret:

    generation_state

The initial approved format shall use:

    generation_state_version = 1

The database shall enforce:

    generation_state_version >= 1

Future changes to the generation-state structure shall increment the
version where compatibility requires it.

Interpretation of each supported generation-state version remains the
responsibility of the application.

The application shall retain the ability to interpret supported historical
generation-state versions.

---

## PS-442 Generation State

**Classification: REQUIRED**

Column:

    generation_state TEXT NOT NULL

The value shall contain an application-controlled canonical serialized
snapshot of the effective output-affecting configuration used for the
artifact.

Version 1 shall use canonical JSON.

The JSON shall be generated by the application.

It shall not be arbitrary user-authored JSON.

---

## PS-443 Generation State Scope

**Classification: REQUIRED**

The generation-state snapshot shall include the effective persistent
configuration required to understand or reproduce the artifact generation.

This shall include, as applicable:

- effective Theme Property values;
- selected Production Profile identity;
- effective Production Profile Values;
- relevant Publication generation settings;
- relevant Publication Content state or stable content representation;
- other persistent output-affecting configuration not otherwise immutable;
- applicable system-controlled generation options where necessary for
  reproducibility.

The snapshot shall contain effective values, not merely references to
mutable current-state rows.

---

## PS-444 Theme Snapshot

**Classification: REQUIRED**

The generation state shall preserve the effective Theme Property values
used for the artifact.

It shall not merely store references to:

    theme_property

because those rows may later change.

No separate:

    theme_version

or:

    production_artifact_theme_override

table is required.

The artifact's canonical generation-state snapshot provides the historical
Theme evidence.

---

## PS-445 Production Profile Snapshot

**Classification: REQUIRED**

The generation state shall preserve:

- the selected Production Profile identity; and
- the effective Production Profile Values used during generation.

It shall not depend solely on the current:

    production_profile
    production_profile_value

rows because those values may later change.

No:

    production_profile_version

table is required.

The artifact snapshot provides the historical production-requirement
evidence.

---

## PS-446 Publication State Snapshot

**Classification: REQUIRED WHERE OUTPUT-AFFECTING**

Publication configuration that affects generated output shall be captured
in the generation state where the current Publication row may later
change.

The snapshot shall preserve the effective value used for the artifact
rather than relying solely on current Publication state.

---

## PS-447 Publication Content and Reproducibility

**Classification: APPLICATION-ENFORCED**

Where mutable Publication Content affects the generated artifact, the
generation-state mechanism shall preserve sufficient historical evidence
to identify the content state used for generation.

The application may use a canonical content snapshot, stable digest or
another approved representation where appropriate.

The chosen representation shall be deterministic and sufficient for the
approved reproducibility and audit requirements.

---

## PS-448 Genealogy and Generation State

**Classification: SYSTEM-FIXED BOUNDARY**

The generation-state snapshot shall not be used as a replacement genealogy
database.

The authoritative current working genealogy remains:

    person
    family
    family_child

Where artifact reproducibility requires identification of the genealogy
state used during generation, the generation state may contain a stable
digest or other approved genealogy-state identifier.

It shall not duplicate the complete relational genealogy merely as an
artifact snapshot unless a future approved requirement explicitly requires
that behaviour.

---

## PS-449 Canonical JSON

**Classification: APPLICATION-ENFORCED**

The application shall generate `generation_state` using a deterministic
canonical JSON representation.

Equivalent effective generation state shall serialize consistently.

Canonicalization shall define, as necessary:

- object-key ordering;
- numeric representation;
- Boolean representation;
- null handling;
- unit representation; and
- string encoding.

This supports reliable comparison, diagnosis and future integrity
mechanisms.

---

## PS-450 Generation State Is Immutable

**Classification: REQUIRED**

Once the Production Artifact has been created successfully:

    generation_state_version
    generation_state

shall not be edited.

If generation inputs change and a new artifact is produced, the application
shall create:

    a new production_artifact row

with its own generation-state snapshot.

Historical generation state shall not be rewritten to match current
configuration.

---

# 9.5 – Validation Status

## PS-451 Validation Result

**Classification: STAGE 2 REVISED**

Internal technical compliance outcomes belong to `production_evaluation.evaluation_result` (`PASS`, `FAIL`, `NOT_EVALUATED`), not `production_artifact`.

---

## PS-452 Validation Meaning

**Classification: STAGE 2 RECONCILED**

Internal technical evaluation is performed by a named/versioned evaluator and recorded in `production_evaluation`. External professional preflight is independently recorded in `production_preflight_run`; neither result is stored as a mutable artifact column.

---

## PS-453 Validation Timestamp

**Classification: STAGE 2 REVISED**

Each internal evaluation records its timestamp in `production_evaluation.evaluated_at`.

---

## PS-454 Validation Findings

**Classification: STAGE 2 RECONCILED**

Detailed internal technical findings are stored in `production_finding` with mandatory `production_evaluation_id`. The evaluation stores its own aggregate result. No direct artifact finding foreign key or mutable artifact validation summary is permitted.

---

## PS-455 Validation Pass

**Classification: STAGE 2 RECONCILED**

`production_evaluation.evaluation_result=PASS` is permitted only when all applicable mandatory internal technical checks are evidenced and passed. Non-blocking warnings may be present; confirmed mandatory failures prohibit PASS.

---

## PS-456 Validation Failure

**Classification: STAGE 2 RECONCILED**

`production_evaluation.evaluation_result=FAIL` denotes a confirmed internal technical failure. Missing or inconclusive evidence is `NOT_EVALUATED`; the absence of findings does not establish PASS.

---

# 9.6 – Preflight Status

## PS-457 Preflight Result

**Classification: STAGE 2 RECONCILED**

External professional preflight is represented by a `production_preflight_run` associated with the exact artifact. It is required only where the effective production requirements require it; inapplicability is a derived `NOT_REQUIRED` condition and creates no fictitious run.

---

## PS-458 Preflight Meaning

**Classification: STAGE 2 RECONCILED**

A preflight run has separate `execution_status` (`PENDING`, `RUNNING`, `COMPLETED`, `FAILED`) and technical `preflight_result` (`PASS`, `FAIL`, `NOT_EVALUATED`). Only completed execution can establish PASS or FAIL.

---

## PS-459 Preflight Timestamp

**Classification: STAGE 2 RECONCILED**

The run records `executed_at` when execution begins. Completed runs retain immutable execution evidence and report checksum; later attempts insert new run records.

---

## PS-461 Preflight Tool Version

**Classification: STAGE 2 RECONCILED**

A preflight run with technical PASS/FAIL requires completed execution and controlled report/equivalent evidence. The report locator and SHA-256 checksum are bound to the run; unfinished or failed executions cannot establish technical PASS.

---

## PS-462 Preflight Findings

**Classification: STAGE 2 RECONCILED**

External professional preflight findings are retained in the immutable run report and identified through run ID, report checksum, and stable report-specific locator. They are not stored as internal `production_finding` records. The artifact has no mutable preflight summary column.

---

# 9.7 – Human Approval

## PS-463 Approval Status

**Classification: STAGE 2 REVISED**

Human approval, rejection, revocation and warning acceptance are historical `production_authorization` decisions; the artifact has no mutable approval status.

---

## PS-464 Approval Requirement Source

**Classification: STAGE 2 RECONCILED**

Human authorization applicability is derived from the effective Production Profile and controlling workflow. Where not required, `NOT_REQUIRED` is an applicability conclusion, not a fabricated approval record.

---

## PS-465 Approval Identity

**Classification: STAGE 2 RECONCILED**

A human decision is an append-only `production_authorization` record with exact artifact identity, decision type, accountable actor and role. Approval cannot override a confirmed mandatory technical failure.

---

## PS-466 Approval Timestamp

**Classification: STAGE 2 REVISED**

Human decisions are timestamped in `production_authorization.authorized_at` and retained historically.

---

## PS-467 Approval Notes

**Classification: STAGE 2 RECONCILED**

Human decision rationale is recorded as `production_authorization.decision_reason`, with optional `evidence_reference`; no mutable artifact `approval_notes` field is used.

---

## PS-468 Approval Applies to Exact Artifact

**Classification: STAGE 2 RECONCILED**

Human authorization binds to the exact registered artifact and its checksum. A new PDF checksum requires a new artifact identity and independent authorization. Revocation is a new authorization event referencing the original decision.

---

# 9.8 – Press-Ready Determination

## PS-469 Press-Ready Is Derived

**Classification: STAGE 2 REVISED**

Production Readiness is derived as `READY`, `NOT_READY`, or `NOT_EVALUATED`; it is never a manually editable artifact column.

---

## PS-470 Final Does Not Mean Press-Ready

**Classification: FROZEN DESIGN PRINCIPLE**

The following implication is invalid:

    artifact_purpose = FINAL
        therefore
    press-ready = true

A Final artifact is only a candidate for final production.

It must still satisfy the applicable technical and approval requirements.

---

## PS-471 Minimum Press-Ready Conditions

**Classification: STAGE 2 REVISED**

`READY` requires passing authoritative mandatory technical evidence, all required external preflight and human authorization, current authorized production selection, and verified SHA-256 integrity. A successful render or FINAL purpose alone does not imply readiness.

---

## PS-472 Failed Artifact Is Not Press-Ready

**Classification: STAGE 2 REVISED**

A confirmed blocking technical failure, rejection, or applicable approval revocation yields `NOT_READY`; incomplete mandatory evidence without a blocker yields `NOT_EVALUATED`.

---

## PS-473 File Integrity and Press-Ready Status

**Classification: STAGE 2 REVISED**

The exact retained PDF bytes shall be SHA-256 verified before delivery. A filename or Publication ID does not establish byte identity.

---

# 9.9 – Production Finding Table

## PS-474 Production Finding Table

**Classification: STAGE 2 REVISED**

`production_finding` records individual internal technical findings for a `production_evaluation`. External preflight retains distinct run/report provenance; external findings must not be silently reclassified as internal findings.

---

## PS-475 Production Finding Primary Key

**Classification: STAGE 2 RECONCILED**

Each internal finding references `production_evaluation` via mandatory foreign key. External preflight findings remain within controlled preflight report evidence. A finding shall not carry an ambiguous `finding_source` that mixes internal and external provenance.

---

## PS-476 Production Artifact Foreign Key

**Classification: STAGE 2 RECONCILED**

Each finding records a stable `requirement_code` from the effective requirement catalog and identifies the evaluated condition. Its parent evaluation identifies the exact artifact and evaluator.

---

## PS-477 Finding Source

**Classification: STAGE 2 RECONCILED**

Each finding records `evaluation_result` as `PASS`, `FAIL`, or `NOT_EVALUATED`; no legacy `NOT_RUN`/`PASSED`/`FAILED` vocabulary applies to this column.

---

## PS-478 Finding Severity

**Classification: STAGE 2 RECONCILED**

Each finding records severity (`INFO`, `WARNING`, `ERROR`) and explicit `is_blocking` (`0` or `1`). An authorization may accept only an applicable non-blocking warning, never a mandatory blocking failure.

---

## PS-479 Finding Code

**Classification: STAGE 2 RECONCILED**

Expected and observed conditions are retained on the finding where meaningful, with source/evidence provenance. A finding without measurable observation may record `NOT_EVALUATED` rather than an invented pass.

---

## PS-480 Finding Message

**Classification: STAGE 2 RECONCILED**

Each finding has an optional `page_or_location` and a mandatory explanatory `message`; evidence references retain traceability to the inspected PDF and its evaluator.

---

## PS-481 Finding Creation Timestamp

**Classification: STAGE 2 RECONCILED**

Finding evidence provenance and evaluator identity are preserved through the finding and its parent evaluation; external professional preflight has its own provider/run provenance.

---

## PS-482 Finding Detail Boundary

**Classification: STAGE 2 RECONCILED**

A finding belongs to exactly one evaluation; an evaluation belongs to exactly one artifact. Completed findings are immutable. Re-evaluation creates a new evaluation and new findings.

---

# 9.10 – Validation and Finding Consistency

## PS-483 Validation Finding Consistency

**Classification: STAGE 2 RECONCILED**

Historical findings are retained when subsequent evaluations, authorizations, or artifact events occur. They shall not be overwritten to simulate current state.

---

## PS-484 Preflight Finding Consistency

**Classification: STAGE 2 RECONCILED**

Referential integrity uses restrictive foreign keys from finding to evaluation and evaluation to artifact. Historical evidence is not automatically deleted by artifact lifecycle changes.

---

## PS-485 Warnings Do Not Necessarily Mean Failure

**Classification: STAGE 2 REVISED**

Nonblocking warnings need not prevent readiness. Where explicit warning acceptance is required, the authorization must identify the exact warning evidence; a free-text requirement alone is insufficient.

---

## PS-486 Errors and Pass Status

**Classification: STAGE 2 REVISED**

Unresolved mandatory blocking technical failures prevent `READY` and cannot be overridden by human authorization.

---

# 9.11 – Artifact Immutability and Regeneration

## PS-487 Generated Artifact Immutability

**Classification: REQUIRED**

Once a Production Artifact has been successfully registered, the following
historical identity fields shall be treated as immutable:

    publication_id
    artifact_type
    artifact_purpose
    file_reference
    filename
    checksum
    file_size_bytes
    generated_at
    renderer_name
    renderer_version
    generation_state_version
    generation_state

These fields describe what was generated.

They shall not be edited to make the row describe a different artifact.

---

## PS-488 Validation State May Progress

**Classification: STAGE 2 REVISED**

Repeated evaluation creates a new `production_evaluation` row and retains prior findings. Current authoritative evidence is selected by explicit application policy, not by overwriting history.

---

## PS-489 Regeneration Creates New Artifact

**Classification: FROZEN DESIGN PRINCIPLE**

Whenever the Publication is regenerated into a new retained file, the
application shall create a new:

    production_artifact

row.

This applies even when:

- the Publication is unchanged;
- the Theme is unchanged;
- the Production Profile is unchanged;
- the renderer version is unchanged; or
- the resulting filename is similar.

A generation event producing a separately retained artifact has its own
artifact identity.

---

## PS-490 No Artifact Replacement by Metadata Update

**Classification: SYSTEM-FIXED**

The application shall not implement regeneration by updating:

    checksum
    file_size_bytes
    generated_at
    generation_state

on an existing artifact row.

Doing so would destroy historical generation evidence.

A new artifact requires a new row.

---

# 9.12 – Configuration Changes After Generation

## PS-491 Theme Changes Do Not Rewrite Artifacts

**Classification: SYSTEM-FIXED**

Changing current:

    theme_property

values shall not modify historical:

    production_artifact.generation_state

Existing artifacts remain evidence of the Theme configuration used when
they were generated.

---

## PS-492 Production Profile Changes Do Not Rewrite Artifacts

**Classification: SYSTEM-FIXED**

Changing current:

    production_profile
    production_profile_value

shall not modify historical artifact generation state.

An existing artifact remains associated with the Production Profile
requirements captured at generation time.

---

## PS-493 Publication Changes Do Not Rewrite Artifacts

**Classification: SYSTEM-FIXED**

Changes to current Publication configuration or Publication Content shall
not rewrite historical Production Artifacts.

A later generation shall create a new artifact containing the new
effective generation state.

---

## PS-494 GEDCOM Replacement Does Not Rewrite Artifacts

**Classification: SYSTEM-FIXED**

A complete GEDCOM replacement shall not rewrite historical Production
Artifacts.

Existing artifacts remain historical evidence of output generated from the
previous working genealogy.

New output generated after successful replacement shall create new
Production Artifacts.

---

## PS-495 Historical Artifact Meaning After GEDCOM Replacement

**Classification: DESIGN PRINCIPLE**

Because Production Artifacts survive genealogy replacement, an older
artifact may represent a genealogy that is no longer the current working
genealogy.

This is intentional.

The artifact is historical output evidence.

It shall not be reinterpreted as though it were generated from the new
current genealogy.

---

# 9.13 – Artifact Deletion

## PS-496 Artifact Deletion Policy

**Classification: APPLICATION-ENFORCED**

Deletion of a Production Artifact is a deliberate destructive operation.

The application shall not automatically delete older artifacts merely
because a new artifact has been generated.

Retention and deletion shall follow the approved Family Book operational
policy.

---

## PS-497 Finding Deletion With Artifact

**Classification: STAGE 2 RECONCILED**

A `production_finding` row depends on its parent `production_evaluation`, which depends on `production_artifact`. All these historical references use restrictive deletion; no cascade deletion is permitted for registered production evidence.

---

## PS-498 File and Metadata Deletion Coordination

**Classification: STAGE 2 RECONCILED**

Registered PDF bytes, preflight reports, and associated metadata are retained under a controlled retention policy. Application file operations must verify checksums and shall not silently delete files or rows referenced by historical evaluation, authorization, or delivery evidence.

---

# 9.14 – Physical Table Definitions

## PS-499 Proposed `production_artifact` Table

**Classification: STAGE 2 RECONCILED**

The authoritative `production_artifact` column list is the Stage 2 Physical Table Schedule. It contains immutable registration and generation evidence only. Legacy validation, preflight, approval and press-ready columns are excluded.

---

## PS-500 Proposed `production_finding` Table

**Classification: STAGE 2 RECONCILED**

The authoritative `production_finding` column list is the Stage 2 Physical Table Schedule. Its mandatory parent is `production_evaluation`, not `production_artifact`. External preflight details are held in the controlled report.

---

# 9.15 – Database Constraints

## PS-501 Artifact Type Constraint

**Classification: PHYSICAL DESIGN**

The database shall restrict:

    artifact_type

to the approved Version 1 set:

    PDF

Additional values shall require controlled schema/application change.

---

## PS-502 Artifact Purpose Constraint

**Classification: PHYSICAL DESIGN**

The database shall restrict:

    artifact_purpose

to:

    PREVIEW
    DEVELOPMENT
    FINAL

---

## PS-503 Validation Result Constraint

**Classification: STAGE 2 REVISED**

`production_evaluation.evaluation_result` is restricted to `PASS`, `FAIL`, `NOT_EVALUATED`; the artifact-level validation CHECK is retired.

---

## PS-504 Preflight Result Constraint

**Classification: STAGE 2 REVISED**

`production_preflight_run.preflight_result` is restricted to `PASS`, `FAIL`, `NOT_EVALUATED`; execution state is separate.

---

## PS-505 Approval Status Constraint

**Classification: STAGE 2 REVISED**

`production_authorization.authorization_type` is restricted to `APPROVAL`, `REJECTION`, `REVOCATION`, `WARNING_ACCEPTANCE`; the artifact-level approval CHECK is retired.

---

## PS-506 Finding Source Constraint

**Classification: STAGE 2 REVISED**

Finding provenance is recorded explicitly for internal evaluations; external preflight evidence belongs to its run/report and must remain traceable.

---

## PS-507 Finding Severity Constraint

**Classification: PHYSICAL DESIGN**

The database shall restrict:

    severity

to:

    INFO
    WARNING
    ERROR

---

## PS-508 File Size Constraint

**Classification: PHYSICAL DESIGN**

The database shall enforce:

    file_size_bytes >= 0

A negative artifact file size is invalid.

---

## PS-509 Generation State Version Constraint

**Classification: PHYSICAL DESIGN**

The database shall enforce:

    generation_state_version >= 1

Interpretation of each supported generation-state version remains the
responsibility of the application.

---

# 9.16 – Referential Integrity

## PS-510 Publication Relationship

**Classification: STAGE 2 REVISED**

`production_artifact.publication_id` references `publication` with restrictive deletion; dependent evidence records also use restrictive foreign keys.

---

## PS-511 Production Finding Relationship

**Classification: STAGE 2 REVISED**

`production_finding.production_evaluation_id` references `production_evaluation`. The evaluation references the artifact; duplicate direct artifact association is not required.

---

## PS-512 No Theme Foreign Key

**Classification: SYSTEM-FIXED**

`production_artifact` shall not reference:

    theme
    theme_version
    theme_property

through a foreign key for historical generation identity.

The effective Theme values used for generation belong to the immutable:

    generation_state

snapshot.

---

## PS-513 No Production Profile Version Foreign Key

**Classification: SYSTEM-FIXED**

`production_artifact` shall not contain:

    production_profile_version_id

because Production Profile Versions are not part of Version 1.

Historical effective Production Profile values belong to:

    generation_state

---

## PS-514 No Artifact Theme Override Table

**Classification: SYSTEM-FIXED**

Version 1 shall not create:

    production_artifact_theme_override

Theme overrides are not part of the final Theme architecture.

The effective Theme configuration used by an artifact is captured directly
inside its immutable generation-state snapshot.

---

# 9.17 – Indexes

## PS-515 Production Artifact Indexes

**Classification: STAGE 2 REVISED**

Indexes shall support Publication-to-artifact lookup and artifact checksum, purpose, and generation-time retrieval as justified.

---

## PS-516 Production Finding Indexes

**Classification: STAGE 2 REVISED**

Indexes shall support evaluations by artifact, findings by evaluation, preflight runs by artifact, and authorization decisions by artifact.

---

# 9.18 – Generation Transaction Boundary

## PS-517 Artifact Registration

**Classification: STAGE 2 RECONCILED**

Controlled registration is explicit and atomic: verify a retained PDF exists, calculate SHA-256 and byte length, preserve generation state and renderer provenance, and insert an immutable `production_artifact` record. Failed registration does not produce a controlled artifact. Registration precedes evaluation or delivery.

---

## PS-518 Failed Generation

**Classification: APPLICATION PROCESSING**

A generation attempt that fails before producing a retained artifact shall
not create a normal successful:

    production_artifact

row merely to record that an attempt occurred.

Version 1 does not require a separate generation-attempt table.

Generation failures shall be handled through application logging and the
approved operational error mechanism.

---

## PS-519 Initial Validation State

**Classification: STAGE 2 REVISED**

Newly registered artifacts do not have fabricated completed evaluations. Readiness is derived as `NOT_EVALUATED` when mandatory evidence is absent and no blocking failure is known.

---

## PS-520 Initial Preflight State

**Classification: STAGE 2 REVISED**

When external preflight is required but incomplete, readiness remains `NOT_EVALUATED` absent a blocker. When legitimately `NOT_REQUIRED`, no fictitious run is created.

---

## PS-521 Initial Approval State

**Classification: STAGE 2 REVISED**

When human authorization is required but missing, readiness remains `NOT_EVALUATED` absent a blocker. When legitimately `NOT_REQUIRED`, no fictitious authorization is created.

---

# 9.19 – Production Artifact and Current Configuration

## PS-522 Current Configuration Is Not Historical Truth

**Classification: FROZEN DESIGN PRINCIPLE**

Current Family Book configuration describes:

    what would be used now

A Production Artifact describes:

    what was generated then

These concepts shall not be confused.

The current values in:

    publication
    publication_content
    theme_property
    production_profile
    production_profile_value

may differ from those used to generate an older artifact.

Historical interpretation shall therefore use the artifact's immutable
generation evidence rather than assuming current configuration was used.

---

## PS-523 Artifact Reproduction

**Classification: APPLICATION CAPABILITY BOUNDARY**

The generation-state snapshot shall provide sufficient controlled
configuration evidence for the approved level of artifact diagnosis and
reproduction.

Exact byte-for-byte reproduction may additionally depend on:

- renderer version;
- font resources;
- ICC resources;
- application version;
- operating environment;
- source genealogy state; and
- other external dependencies.

The database shall not falsely claim byte-for-byte reproducibility merely
because a generation-state snapshot exists.

---

## PS-524 External Resource Identification

**Classification: APPLICATION-ENFORCED**

Where generation depends on external controlled resources such as:

- fonts;
- ICC profiles;
- preflight profiles; or
- other approved generation resources,

the generation state shall preserve sufficient resource identification
where necessary to understand the artifact's generation context.

The actual external resource binaries need not be duplicated into SQLite.

---

# 9.20 – Frozen Artifact Architecture

## PS-525 Production Artifact Physical Integrity Principle

**Classification: STAGE 2 REVISED**

The approved Version 1 Production Output evidence model comprises `production_artifact`, `production_evaluation`, `production_finding`, `production_preflight_run`, `production_authorization`, and `production_artifact_event`. The former exactly-two-table freeze is superseded. No Theme/Profile version tables, arbitrary Theme override tables, or embedded PDF binaries are introduced. Historical evidence and exact artifact identity are preserved.

---

# Stage 2 — Authoritative Production Output Physical Table Schedule

This schedule implements the approved separation of controlled artifact identity, internal evaluations and findings, external professional preflight, and human authorization. It supersedes only the legacy physical output table structures identified by PS-499 and PS-500. Detailed SQLite DDL remains in FB-1100.

### `production_artifact` Physical Definition

| Column | Type | Constraint / meaning |
|---|---|---|
| `production_artifact_id` | INTEGER | PRIMARY KEY |
| `publication_id` | INTEGER | NOT NULL, FK → `publication`, ON DELETE RESTRICT |
| `artifact_type` | TEXT | NOT NULL, `PDF` |
| `artifact_purpose` | TEXT | NOT NULL, `PREVIEW`, `DEVELOPMENT`, `FINAL` |
| `file_reference` | TEXT | NOT NULL; exact retained-file locator |
| `filename` | TEXT | NOT NULL; descriptive only |
| `checksum` | TEXT | NOT NULL; 64 hexadecimal characters, SHA-256 of actual PDF bytes |
| `file_size_bytes` | INTEGER | NOT NULL, greater than zero for a registered PDF |
| `generated_at` | TEXT | NOT NULL; ISO-8601 timestamp |
| `renderer_name` | TEXT | NOT NULL |
| `renderer_version` | TEXT | NOT NULL |
| `generation_state_version` | INTEGER | NOT NULL, ≥ 1 |
| `generation_state` | TEXT | NOT NULL; serialized immutable effective generation state |

`validation_result`, `validated_at`, `preflight_result`, `preflight_at`, `preflight_tool`, `preflight_tool_version`, `approval_status`, `approval_identity`, `approval_at`, and `approval_notes` are **not** artifact-identity columns. They are superseded by separately retained evaluation, preflight, and authorization evidence. `READY` is not a manually maintained column in this table.

Artifact lifecycle designations (current master, delivered, superseded, archived) are distinct from readiness. Their durable, append-only event history is stored in `production_artifact_event`; events must not mutate immutable PDF identity or overwrite evidence. `FINAL` describes generation purpose, not technical readiness.

### `production_evaluation` Physical Definition

Each internal compliance evaluation is a separately identifiable historical record.

| Column | Type | Constraint / meaning |
|---|---|---|
| `production_evaluation_id` | INTEGER | PRIMARY KEY |
| `production_artifact_id` | INTEGER | NOT NULL, FK → `production_artifact`, ON DELETE RESTRICT |
| `evaluation_result` | TEXT | NOT NULL, `PASS`, `FAIL`, `NOT_EVALUATED` |
| `evaluator_name` | TEXT | NOT NULL |
| `evaluator_version` | TEXT | NOT NULL |
| `evaluated_at` | TEXT | NOT NULL; ISO-8601 timestamp |
| `requirements_reference` | TEXT | NOT NULL; effective requirement set/profile identity |
| `evidence_reference` | TEXT | nullable; retained evaluation report/reference |

Each evaluation refers to the exact artifact, and its individual findings reference this evaluation. Re-evaluation inserts another record; completed evaluations and their findings are not overwritten. The application determines which evaluation is authoritative for the current applicable requirement set; chronological recency alone does not override an incompatible or incomplete evaluation. A `PASS` result must be supported by complete applicable technical evidence, not simply the absence of failures.

### `production_finding` Physical Definition

| Column | Type | Constraint / meaning |
|---|---|---|
| `production_finding_id` | INTEGER | PRIMARY KEY |
| `production_evaluation_id` | INTEGER | NOT NULL, FK → `production_evaluation`, ON DELETE RESTRICT |
| `requirement_code` | TEXT | NOT NULL; stable requirement/property code |
| `evaluation_result` | TEXT | NOT NULL, `PASS`, `FAIL`, `NOT_EVALUATED` |
| `severity` | TEXT | NOT NULL, `INFO`, `WARNING`, `ERROR` |
| `is_blocking` | INTEGER | NOT NULL, 0 or 1 |
| `expected_condition` | TEXT | nullable where not meaningful |
| `observed_condition` | TEXT | nullable when not measurable |
| `evidence_reference` | TEXT | nullable; source/report/inspection evidence |
| `evidence_provenance` | TEXT | NOT NULL; mechanism and authority |
| `page_or_location` | TEXT | nullable |
| `message` | TEXT | NOT NULL |
| `created_at` | TEXT | NOT NULL; ISO-8601 timestamp |

The finding's artifact is determined through its parent evaluation; no redundant artifact FK is required. Findings capture observable facts, their applicable requirements, and whether failures block readiness. `NOT_EVALUATED` records missing/inconclusive evidence rather than manufacturing a `PASS`. External professional preflight reports remain represented by `production_preflight_run` and are not misclassified as internal evaluation runs. If individual external findings are normalized for dashboard display, their source and run provenance must be preserved without conflating the two lifecycles.

### `production_preflight_run` Physical Definition

External professional preflight is conditional on applicable Production Profile, printer, or mandatory workflow requirements. Legitimately `NOT_REQUIRED` does not create a fictitious run. Multiple runs against the same artifact are retained independently.

| Column | Type | Constraint / meaning |
|---|---|---|
| `production_preflight_run_id` | INTEGER | PRIMARY KEY |
| `production_artifact_id` | INTEGER | NOT NULL, FK → `production_artifact`, ON DELETE RESTRICT |
| `preflight_provider` | TEXT | provider/tool identity, required when execution begins |
| `preflight_version` | TEXT | tool version, where available |
| `preflight_profile_reference` | TEXT | exact applied profile, where applicable |
| `execution_status` | TEXT | NOT NULL, `PENDING`, `RUNNING`, `COMPLETED`, `FAILED` |
| `preflight_result` | TEXT | NOT NULL, `PASS`, `FAIL`, `NOT_EVALUATED` |
| `executed_at` | TEXT | execution time, populated when execution begins |
| `report_reference` | TEXT | retained report locator; required for completed runs |
| `report_checksum` | TEXT | SHA-256 of retained report; required for completed runs |

`execution_status=FAILED` means the process failed to complete; `preflight_result=FAIL` means a completed process established technical noncompliance. `PASS` or `FAIL` technical outcomes require `COMPLETED`; incomplete or failed execution cannot establish a passing technical result. Operational `PENDING`/`RUNNING` records may transition until completion; final execution evidence is immutable. A new attempt creates a new run. The report must be bound to the exact PDF SHA-256 and any supporting findings must retain report provenance. Where a tool provides no report, a controlled equivalent evidence artifact must be defined before its result can authorize readiness; this is a workflow decision, not permission to fabricate a report.

### `production_authorization` Physical Definition

Human approval and warning acceptance are conditional, auditable decisions for the exact controlled artifact. They are not technical measurements and cannot override a confirmed mandatory technical failure.

| Column | Type | Constraint / meaning |
|---|---|---|
| `production_authorization_id` | INTEGER | PRIMARY KEY |
| `production_artifact_id` | INTEGER | NOT NULL, FK → `production_artifact`, ON DELETE RESTRICT |
| `authorization_type` | TEXT | NOT NULL, `APPROVAL`, `REJECTION`, `REVOCATION`, `WARNING_ACCEPTANCE` |
| `authorization_requirement` | TEXT | NOT NULL; applicable requirement or warning reference |
| `authorized_by` | TEXT | NOT NULL; person identity |
| `authorized_role` | TEXT | NOT NULL; applicable authority/role |
| `authorized_at` | TEXT | NOT NULL; ISO-8601 timestamp |
| `decision_reason` | TEXT | nullable; required by workflow for revocation/warning acceptance where applicable |
| `evidence_reference` | TEXT | nullable |
| `related_authorization_id` | INTEGER | nullable, FK → `production_authorization`, ON DELETE RESTRICT; required for `REVOCATION` |
| `warning_finding_id` | INTEGER | nullable, FK → `production_finding`, ON DELETE RESTRICT; internal warning target |
| `warning_preflight_run_id` | INTEGER | nullable, FK → `production_preflight_run`, ON DELETE RESTRICT; external warning target |
| `warning_report_checksum` | TEXT | nullable; exact 64-character SHA-256 of external report |
| `warning_report_locator` | TEXT | nullable; stable warning locator within external report |

Revocation creates a new record referencing the prior authorization rather than rewriting it. Application validation must ensure referenced authorization belongs to the same artifact and is a valid target. For `WARNING_ACCEPTANCE`, exactly one target mode is required: (a) `warning_finding_id` alone, or (b) all three external fields `warning_preflight_run_id`, `warning_report_checksum`, and `warning_report_locator`. For other authorization types, all warning-target fields are NULL. The target must belong to the same artifact, be a non-blocking warning, and remain applicable to the selected authoritative evaluation/run; enforce cross-table conditions with triggers or application transaction validation. An external locator must be stable and unique within the controlled report. Revocation must reference a prior authorization for the same artifact and cannot silently erase it. Authorization does not transfer to new PDF bytes. Human authorization is `NOT_REQUIRED` when legitimately inapplicable; this is a derived applicability determination, not a fabricated decision.


### `production_artifact_event` Physical Definition

Lifecycle is recorded as append-only events independently of technical compliance and human authorization. This is the sixth Production Output persistence table; it is not an additional compliance-evidence table.

| Column | Type | Constraint / meaning |
|---|---|---|
| `production_artifact_event_id` | INTEGER | PRIMARY KEY |
| `production_artifact_id` | INTEGER | NOT NULL, FK → `production_artifact`, ON DELETE RESTRICT |
| `event_type` | TEXT | NOT NULL; `SELECT_CURRENT_MASTER`, `SUPERSEDE`, `ARCHIVE`, `DELIVER` |
| `event_at` | TEXT | NOT NULL; ISO-8601 timestamp |
| `actor_identity` | TEXT | NOT NULL; accountable person/service identity |
| `event_reason` | TEXT | nullable; required for supersession or archival by workflow policy |
| `artifact_checksum` | TEXT | NOT NULL; SHA-256 verified at event time; must match registered artifact checksum |
| `related_artifact_id` | INTEGER | nullable, FK → `production_artifact`, ON DELETE RESTRICT; replacement/superseding artifact when relevant |
| `delivery_reference` | TEXT | nullable; required for `DELIVER`, identifies destination/transmission record |
| `readiness_evidence_reference` | TEXT | nullable; required for `DELIVER`, identifies authoritative readiness evidence snapshot |

No event may change PDF bytes, overwrite another event, or delete historical events. `SELECT_CURRENT_MASTER` establishes the current selection within the publication scope; the latest valid selection event in monotonically increasing event-ID order is authoritative. Selection of a new artifact implicitly ends the previous current selection for that publication and may additionally record `SUPERSEDE` for its predecessor. Application transaction validation shall enforce serialized selection and delivery per publication. `SUPERSEDE` records a transition and its successor where applicable; `ARCHIVE` does not imply deletion. `DELIVER` is permitted only for the currently selected artifact with derived `READY`, valid current evidence, and a freshly verified matching SHA-256. A subsequent revocation or evaluation does not rewrite past delivery evidence. Event histories are ordered by event identifier with timestamps retained as audit evidence; transaction isolation is required for concurrent selection/delivery.

### Evidence relationships and implementation conditions

- `production_finding` belongs to exactly one internal `production_evaluation`; each evaluation belongs to one immutable `production_artifact`.
- `production_preflight_run` belongs to the exact artifact. Its report and checksum preserve external findings without falsely labeling them internal. If detailed external findings are required as independently queryable rows, their storage needs a separately approved binding design; the retained report is the authoritative source in this version.
- `production_authorization` belongs to the exact artifact. `related_authorization_id` links revocations to previous decisions for the same artifact; this same-artifact rule needs application validation or SQLite triggers.
- Warning acceptance must reference specific nonblocking evidence, not merely a generic code. Until a stable warning identifier or explicit evidence binding is defined, warning acceptance cannot independently satisfy a required authorization condition.
- Current-master selection, supersession, archival, and delivery are recorded as immutable `production_artifact_event` records; `DELIVER` requires readiness and checksum verification at the time of the event.
- Current authoritative evaluation selection must be deterministic, documented, and must not mutate completed evaluation history.
- Foreign keys require SQLite `PRAGMA foreign_keys=ON`; `CHECK` can enforce enumerations and numeric ranges, while immutability, hash verification, cross-record consistency, and coordinated file retention require triggers/application services.

---

# Stage 2 — Evidence Traceability and Lifecycle Qualification

## External professional preflight evidence

In Version 1, `production_preflight_run` and its retained, SHA-256-verified report are the authoritative external preflight evidence. Detailed external findings are not stored as internal `production_finding` rows. A dashboard may display externally extracted findings only when it retains run/report provenance and clearly identifies them as external. An external `PASS` requires a completed run with a retained controlled report or equivalent approved evidence.

## Exact warning-acceptance binding

`production_authorization` stores either an internal `warning_finding_id`, or the combination of `warning_preflight_run_id`, `warning_report_checksum`, and `warning_report_locator`. A `CHECK` can enforce exactly one complete target mode for `WARNING_ACCEPTANCE`; a trigger/application transaction must verify same-artifact ownership, non-blocking severity, applicability to authoritative evidence, and external checksum equality. Authorization without exact evidence binding cannot satisfy readiness.

## Artifact lifecycle and delivery

`production_artifact_event` durably records `SELECT_CURRENT_MASTER`, `SUPERSEDE`, `ARCHIVE`, and `DELIVER`. Current selection is derived from ordered events within the publication scope, not from `artifact_purpose='FINAL'` or a mutable readiness flag. `DELIVER` requires derived `READY`, current-master selection, exact artifact hash verification, and a retained delivery reference. Historical events are never overwritten.

## Authoritative evidence selection

A new internal evaluation or preflight run never deletes previous evidence. For each artifact and effective requirement reference, authoritative evidence is the most recent **completed and applicable** evaluation/run in monotonically increasing row-ID order. A later completed FAIL overrides an earlier PASS; an incomplete/failed execution never establishes PASS and, when required, prevents READY pending completion. A later `NOT_EVALUATED` evaluation prevents READY. All current revocations and rejections are applied after evidence selection. Requirement-set changes require fresh applicable evaluation; prior PASS under a different requirements reference cannot satisfy readiness. Every readiness decision retains references to the selected evidence and requirement context. No timestamp alone is used as the authoritative tiebreaker.

---

# Complete Version 1 Physical Table Set

The Family Book Version 1 database physical model consists of exactly
fifteen application-data tables:

    GENEALOGY / IMPORT
    ──────────────────────────────────────
    1. import
    2. person
    3. family
    4. family_child


    PUBLICATION
    ──────────────────────────────────────
    5. publication
    6. publication_content


    THEME
    ──────────────────────────────────────
    7. theme_property


    PRODUCTION CONFIGURATION
    ──────────────────────────────────────
    8. production_profile
    9. production_profile_value


    PRODUCTION OUTPUT
    ──────────────────────────────────────
    10. production_artifact
    11. production_evaluation
    12. production_finding
    13. production_preflight_run
    14. production_authorization
    15. production_artifact_event

The principal relationships are:

    person
      ▲
      │
      │
    family
      │
      └──────── family_child
                     │
                     ▼
                   person


    publication
         │
         ├──────── production_profile
         │                 │
         │                 ▼
         │        production_profile_value
         │
         ├──────── publication_content
         │
         └──────── production_artifact
                           ├──────── production_evaluation
                           │                    │
                           │                    ▼
                           │           production_finding
                           ├──────── production_preflight_run
                           ├──────── production_authorization
                           └──────── production_artifact_event


    theme_property
         │
         └── current Family Book Theme
             used by publication generation


The current Family Book state is therefore composed from:

    working genealogy
            +
    Publication
            +
    Publication Content
            +
    current Theme
            +
    selected Production Profile
            │
            ▼
      generation process
            │
            ▼
    Controlled Production Artifact
            │
            ├── Internal Evaluation and Findings
            ├── External Preflight Run and Report
            ├── Human Authorization
            └── Lifecycle Events and Derived Readiness


The genealogy replacement boundary remains:

    REPLACEABLE
    ─────────────────
    import
    person
    family
    family_child


    PERSISTENT
    ─────────────────
    publication
    publication_content
    theme_property
    production_profile
    production_profile_value
    production_artifact
    production_evaluation
    production_finding
    production_preflight_run
    production_authorization
    production_artifact_event


A complete GEDCOM replacement therefore replaces the current working
genealogy without destroying:

- Publication configuration;
- authored Publication Content;
- Theme configuration;
- reusable Production Profiles;
- historical Production Artifacts; or
- associated evaluations, findings, preflight runs, authorizations, or lifecycle events.

---

# Final Physical Architecture Principle

The Version 1 physical database shall remain deliberately small.

Tables shall exist for durable application concepts and required
relationships.

Tables shall not be introduced merely to represent:

- generated geometry;
- temporary import state;
- current UI state;
- Theme Versions;
- Production Profile Versions;
- generated CSS;
- generated SVG;
- PDF internals;
- transient validation processing; or
- unnecessary configuration layers.

The fifteen-table physical architecture provides the required persistence boundaries:

    genealogy
    publication
    presentation
    production requirements
    generated artifacts
    validation evidence

without turning Family Book into a general-purpose publishing,
version-management or workflow-management platform.

---

## Stage 2 Finalization and Implementation Boundary

The approved physical design contains **15 application-data tables**, including six Production Output tables. The Stage 2 physical table schedule is authoritative over historical explanatory text. FB-1100 shall implement the listed columns, foreign keys, enumerations, restrictive deletion, append-only records, and transaction-level checks. Application services shall enforce SHA-256 integrity, same-artifact warning bindings, valid revocation targets, current-master selection, and readiness-at-delivery. Those are specified behavioral constraints, not claims that SQLite `CHECK` alone can inspect external files or enforce cross-table facts.

**Design status: reconciled and ready for FB-1100 DDL translation.** No application database or repository file has been modified by this review artifact.
