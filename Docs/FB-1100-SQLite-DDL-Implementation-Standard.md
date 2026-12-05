# FB-1100 — SQLite DDL Implementation Standard

**Document ID:** FB-1100

**Title:** SQLite DDL Implementation Standard

**Status:** Draft

**Version:** 1.0

**Applies To:** Family Book Version 1

---

# 1. Purpose

## FB-001 Purpose

**Classification: IMPLEMENTATION STANDARD**

This document defines the implementation standards governing the
translation of the approved Family Book Version 1 physical database
architecture into executable SQLite Data Definition Language (DDL).

The purpose of this document is to ensure that every executable SQL schema
is produced in a consistent, reproducible and implementation-independent
manner while preserving complete conformity with the approved physical
database architecture.

This document governs the implementation of:

- SQLite table definitions;
- SQLite data types;
- primary-key implementation;
- foreign-key implementation;
- referential actions;
- uniqueness constraints;
- SQLite CHECK constraints;
- index implementation;
- schema creation order;
- schema verification; and
- related implementation conventions.

---

## FB-002 Relationship to FB-1000

**Classification: IMPLEMENTATION STANDARD**

FB-1000 remains the authoritative specification of the Version 1 physical
database architecture.

FB-1100 shall not redefine:

- database architecture;
- tables;
- columns;
- relationships;
- data types;
- physical responsibilities;
- business rules; or
- implementation boundaries.

FB-1100 specifies only how the approved physical design shall be expressed
as executable SQLite DDL.

Where any apparent conflict exists between executable SQL and FB-1000, the
approved FB-1000 specification shall be considered authoritative.

---

## FB-003 Translation Principle

**Classification: SYSTEM-FIXED**

The executable SQLite schema shall be a faithful translation of the
approved physical database specification.

Implementation shall not introduce:

- additional tables;
- additional columns;
- alternative relationships;
- additional foreign keys;
- additional uniqueness constraints;
- speculative indexes;
- speculative CHECK constraints; or
- implementation-driven redesign.

Likewise, implementation shall not omit any structural requirement
explicitly defined by FB-1000.

The role of implementation is translation rather than redesign.

---

## FB-004 Scope

**Classification: IMPLEMENTATION STANDARD**

This document governs only the executable SQLite implementation of the
approved Version 1 physical database schema.

It applies to:

- schema.sql;
- SQLite CREATE TABLE statements;
- SQLite CREATE INDEX statements;
- automated schema verification;
- structural implementation testing; and
- related implementation artefacts.

This document does not govern:

- application logic;
- import processing;
- genealogy algorithms;
- publication generation;
- renderer implementation;
- production workflow; or
- user-interface behaviour.

Those responsibilities remain governed by their respective Family Book
specifications.

---

## FB-005 Implementation Authority

**Classification: SYSTEM-FIXED**

No implementation convenience shall justify deviation from the approved
Version 1 physical database architecture.

Where implementation difficulty appears to conflict with the approved
architecture, the implementation shall be reviewed before any architectural
change is considered.

Architectural change shall require controlled specification revision.

Implementation shall not redefine the approved architecture.

---

## FB-006 Reproducible Schema Principle

**Classification: SYSTEM-FIXED**

Creation of the Version 1 SQLite database shall be deterministic.

Executing the approved schema implementation against an empty SQLite
database shall always produce the same structural database.

The resulting database shall contain:

- identical tables;
- identical columns;
- identical SQLite data types;
- identical primary keys;
- identical foreign keys;
- identical CHECK constraints;
- identical uniqueness constraints;
- identical indexes; and
- identical referential actions.

Implementation shall therefore be reproducible across all supported
Version 1 environments.

---

## FB-007 Document Objective

**Classification: IMPLEMENTATION STANDARD**

Completion of this document shall permit implementation of the executable
SQLite schema without requiring additional architectural decisions.

Once FB-1100 has been approved, implementation of the Version 1 database
shall become a controlled engineering activity rather than a database
design activity.

# 2. Implementation Philosophy

## FB-008 Architecture Before Implementation

**Classification: SYSTEM-FIXED**

Implementation shall always follow approved architecture.

The executable SQLite schema shall be produced only after the relevant
architectural specifications have been approved.

Implementation shall not be used to discover database architecture.

Implementation shall express approved architecture.

---

## FB-009 Translation Rather Than Design

**Classification: SYSTEM-FIXED**

Construction of the executable SQLite schema shall be treated as a
translation activity.

The implementation process shall translate approved physical database
specifications into executable SQLite DDL without introducing additional
database design decisions.

Where implementation reveals uncertainty, the applicable specification
shall be reviewed.

Implementation shall not resolve architectural uncertainty through
developer judgement alone.

---

## FB-010 Specification Authority

**Classification: SYSTEM-FIXED**

The Family Book specification hierarchy shall remain authoritative
throughout implementation.

Implementation shall follow the approved specification hierarchy:

    FB-0600
        Logical Database Design

            │

            ▼

    FB-1000
        Physical Database Schema

            │

            ▼

    FB-1100
        SQLite DDL Implementation Standard

            │

            ▼

    Executable SQLite DDL

Each layer shall implement the decisions established by the layer above.

Lower layers shall not redefine higher layers.

---

## FB-011 Controlled Evolution

**Classification: SYSTEM-FIXED**

Changes to the executable SQLite schema shall originate from controlled
specification changes rather than implementation convenience.

Where a genuine defect is discovered:

1. the specification shall be reviewed;
2. the architectural impact shall be evaluated;
3. the specification shall be revised where approved; and
4. implementation shall then be updated accordingly.

Implementation shall not become the authoritative source of database
architecture.

---

## FB-012 Deterministic Engineering

**Classification: IMPLEMENTATION STANDARD**

Implementation of the SQLite schema shall be deterministic.

Equivalent inputs shall always produce equivalent executable SQL.

Equivalent executable SQL shall always produce equivalent database
structures.

The implementation process shall therefore avoid implementation choices
that introduce unnecessary variability or ambiguity.

---

## FB-013 Single Source of Truth

**Classification: SYSTEM-FIXED**

For every structural database concept there shall be one authoritative
definition.

For example:

- logical entities belong to FB-0600;
- physical tables belong to FB-1000;
- SQLite implementation conventions belong to FB-1100; and
- executable SQL belongs to the implementation artefacts.

No structural rule shall intentionally exist in multiple inconsistent
forms.

---

## FB-014 Separation of Architecture and Implementation

**Classification: SYSTEM-FIXED**

Architectural specifications define what the database shall be.

Implementation standards define how the approved architecture shall be
expressed.

Executable SQL implements those standards.

These responsibilities shall remain separate throughout Version 1.

Maintaining this separation permits future implementation for additional
database platforms without redesigning the approved database architecture.

---

## FB-015 Reproducible Engineering

**Classification: IMPLEMENTATION STANDARD**

The complete SQLite schema shall be reproducible from the approved
specifications.

Any qualified developer following the approved implementation standards
shall be capable of producing an equivalent executable schema.

Implementation shall therefore minimise undocumented conventions,
personal preferences and implementation-specific assumptions.

---

## FB-016 Readability as an Engineering Requirement

**Classification: IMPLEMENTATION STANDARD**

Executable SQL shall be written for both the SQLite engine and human
review.

Schema definitions shall therefore emphasise:

- consistency;
- clarity;
- deterministic organisation;
- logical grouping;
- stable formatting; and
- ease of specification review.

Readability shall be treated as an engineering requirement rather than a
purely stylistic preference.

---

## FB-017 Future Portability

**Classification: SYSTEM-FIXED**

The approved Version 1 database architecture is intentionally independent
of any particular relational database management system.

FB-1100 defines the implementation of that architecture for SQLite.

Future implementation standards for additional database systems may be
produced without requiring redesign of the approved logical or physical
database architecture.

Implementation-specific decisions shall therefore remain isolated within
their respective implementation standards.

# 3. SQLite Platform Standard

## FB-018 SQLite Platform

**Classification: IMPLEMENTATION STANDARD**

Family Book Version 1 shall use SQLite as its relational database
management system.

The executable schema defined by this document shall target SQLite and
shall use only SQLite features approved for Version 1.

Implementation shall not depend upon behaviour specific to another
database management system.

---

## FB-019 Supported SQLite Version

**Classification: IMPLEMENTATION STANDARD**

The executable schema shall target a supported SQLite release that
implements the SQL features required by the approved Version 1 physical
database architecture.

The implementation shall rely only upon SQLite functionality that is
available in the approved deployment environment.

Introduction of newer SQLite features shall require verification that they
remain compatible with the approved Version 1 implementation baseline.

---

## FB-020 Required SQLite Features

**Classification: IMPLEMENTATION STANDARD**

The executable schema may rely upon the following SQLite capabilities:

- INTEGER PRIMARY KEY;
- FOREIGN KEY constraints;
- CHECK constraints;
- UNIQUE constraints;
- CREATE INDEX;
- NULL handling;
- standard SQLite transaction support; and
- supported SQLite scalar expressions used by approved CHECK constraints.

Implementation shall not depend upon experimental or unsupported SQLite
extensions.

---

## FB-021 Foreign-Key Enforcement

**Classification: REQUIRED**

SQLite foreign-key enforcement shall be enabled whenever the Family Book
database is created or accessed.

Implementation shall therefore execute:

    PRAGMA foreign_keys = ON;

before schema creation and during normal database operation.

The approved Version 1 referential integrity model depends upon active
foreign-key enforcement.

---

## FB-022 SQLite Feature Boundary

**Classification: SYSTEM-FIXED**

The Version 1 schema shall not require:

- stored procedures;
- server-side procedural languages;
- database users or roles;
- table inheritance;
- materialized views;
- proprietary database extensions; or
- database-specific object types unavailable in SQLite.

Application functionality shall remain implemented by the Family Book
application rather than by database-specific features.

---

## FB-023 SQL Standard Preference

**Classification: IMPLEMENTATION STANDARD**

Where practical, executable SQL shall favour portable SQL constructs over
SQLite-specific syntax.

SQLite-specific behaviour shall be used only where required by the
approved Version 1 implementation.

This principle assists future implementation for additional relational
database management systems.

---

## FB-024 Database File

**Classification: IMPLEMENTATION STANDARD**

The executable schema shall create a single SQLite database representing
the current Version 1 Family Book working database.

The implementation standard does not prescribe deployment-specific file
locations.

Creation, backup and lifecycle management of the SQLite database file are
operational responsibilities outside the scope of this document.

---

## FB-025 Runtime Configuration Boundary

**Classification: SYSTEM-FIXED**

Runtime database configuration shall remain separate from schema
definition.

Operational settings such as:

- journal mode;
- synchronous mode;
- cache size;
- temporary storage;
- memory configuration; and
- other deployment-specific PRAGMA settings

shall not be embedded within the executable schema solely for
implementation convenience.

Such settings belong to deployment and operational documentation rather
than the structural database definition.

---

## FB-026 Platform Independence Principle

**Classification: SYSTEM-FIXED**

The approved Version 1 logical and physical database architecture shall
remain independent of the SQLite implementation.

FB-1100 defines one approved implementation of that architecture.

Future implementation standards for other supported database platforms may
be developed without requiring redesign of the approved Family Book
database architecture.

# 4. Naming Conventions

## FB-027 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines the naming conventions used throughout the executable
SQLite schema.

Consistent naming improves:

- readability;
- maintainability;
- deterministic implementation;
- automated verification; and
- future schema evolution.

The approved naming conventions shall be used consistently throughout the
Version 1 implementation.

---

## FB-028 General Naming Principles

**Classification: SYSTEM-FIXED**

Database object names shall be:

- descriptive;
- stable;
- deterministic;
- lowercase;
- composed of ASCII letters, digits and underscores only.

Names shall not depend upon:

- abbreviations that obscure meaning;
- implementation convenience;
- personal preference; or
- database-specific conventions unrelated to Family Book.

Every name shall clearly identify the object it represents.

---

## FB-029 Table Names

**Classification: REQUIRED**

Persistent application-data tables shall use:

- singular nouns;
- lowercase letters; and
- underscore word separators.

Examples:

    person

    family

    family_child

    import

    publication

    publication_content

    theme_property

    production_profile

Table names shall remain identical to those approved by FB-1000.

---

## FB-030 Column Names

**Classification: REQUIRED**

Column names shall likewise use:

- lowercase letters;
- underscore separators; and
- descriptive terminology.

Column names shall remain stable across all Version 1 implementations.

Abbreviated column names shall not be introduced where the approved
physical specification defines a complete descriptive name.

---

## FB-031 Primary-Key Naming

**Classification: REQUIRED**

Every persistent table shall use an explicit primary-key column named:

    <table_name>_id

Examples:

    person_id

    family_id

    family_child_id

    publication_id

    production_profile_id

Primary-key names shall remain identical to those approved by FB-1000.

---

## FB-032 Foreign-Key Naming

**Classification: REQUIRED**

Foreign-key columns shall use the primary-key name of the referenced table.

Examples:

    publication_id

    production_profile_id

    production_artifact_id

The foreign-key column name shall therefore immediately identify the
referenced table.

Alternative naming conventions shall not be introduced.

---

## FB-033 Boolean Columns

**Classification: IMPLEMENTATION STANDARD**

Boolean values shall be represented using:

    INTEGER

with the approved Version 1 values:

    0
    1

Boolean column names shall describe the represented state.

Examples include:

    active

Boolean columns shall not be prefixed unnecessarily with:

    is_

or:

    has_

unless such terminology is explicitly approved by the governing
specification.

---

## FB-034 Timestamp Columns

**Classification: IMPLEMENTATION STANDARD**

Timestamp columns shall use descriptive names indicating the recorded
event.

Examples:

    created_at

    updated_at

    imported_at

    generated_at

    validated_at

Timestamp names shall consistently use the:

    *_at

suffix where the recorded value represents a point in time.

---

## FB-035 Constraint Naming Policy

**Classification: IMPLEMENTATION STANDARD**

The executable SQLite schema shall rely upon SQLite's native constraint
definitions.

Version 1 shall not introduce explicit symbolic names for:

- PRIMARY KEY constraints;
- UNIQUE constraints;
- CHECK constraints; or
- FOREIGN KEY constraints

unless a future approved requirement demonstrates a clear operational
benefit.

This keeps the executable schema compact while remaining fully compliant
with the approved physical specification.

---

## FB-036 Index Naming

**Classification: IMPLEMENTATION STANDARD**

Indexes created outside CREATE TABLE statements shall use deterministic
descriptive names.

The recommended pattern is:

    idx_<table>_<column>

Examples:

    idx_person_publication_id

    idx_production_artifact_generated_at

Compound indexes shall include the principal leading column where practical.

Index names shall remain stable throughout Version 1.

---

## FB-037 Reserved Words

**Classification: IMPLEMENTATION STANDARD**

Object names shall avoid SQLite reserved words where practical.

Where an approved Family Book table name coincides with a SQLite keyword,
the approved architectural name shall remain authoritative.

Implementation shall resolve such cases using standard SQLite identifier
quoting where necessary rather than renaming approved architectural
objects.

Architectural consistency shall take precedence over implementation
convenience.

---

## FB-038 Naming Stability

**Classification: SYSTEM-FIXED**

Approved database object names constitute part of the Version 1 database
architecture.

Object names shall therefore remain stable throughout Version 1.

Renaming tables or columns shall require controlled specification revision
rather than implementation preference.

# 5. SQLite Data Type Standards

## FB-039 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines the SQLite data type conventions used throughout the
Version 1 executable database schema.

These conventions standardize implementation of the approved physical data
types defined by FB-1000.

No additional logical or physical data types shall be introduced by the
implementation.

---

## FB-040 SQLite Type System

**Classification: IMPLEMENTATION STANDARD**

Version 1 shall use the SQLite storage classes approved by the physical
database specification.

The executable schema shall use only:

    INTEGER

    REAL

    TEXT

No Version 1 table requires the SQLite:

    BLOB

storage class.

Additional SQLite storage classes shall not be introduced without approved
specification revision.

---

## FB-041 INTEGER

**Classification: REQUIRED**

`INTEGER` shall be used where the approved physical specification requires:

- primary keys;
- foreign keys;
- Boolean values;
- counters;
- whole-number measurements; or
- whole-number identifiers.

`INTEGER PRIMARY KEY` shall be used exactly where approved by FB-1000.

Implementation shall not substitute alternative integer
representations.

---

## FB-042 REAL

**Classification: REQUIRED**

`REAL` shall be used only where the approved physical specification
requires decimal numeric values.

Typical examples include:

- physical measurements;
- spacing values;
- dimensions; and
- other decimal quantities defined by FB-1000.

Whole-number values shall not be stored using `REAL` merely for
implementation convenience.

---

## FB-043 TEXT

**Classification: REQUIRED**

`TEXT` shall be used for:

- names;
- descriptive content;
- identifiers represented as text;
- enumerated values;
- timestamps;
- colour values;
- font names;
- codes;
- structured textual content; and
- other textual information defined by FB-1000.

Implementation shall not introduce artificial length limits unless
explicitly required by the governing specification.

---

## FB-044 Boolean Representation

**Classification: REQUIRED**

SQLite does not provide a dedicated Boolean storage class.

All Version 1 Boolean values shall therefore use:

    INTEGER

The approved Boolean values shall be:

    0
    1

SQLite `CHECK` constraints shall enforce the approved Boolean domain where
required by FB-1000.

Alternative Boolean representations shall not be introduced.

---

## FB-045 Timestamp Representation

**Classification: REQUIRED**

All timestamps shall be stored using:

    TEXT

The timestamp representation shall be:

- machine-readable;
- deterministic;
- chronologically sortable;
- timezone unambiguous; and
- consistent throughout Version 1.

The implementation shall use the ISO 8601 UTC representation:

    YYYY-MM-DDTHH:MM:SSZ

Every timestamp column shall use the same representation unless a future
approved specification explicitly requires otherwise.

---

## FB-046 NULL Representation

**Classification: REQUIRED**

`NULL` shall represent the absence of a value.

Implementation shall not introduce substitute representations such as:

    ''

    0

    UNKNOWN

where the approved specification requires `NULL`.

Application logic shall likewise preserve the distinction between `NULL`
and valid stored values.

---

## FB-047 Enumerated Values

**Classification: IMPLEMENTATION STANDARD**

Enumerated values shall be implemented using:

    TEXT

SQLite `CHECK` constraints shall enforce the approved Version 1
vocabulary where required by FB-1000.

Implementation shall not introduce separate lookup tables for enumerated
values unless explicitly required by an approved specification revision.

---

## FB-048 Typed Value Pattern

**Classification: SYSTEM-FIXED**

The typed-value architecture approved by FB-1000 shall be implemented
without modification.

Where a controlled property supports multiple physical value types, the
approved typed-value columns shall be implemented exactly as specified.

Examples include:

    value_boolean

    value_integer

    value_decimal

    value_text

Implementation shall not replace this architecture with a generic
key/value representation.

---

## FB-049 Numeric Precision

**Classification: IMPLEMENTATION STANDARD**

Implementation shall preserve the numeric precision defined by the
approved physical specification.

Whole-number values shall use:

    INTEGER

Decimal values shall use:

    REAL

Implementation shall not change numeric representations for convenience or
perceived optimisation.

---

## FB-050 Type Stability

**Classification: SYSTEM-FIXED**

Approved SQLite data types form part of the Version 1 physical database
architecture.

Implementation shall therefore preserve the approved SQLite data types for
every column.

Changing the SQLite data type of an approved column constitutes an
architectural change and shall require controlled specification revision.

# 6. DDL Formatting Standard

## FB-051 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines the formatting conventions used throughout the
Version 1 executable SQLite schema.

Consistent formatting improves:

- readability;
- maintainability;
- specification review;
- automated comparison;
- source control history; and
- long-term consistency.

Formatting shall therefore be treated as an implementation standard rather
than a matter of individual coding preference.

---

## FB-052 General Formatting Principle

**Classification: IMPLEMENTATION STANDARD**

Every executable DDL statement shall follow a consistent structural
layout.

Equivalent database objects shall therefore be expressed using equivalent
SQL formatting.

Formatting conventions shall remain stable throughout Version 1.

---

## FB-053 CREATE TABLE Layout

**Classification: REQUIRED**

Every SQLite table shall be defined using the following general structure:

    CREATE TABLE <table_name> (

        columns

        table constraints

    );

Columns shall appear before table-level constraints.

The closing parenthesis shall immediately precede the terminating
semicolon.

---

## FB-054 Column Ordering

**Classification: REQUIRED**

Columns shall appear in the same logical order as approved by FB-1000.

The recommended ordering is:

1. primary key;
2. foreign keys;
3. business data;
4. metadata.

The executable schema shall not arbitrarily reorder approved columns.

Consistent ordering simplifies comparison between FB-1000 and the
implemented schema.

---

## FB-055 Column Definition Style

**Classification: IMPLEMENTATION STANDARD**

Each column definition shall occupy one logical line.

Example:

    publication_id INTEGER NOT NULL

Additional attributes shall appear on the same line where practical.

Column definitions shall not be unnecessarily split across multiple lines.

---

## FB-056 Table Constraint Ordering

**Classification: REQUIRED**

Table-level constraints shall appear after all column definitions.

The preferred ordering is:

1. PRIMARY KEY (where applicable);
2. UNIQUE constraints;
3. CHECK constraints;
4. FOREIGN KEY constraints.

Equivalent tables shall follow the same ordering throughout the schema.

---

## FB-057 CHECK Constraint Formatting

**Classification: IMPLEMENTATION STANDARD**

SQLite CHECK constraints shall be formatted for readability.

Example:

    CHECK (
        active IN (0, 1)
    )

Longer CHECK expressions shall be indented consistently.

Nested logical expressions shall use additional indentation where required.

---

## FB-058 FOREIGN KEY Formatting

**Classification: REQUIRED**

Foreign-key constraints shall be written using the table-level syntax.

Example:

    FOREIGN KEY (publication_id)
        REFERENCES publication(publication_id)
        ON DELETE RESTRICT

The referenced table and referential action shall each appear on separate
lines.

This formatting improves readability and specification comparison.

---

## FB-059 UNIQUE Constraint Formatting

**Classification: IMPLEMENTATION STANDARD**

UNIQUE constraints shall be expressed using table-level syntax.

Example:

    UNIQUE (
        publication_id,
        content_type
    )

Compound uniqueness shall list participating columns in the approved
architectural order.

---

## FB-060 Indentation

**Classification: IMPLEMENTATION STANDARD**

Indentation shall use spaces rather than tab characters.

A consistent indentation width shall be used throughout the executable
schema.

Mixed indentation styles shall not be introduced.

---

## FB-061 Blank-Line Policy

**Classification: IMPLEMENTATION STANDARD**

Blank lines shall separate logical sections of each CREATE TABLE
statement.

Blank lines shall not be inserted merely for visual decoration.

The formatting shall make the logical organisation of each table
immediately apparent.

---

## FB-062 Comment Policy

**Classification: IMPLEMENTATION STANDARD**

Executable schema comments shall explain implementation where useful.

Comments shall not duplicate information already obvious from the SQL.

Comments shall not become an alternative specification.

The authoritative architectural definition remains the approved Family
Book specifications.

---

## FB-063 Statement Termination

**Classification: REQUIRED**

Every executable SQL statement shall terminate with:

    ;

Statement termination shall be applied consistently throughout the
executable schema.

---

## FB-064 Formatting Stability

**Classification: SYSTEM-FIXED**

Formatting changes shall not alter database behaviour.

Equivalent SQL shall therefore retain a stable formatting style
throughout Version 1.

Implementation reviews shall distinguish formatting changes from
structural schema changes.

# 7. Constraint Implementation Rules

## FB-065 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines how the approved Version 1 database constraints shall
be implemented.

The objective is to ensure that structural integrity is enforced by
SQLite wherever appropriate while application-specific behaviour remains
the responsibility of the Family Book application.

This separation preserves both database integrity and implementation
clarity.

---

## FB-066 Constraint Responsibility Principle

**Classification: SYSTEM-FIXED**

Constraint implementation shall follow the approved responsibility
boundary established by FB-1000.

SQLite shall enforce structural integrity.

The application shall enforce semantic integrity.

Neither layer shall duplicate responsibilities unnecessarily.

---

## FB-067 Primary Keys

**Classification: REQUIRED**

Every persistent application-data table shall implement its approved
primary key exactly as specified by FB-1000.

Version 1 shall use:

    INTEGER PRIMARY KEY

for every persistent table.

Alternative primary-key implementations shall not be introduced.

---

## FB-068 Foreign Keys

**Classification: REQUIRED**

Every foreign-key relationship approved by FB-1000 shall be implemented.

Each foreign key shall include its approved referential action.

Example:

    FOREIGN KEY (...)
        REFERENCES ...
        ON DELETE ...

Foreign-key relationships shall not be omitted, weakened or strengthened
during implementation.

---

## FB-069 NOT NULL Constraints

**Classification: REQUIRED**

Every column designated:

    NOT NULL

by FB-1000 shall be implemented accordingly.

Implementation shall not relax or strengthen nullability without approved
specification revision.

---

## FB-070 UNIQUE Constraints

**Classification: REQUIRED**

Every approved uniqueness rule shall be implemented using SQLite
UNIQUE constraints.

No additional uniqueness constraints shall be introduced merely because
they appear reasonable.

Likewise, approved uniqueness constraints shall not be omitted.

---

## FB-071 CHECK Constraints

**Classification: REQUIRED**

Every SQLite CHECK constraint approved by FB-1000 shall be implemented.

Implementation may simplify formatting.

Implementation shall not alter the logical meaning of an approved
constraint.

Equivalent logical expressions are permitted where they produce identical
behaviour.

---

## FB-072 Database-Enforced Rules

**Classification: SYSTEM-FIXED**

SQLite shall enforce structural rules including, where applicable:

- primary-key integrity;
- foreign-key integrity;
- referential actions;
- uniqueness;
- Boolean domains;
- enumerated vocabularies;
- approved CHECK constraints;
- numeric structural boundaries; and
- other structural rules explicitly assigned to SQLite.

These rules protect structural consistency independently of the
application.

---

## FB-073 Application-Enforced Rules

**Classification: SYSTEM-FIXED**

The Family Book application shall enforce semantic rules including:

- business rules;
- genealogy interpretation;
- cross-table semantic validation;
- date interpretation;
- property-type compatibility;
- numeric meaning;
- colour validation;
- font validation;
- workflow consistency;
- production semantics; and
- all other behaviour explicitly assigned by the governing
  specifications.

SQLite shall not attempt to duplicate application logic through
unnecessarily complex constraints.

---

## FB-074 No Duplicate Validation

**Classification: IMPLEMENTATION STANDARD**

A validation rule shall normally exist in one authoritative
implementation layer.

Implementation shall avoid reproducing identical validation logic in both
SQLite and the application unless there is a clear architectural benefit.

Duplicated validation increases long-term maintenance effort and risks
behavioural divergence.

---

## FB-075 Constraint Completeness

**Classification: REQUIRED**

Before implementation is considered complete, every constraint defined by
FB-1000 shall be traceable to one of:

- SQLite implementation;
- application implementation; or
- an approved future implementation milestone.

No approved constraint shall remain unassigned.

---

## FB-076 Constraint Traceability

**Classification: IMPLEMENTATION STANDARD**

Implementation shall preserve traceability between:

- FB-1000;
- FB-1100;
- executable SQLite DDL; and
- schema verification.

Where practical, each implemented constraint shall be identifiable as the
implementation of an approved architectural requirement.

---

## FB-077 Implementation Consistency

**Classification: SYSTEM-FIXED**

Equivalent structural constraints shall be implemented consistently
throughout the executable schema.

Identical architectural rules shall not be implemented using multiple
different SQL styles without approved justification.

Consistency shall take precedence over individual implementation
preference.

---

## FB-078 Constraint Evolution

**Classification: SYSTEM-FIXED**

Modification of an approved database constraint constitutes an
architectural change.

Constraint evolution shall therefore follow the approved specification
revision process.

Implementation shall not independently redefine constraint behaviour.

# 8. Index Implementation Standard

## FB-079 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines how indexes shall be implemented within the Version 1
SQLite database.

Indexes improve retrieval performance but also increase storage
requirements and update cost.

Only indexes justified by the approved architecture shall therefore be
implemented.

---

## FB-080 Index Responsibility

**Classification: SYSTEM-FIXED**

Indexes exist solely to support efficient retrieval of approved database
operations.

Indexes shall not alter:

- logical behaviour;
- relational integrity;
- application semantics; or
- architectural responsibilities.

The database shall remain logically correct regardless of index presence.

---

## FB-081 Primary-Key Indexes

**Classification: REQUIRED**

Every:

    INTEGER PRIMARY KEY

defined by FB-1000 shall be implemented exactly as specified.

SQLite automatically provides the required primary-key index.

No additional implementation work shall duplicate this behaviour.

---

## FB-082 UNIQUE Constraint Indexes

**Classification: REQUIRED**

Every approved SQLite:

    UNIQUE

constraint shall be implemented exactly as defined by FB-1000.

SQLite automatically creates the supporting unique index.

Implementation shall not create duplicate indexes covering the same key.

---

## FB-083 Explicit Indexes

**Classification: REQUIRED**

Explicit indexes shall be created only where approved by FB-1000.

Examples include indexes supporting retrieval by:

- publication;
- generation time;
- display order; or
- other approved implementation patterns.

Implementation shall not invent speculative indexes.

---

## FB-084 Compound Indexes

**Classification: IMPLEMENTATION STANDARD**

Where FB-1000 defines a compound index, the implemented column order shall
match the approved architectural order.

Column order shall not be rearranged for perceived optimisation without
approved specification revision.

---

## FB-085 Foreign-Key Columns

**Classification: IMPLEMENTATION STANDARD**

Foreign-key columns shall not automatically receive additional indexes.

Indexes supporting foreign-key access shall be created only where approved
by FB-1000 or justified by demonstrated application access patterns.

---

## FB-086 No Redundant Indexes

**Classification: REQUIRED**

Implementation shall avoid indexes that duplicate existing SQLite indexes.

In particular, indexes duplicating:

- PRIMARY KEY;
- UNIQUE constraints; or
- identical explicit indexes

shall not be created.

Redundant indexes increase maintenance cost without improving behaviour.

---

## FB-087 Future Performance Optimisation

**Classification: CONTROLLED EVOLUTION**

Performance optimisation may justify additional indexes after practical
measurement of application behaviour.

Such additions shall be based upon:

- measured query patterns;
- demonstrated performance requirements; and
- controlled specification review.

Indexes shall not be introduced solely as a precaution.

---

## FB-088 Index Naming

**Classification: IMPLEMENTATION STANDARD**

Explicit indexes shall follow the naming convention defined by FB-1100.

The recommended pattern is:

    idx_<table>_<column>

Compound indexes shall remain descriptive while preserving deterministic
naming.

---

## FB-089 Index Verification

**Classification: REQUIRED**

Schema verification shall confirm that:

- required indexes exist;
- UNIQUE indexes have been created;
- explicit indexes have been created where required; and
- no required architectural index is missing.

---

## FB-090 Index Stability

**Classification: SYSTEM-FIXED**

The Version 1 index architecture forms part of the approved implementation.

Modification or removal of approved indexes shall require controlled
specification revision rather than implementation preference.

# 9. Schema Creation Order

## FB-091 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines the required order in which the Version 1 SQLite
schema shall be created.

A deterministic creation sequence ensures that all foreign-key
dependencies are satisfied and that every implementation of the approved
schema follows the same structural process.

---

## FB-092 Creation Principle

**Classification: SYSTEM-FIXED**

The executable schema shall create database objects in dependency order.

Independent tables shall be created before tables that reference them
through foreign keys.

No table shall reference another table that has not yet been created.

---

## FB-093 Schema Creation Sequence

**Classification: REQUIRED**

The Version 1 executable schema shall create the 15 persistent application-data tables in the following deterministic, dependency-compatible order:

1. `person`
2. `family`
3. `family_child`
4. `import`
5. `production_profile`
6. `publication`
7. `publication_content`
8. `theme_property`
9. `production_profile_value`
10. `production_artifact`
11. `production_evaluation`
12. `production_finding`
13. `production_preflight_run`
14. `production_authorization`
15. `production_artifact_event`

This ordering follows the approved FB-1000 physical table inventory. The infrastructure table `schema_version`, where installed, is managed separately and does not count toward the 15 application-data tables. All foreign-key targets shall be created before their referencing tables where practical.

---

## FB-094 Dependency Rationale

**Classification: IMPLEMENTATION STANDARD**

The creation sequence reflects the approved relational architecture:

- `family` depends on `person`;
- `family_child` depends on `family` and `person`;
- `publication` depends on `production_profile`;
- `publication_content` depends on `publication`;
- `production_profile_value` depends on `production_profile`;
- `production_artifact` depends on `publication` and any other parent approved in FB-1000;
- `production_evaluation` depends on `production_artifact`;
- `production_finding` depends on `production_evaluation`, **not directly** on `production_artifact`;
- `production_preflight_run` depends on `production_artifact`;
- `production_authorization` depends on `production_artifact` and any approved warning-evidence and revocation references;
- `production_artifact_event` depends on `production_artifact` and any approved event-to-event references.

Implement exact foreign keys, nullability, constraints, and referential actions from FB-1000; do not infer new columns or relationships from this explanatory list. Self-referential foreign keys, where approved, do not require another table to precede their table.

---

## FB-095 Index Creation

**Classification: REQUIRED**

Explicit indexes shall be created after all tables have been created.

SQLite indexes created automatically for:

- PRIMARY KEY; and
- UNIQUE

constraints require no additional implementation.

---

## FB-096 Future Schema Objects

**Classification: CONTROLLED EVOLUTION**

If future approved schema revisions introduce additional persistent
database objects, the creation sequence shall be extended while preserving
dependency order.

Existing approved ordering shall not be changed without architectural
justification.

---

## FB-097 Transaction Boundary

**Classification: IMPLEMENTATION STANDARD**

Schema creation should be executed as one logical database
initialization operation.

Where practical, creation of the Version 1 schema should occur within a
single SQLite transaction.

If schema creation fails, the implementation should leave no partially
constructed database.

---

## FB-098 Failure Behaviour

**Classification: IMPLEMENTATION STANDARD**

Implementation shall treat schema creation as an all-or-nothing process.

Errors encountered during creation shall terminate schema initialization.

The application shall not continue operating against a partially created
schema.

---

## FB-099 Idempotent Initialization

**Classification: IMPLEMENTATION STANDARD**

The database initialization process shall clearly distinguish between:

- creating a new database; and
- opening an existing Version 1 database.

Schema creation shall not silently overwrite an existing database or
modify an established schema.

Schema evolution belongs to controlled migration rather than repeated
schema creation.

---

## FB-100 Creation Stability

**Classification: SYSTEM-FIXED**

The approved Version 1 creation sequence forms part of the implementation
standard.

Future implementation improvements may optimise execution but shall not
change the approved dependency structure without specification revision.

# 10. Schema Verification Standard

## FB-101 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines the verification requirements for the Version 1
SQLite database schema.

Verification ensures that the executable implementation faithfully
represents the approved physical database architecture defined by
FB-1000.

The objective is to detect implementation errors before the database is
used by the Family Book application.

---

## FB-102 Verification Principle

**Classification: SYSTEM-FIXED**

Schema verification shall compare the executable SQLite schema against
the approved architectural specification.

Verification shall confirm implementation correctness rather than redefine
architectural behaviour.

The approved specifications remain the authoritative reference.

---

## FB-103 Verification Scope

**Classification: REQUIRED**

Schema verification shall confirm, where applicable:

- table existence;
- column existence;
- SQLite data types;
- primary keys;
- foreign keys;
- referential actions;
- nullability;
- UNIQUE constraints;
- CHECK constraints;
- required indexes; and
- approved creation order dependencies.

Every persistent application-data table shall be included.

---

## FB-104 Structural Verification

**Classification: REQUIRED**

Verification shall confirm that every approved table contains:

- the approved columns;
- the approved SQLite data types;
- the approved nullability;
- the approved primary key; and
- the approved structural constraints.

No implemented table shall differ structurally from the approved Version 1
architecture.

---

## FB-105 Constraint Verification

**Classification: REQUIRED**

Verification shall confirm implementation of every approved SQLite
constraint including:

- PRIMARY KEY;
- FOREIGN KEY;
- UNIQUE; and
- CHECK

constraints.

Every approved database-enforced rule shall be represented in the
executable schema.

---

## FB-106 Referential Integrity Verification

**Classification: REQUIRED**

Verification shall confirm:

- referenced tables exist;
- referenced columns exist;
- foreign-key relationships are correct; and
- approved `ON DELETE` actions have been implemented.

The implemented referential model shall match FB-1000 exactly.

---

## FB-107 Index Verification

**Classification: REQUIRED**

Verification shall confirm:

- required UNIQUE indexes exist;
- required explicit indexes exist; and
- no required architectural index is missing.

Indexes created automatically by SQLite through:

- PRIMARY KEY; and
- UNIQUE

constraints shall be recognised accordingly.

---

## FB-108 Traceability Verification

**Classification: IMPLEMENTATION STANDARD**

Every implemented structural database feature shall be traceable to an
approved requirement defined by FB-1000.

Verification shall therefore demonstrate that the executable schema is a
faithful implementation of the approved architectural specification.

Implementation features without architectural authority shall not be
introduced.

---

## FB-109 Verification Report

**Classification: IMPLEMENTATION STANDARD**

Schema verification should produce a deterministic verification report.

The report should identify:

- verification date;
- schema version;
- verification outcome;
- detected discrepancies; and
- overall implementation status.

The report format is an implementation decision.

---

## FB-110 Successful Verification

**Classification: REQUIRED**

The executable SQLite schema shall not be considered complete until
verification confirms that the approved Version 1 architecture has been
implemented without unresolved structural discrepancies.

Successful verification establishes the schema as the approved
implementation baseline.

---

## FB-111 Verification Evolution

**Classification: SYSTEM-FIXED**

Whenever the approved database architecture changes, the verification
process shall be updated accordingly.

Schema verification shall evolve together with the approved
specifications.

Verification shall not become detached from the architectural baseline.

# 11. Implementation Deliverables

## FB-112 Purpose

**Classification: IMPLEMENTATION STANDARD**

This chapter defines the executable implementation deliverables produced
during Phase 1 of the Family Book database implementation.

These deliverables collectively represent the approved implementation of
the Version 1 physical database architecture.

---

## FB-113 Required Deliverables

**Classification: REQUIRED**

Phase 1 shall produce the following implementation artifacts:

- executable SQLite schema;
- schema verification program; and
- implementation documentation.

Each deliverable shall correspond to an approved implementation
requirement.

---

## FB-114 Executable Schema

**Classification: REQUIRED**

The executable SQLite schema shall be provided as:

    schema.sql

This file shall contain the complete Version 1 database definition
required to create a new Family Book database.

The schema shall implement the approved architecture defined by
FB-1000 and the implementation standards defined by FB-1100.

---

## FB-115 Schema Verification

**Classification: REQUIRED**

Schema verification shall be provided as:

    verify_schema.py

The verification program shall confirm that the executable schema
implements the approved Version 1 database architecture.

Successful verification establishes the schema implementation baseline.

---

## FB-116 Implementation Documentation

**Classification: REQUIRED**

Implementation documentation shall include sufficient information to:

- create the database;
- execute schema verification;
- understand the implementation structure; and
- maintain the implementation.

Implementation documentation shall remain consistent with the approved
Family Book specifications.

---

## FB-117 Deliverable Consistency

**Classification: REQUIRED**

The implementation deliverables shall remain mutually consistent.

In particular:

- `schema.sql` shall implement FB-1000;
- `verify_schema.py` shall verify `schema.sql`; and
- implementation documentation shall accurately describe both.

No implementation artifact shall contradict another approved
implementation artifact.

---

## FB-118 Deliverable Evolution

**Classification: SYSTEM-FIXED**

Future implementation deliverables may be introduced where approved by a
controlled specification revision.

Existing approved deliverables shall remain authoritative for Version 1
unless deliberately superseded.

# 12. Document Governance

## FB-119 Purpose

**Classification: DOCUMENT CONTROL**

This chapter defines the governance of the Family Book Version 1 Database
Implementation Standard.

The document establishes the approved implementation standard for the
Version 1 executable SQLite database.

---

## FB-120 Document Authority

**Classification: SYSTEM-FIXED**

FB-1100 is the authoritative implementation standard for the Version 1
SQLite database.

The document defines how the approved physical database architecture
specified by FB-1000 shall be implemented.

Implementation shall conform to this document.

---

## FB-121 Relationship to Other Specifications

**Classification: SYSTEM-FIXED**

FB-1100 implements, but does not replace:

- FB-0600 — Logical Database Design; and
- FB-1000 — Physical Database Schema.

Where a conflict is identified:

- FB-0600 remains authoritative for logical architecture;
- FB-1000 remains authoritative for physical architecture; and
- FB-1100 remains authoritative for implementation of the approved
  physical architecture.

Implementation shall not redefine architectural decisions.

---

## FB-122 Controlled Revision

**Classification: DOCUMENT CONTROL**

Changes to this document shall follow the approved Family Book
specification review process.

Implementation convenience alone shall not justify modification of an
approved implementation standard.

Architectural consistency shall take precedence over local optimisation.

---

## FB-123 Version 1 Stability

**Classification: SYSTEM-FIXED**

Once approved, FB-1100 shall remain stable throughout Family Book
Version 1.

Corrections may be made where they:

- improve clarity;
- correct typographical errors;
- remove ambiguity; or
- accurately reflect approved architectural decisions.

Such corrections shall not change approved implementation behaviour.

---

## FB-124 Future Evolution

**Classification: CONTROLLED EVOLUTION**

Future Family Book versions may introduce revised implementation
standards where new architectural requirements justify them.

Such revisions shall not retroactively redefine the approved Version 1
implementation baseline.

Version 1 shall remain reproducible from its frozen specifications.

---

## FB-125 Implementation Baseline

**Classification: SYSTEM-FIXED**

Approval of FB-1100 establishes the official implementation baseline for
the Family Book Version 1 SQLite database.

The implementation baseline consists of:

- the approved logical architecture (FB-0600);
- the approved physical architecture (FB-1000);
- the approved implementation standard (FB-1100);
- the executable SQLite schema; and
- the schema verification program.

Together, these documents and artifacts define the authoritative Version 1
database implementation.

---

## FB-126 Document Status

**Classification: DOCUMENT CONTROL**

Upon approval, the status of this document shall become:

    FROZEN

The document shall remain frozen throughout Family Book Version 1 unless a
controlled specification revision is approved.

Implementation shall proceed from the frozen implementation baseline.

