# Chapter 1 -- Database Overview

## DB-001 Design Objectives

The database shall:

-   Store the current working genealogy imported from the authoritative
    GEDCOM source.
-   Preserve source information required for GEDCOM traceability.
-   Store persistent Publication configuration and authored publication
    content.
-   Store the current editable Theme configuration.
-   Store reusable Production Profiles and their technical requirements.
-   Support automatic chart and publication generation.
-   Preserve publication-facing identifiers where required by the
    publication.
-   Retain controlled production-output evidence where required.

The database shall contain only authoritative or intentionally
persistent information required by the application.

Generated layout and rendering information shall not form part of the
persistent publication data.

The database shall not attempt to implement the complete GEDCOM
specification.

------------------------------------------------------------------------

## DB-002 Logical Data Areas

Version 1 consists of the following logical data areas.

### Source Provenance

-   Import

### Working Genealogy

-   Person
-   Family
-   Family Child

### Publication Configuration

-   Publication
-   Publication Content

### Theme Configuration

-   Theme Property

### Production Configuration

-   Production Profile
-   Production Profile Value

### Controlled Production Output

-   Production Artifact

These logical entities describe the persistent information required by
Family Book.

The physical database representation of these entities shall be defined
by the Physical Database Design.

------------------------------------------------------------------------

## DB-003 Logical Relationships

Person, Family and Family Child together represent the current working
genealogy.

Family records reference Person records representing the parents of the
Family.

Family Child records associate Family records with Person records acting
as children.

Import records the provenance of the GEDCOM source from which the
current working genealogy was constructed.

Publication and Publication Content describe persistent book-level
configuration and authored content.

Theme Property describes the current editable visual and layout
configuration.

Production Profile and Production Profile Value describe reusable
technical output requirements.

Production Artifact records evidence for a deliberately retained
controlled production output.

Genealogy, Publication configuration, Theme configuration and the
selected Production Profile are combined by the generation process.

Their participation in generation does not imply unnecessary ownership
relationships between them.

------------------------------------------------------------------------

## Design Principle -- Persistent Input and Generated Output

The database stores authoritative genealogy and persistent application
configuration.

The generation process combines:

-   The current working genealogy.
-   Publication configuration and authored content.
-   The current Theme configuration.
-   A selected Production Profile.

The generator derives charts, positions, connectors, pagination, indexes
and other publication structures as temporary generation information.

The renderer produces the final PDF.

Generated publication structure and layout shall not become
authoritative persistent data merely because a publication has been
generated.

Corrections shall be made to the appropriate upstream source or
configuration and the publication shall then be regenerated.

------------------------------------------------------------------------

## DB-004 Genealogy Scope and Replacement

A database shall contain exactly one current working genealogy.

The working genealogy shall originate from the currently imported
authoritative GEDCOM source.

Version 1 shall not support multiple genealogy datasets within the same
database.

A successfully validated new GEDCOM import shall replace the existing
working genealogy.

Replacement shall rebuild the Person, Family and Family Child data from
the new source.

Internal identifiers belonging to the replaced working genealogy are not
required to remain stable across replacement.

Version 1 shall not require reconciliation of Person or Family records
between the replaced genealogy and the newly imported genealogy.

If validation or import fails before successful replacement, the
existing working genealogy shall remain intact.

------------------------------------------------------------------------

## Design Principle -- Current-State Model

Version 1 generates one Family Book from one current working genealogy.

The database represents the current authoritative working state required
to generate that book rather than a history of previous imported
genealogies or generated publications.

Where an upstream input changes, Family Book regenerates the publication
from the resulting current state.

# Chapter 2 -- Import and Publication Context

## DB-005 Removal of the Project Entity

Version 1 shall not define a separate Project entity.

The previous Project concept combined several responsibilities that are
logically distinct:

-   GEDCOM source provenance.
-   Publication configuration.
-   Application-wide current-state context.

Under the current Family Book model, these responsibilities shall not be
represented by a single umbrella entity.

A database itself represents the current Family Book working context.

The database contains:

-   one current GEDCOM provenance context;
-   one current working genealogy;
-   one Publication configuration;
-   one editable Theme configuration;
-   multiple reusable Production Profiles; and
-   zero or more retained controlled Production Artifacts.

No additional Project entity is required to own these logical areas.

------------------------------------------------------------------------

## DB-006 Import Provenance Responsibility

GEDCOM source information shall belong to the Import logical entity.

Import provenance shall describe the source from which the current
working genealogy was constructed.

This information includes, where required:

-   original GEDCOM filename;
-   detected GEDCOM version;
-   source checksum or fingerprint;
-   import date and time; and
-   relevant import statistics or validation information justified by
    the application.

Import provenance shall not be used as a container for publication
configuration.

A successfully validated replacement import shall replace the provenance
describing the previous working genealogy.

Version 1 does not require a historical archive of previous genealogy
imports.

------------------------------------------------------------------------

## DB-007 Publication Responsibility

Book-level publication information shall belong to the Publication
logical entity rather than to a Project entity.

Publication information includes persistent configuration describing the
Family Book to be generated, such as:

-   publication title;
-   subtitle where applicable;
-   author where applicable;
-   publisher where applicable;
-   intended publication date where applicable;
-   publication description or other approved book-level metadata; and
-   other persistent publication settings established by the publication
    design.

Authored repeatable publication sections shall be represented separately
by Publication Content.

Examples include:

-   Dedication.
-   Preface.
-   Introduction.
-   Acknowledgements.
-   Other approved front matter.
-   Other approved back matter.

The exact Publication and Publication Content information shall be
defined in their respective logical sections.

------------------------------------------------------------------------

## DB-008 Current-State Context

Family Book Version 1 shall operate on current application state rather
than on a hierarchy of Project records.

The logical current state consists of:

``` text
Current Import Provenance
          +
Current Working Genealogy
          +
Publication Configuration
          +
Current Theme Configuration
          +
Selected Production Profile
          |
          v
       GENERATE
          |
          v
         PDF
```

The selected Production Profile participates in generation but is not
permanently owned by Publication.

Likewise, Theme configuration participates in generation but is not
represented as a Project-owned or Publication-owned object.

The generation process combines the required current inputs.

------------------------------------------------------------------------

## DB-009 Version 1 Scope

A Version 1 database shall represent one Family Book working context.

It shall contain:

-   exactly one current working genealogy;
-   current provenance for that genealogy;
-   one Publication configuration;
-   one editable Theme configuration;
-   multiple Production Profiles where required; and
-   retained controlled Production Artifacts where deliberately created.

Version 1 shall not support multiple independent Family Book projects
within the same database.

This restriction does not require a Project entity.

The database boundary itself provides the Version 1 project/workspace
boundary.

------------------------------------------------------------------------

## Design Principle -- Responsibility Separation

Information shall be stored according to its actual responsibility.

``` text
GEDCOM source information
        -> Import

Genealogical information
        -> Person / Family / Family Child

Book-level configuration
        -> Publication

Authored book sections
        -> Publication Content

Visual and layout configuration
        -> Theme Property

Technical output requirements
        -> Production Profile / Production Profile Value

Controlled retained output evidence
        -> Production Artifact
```

No umbrella Project entity shall duplicate or own information that
belongs to these logical areas.

This separation prevents source provenance, genealogy, publication
configuration, visual configuration, production requirements, and
generated-output evidence from becoming artificially coupled.

------------------------------------------------------------------------

## Migration Note from the Previous Logical Model

The previous Project entity is removed.

Its former responsibilities are redistributed as follows:

  -----------------------------------------------------------------------
  Previous Project Information        Current Logical Responsibility
  ----------------------------------- -----------------------------------
  Project ID                          Removed; no Project entity required

  Project Name                        Removed unless later justified as
                                      independent application metadata

  Original GEDCOM Filename            Import

  GEDCOM Version                      Import

  Import Date                         Import

  Publication Title                   Publication

  Author                              Publication, if required

  Publisher                           Publication, if required

  Publication Date                    Publication, if required

  Description                         Publication if it describes the
                                      book; otherwise remove unless
                                      separately justified

  Theme reference                     Removed; current Theme participates
                                      directly in generation

  Production Profile reference        Removed; a Production Profile is
                                      selected for generation
  -----------------------------------------------------------------------

The removal of Project does not remove any justified information. It
places that information in the logical area responsible for it.

# Chapter 3 -- Person Entity

## DB-010 Purpose

The Person entity represents one unique individual within the current
working genealogy.

Each individual shall exist only once in the current working genealogy
regardless of how many times that individual appears in the generated
family book.

The Person entity is the central individual entity of the genealogy
model.

------------------------------------------------------------------------

## DB-011 Responsibilities

The Person entity stores:

-   the individual's internal relational identity;
-   genealogical information required by Family Book;
-   information required for publication generation;
-   historical date information required by the application; and
-   traceability to the corresponding source GEDCOM Person record.

The Person entity shall not store generated publication layout
information.

The Person entity represents current imported genealogy data. It is
rebuilt when a successfully validated replacement GEDCOM is imported.

------------------------------------------------------------------------

## DB-012 Required Information

The Person entity shall contain the following logical information.

| Field | Description |
|---|---|
| Person ID | Internal relational identifier for the Person within the current working genealogy. |
| GEDCOM Person ID | Original GEDCOM Person identifier retained for source traceability. |
| Publication ID | Identifier used when a Person identifier is printed in the generated family book. The Publication ID shall remain stable while the current working genealogy remains in effect but is not required to remain stable across a complete successful GEDCOM replacement. |
| Given Name | Person's given name. |
| Surname | Person's surname. |
| Original Name | Original source name representation where required to preserve source information. |
| Sex | Sex value required for genealogy and chart generation. |
| Birth Date | Historical birth-date information preserved from the source genealogy. |
| Death Date | Historical death-date information preserved from the source genealogy. |

The logical date fields above may require multiple physical fields in the Physical Database Design in order to preserve historical-date semantics without loss.

------------------------------------------------------------------------

------------------------------------------------------------------------

## DB-013 Identity and Lifecycle

Every Person shall have an internal Person ID within the current working
genealogy.

The internal Person ID exists for relational integrity inside the
working database.

It is not required to remain stable across a complete successful GEDCOM
replacement.

The GEDCOM Person ID shall be retained for traceability to the source
record from which the Person was imported.

The GEDCOM Person ID shall not be used as a substitute for the
application's internal relational identity.

Where the publication design requires an identifier to be printed for a
Person, the Person shall also have a Publication ID.

The Publication ID shall be unique within the current publication
context.

A Publication Person ID shall remain stable while the current working
genealogy remains in effect.

Regeneration caused by changes to Publication configuration, Publication
Content, Theme configuration, Production Profile selection, or
Production Profile Values shall not by itself cause Publication Person
IDs to change.

A Publication Person ID is not required to remain stable across a
complete successful GEDCOM replacement.

A replacement import may assign new Publication Person IDs without
reconciling them with Publication Person IDs belonging to the replaced
genealogy.

A new GEDCOM import shall not require reconciliation between either the
internal Person IDs or the Publication Person IDs of the replaced
genealogy and those of the newly imported genealogy.

------------------------------------------------------------------------

## DB-014 Uniqueness Within the Current Genealogy

Within the current working genealogy, one Person record shall represent
one imported individual.

Multiple database Person records shall not be created merely because the
same Person appears in multiple generated charts or publication
locations.

Multiple generated occurrences of an individual shall reference the same
Person in the current working genealogy during generation.

This rule applies to the current imported dataset and does not imply
cross-import identity reconciliation.

------------------------------------------------------------------------

## DB-015 Excluded Information

The Person entity shall not store information that is not required by
Family Book Version 1.

Excluded information includes, but is not limited to:

-   notes;
-   sources;
-   citations;
-   occupations;
-   religion;
-   nationality;
-   addresses;
-   telephone numbers;
-   email addresses;
-   multimedia; and
-   unsupported custom GEDCOM attributes.

Family Book shall not attempt to reproduce the complete GEDCOM Person
model.

Additional genealogical information shall be introduced only where an
approved Family Book requirement requires it.

------------------------------------------------------------------------

## DB-016 Relationships

A Person may:

-   participate as one parent in zero or more Families;
-   participate as the other parent in zero or more Families; and
-   be a child in zero or more Families.

These relationships shall be represented through Family and Family
Child.

No direct parent-child relationship shall be stored as attributes of
Person.

The logical model shall not depend on publication chart occurrence to
define genealogy relationships.

------------------------------------------------------------------------

## Design Principle -- Person Versus Generated Occurrence

The Person entity describes the individual in the current working
genealogy.

Family relationships are described by Family and Family Child.

A Person may appear many times in generated charts without being
duplicated in the genealogy database.

Chart occurrences, coordinates, boxes, page placement and other
generated presentation information are derived during generation and
shall not become Person data.

------------------------------------------------------------------------

## DB-017 Source Name Preservation

Family Book shall retain the Person name information required for
publication while preserving sufficient source information to avoid
unnecessary loss during import.

The logical model distinguishes between:

-   parsed name components required by the application, such as Given
    Name and Surname; and
-   the original source name representation where preservation is
    required.

The Physical Database Design shall determine the exact fields used to
implement this requirement.

------------------------------------------------------------------------

## DB-018 Historical Dates

Birth and death dates shall be preserved in their original source form.

The application shall not require a historical date to be representable
as a conventional database date.

A historical date may contain:

-   an exact date;
-   a year only;
-   a month and year;
-   an approximate date;
-   a date before or after a stated date;
-   a date range;
-   a Gregorian date;
-   a Hijri date, when supplied by the source; or
-   another supported GEDCOM date expression.

Examples include:

-   `12 JAN 1942`
-   `1942`
-   `ABT 1942`
-   `BEF 1900`
-   `BET 1900 AND 1905`

The original source value shall be preserved without loss.

Where Family Book parses a historical date into structured components
for generation or presentation, the parsed representation shall not
replace the preserved original source representation.

------------------------------------------------------------------------

## DB-019 Calendar Preservation

Where the source genealogy provides a date using a specific calendar,
Family Book shall preserve that calendar information.

In particular, an explicitly supplied Hijri date shall not be discarded
or replaced by a calculated Gregorian equivalent.

Where both Hijri and Gregorian representations are available from the
source data, both may be retained for publication.

Calendar conversion, if introduced, shall be treated as derived
information and shall not replace the original supplied date.

------------------------------------------------------------------------

## DB-020 Date Presentation

The publication-generation system shall determine how stored historical
dates are displayed.

Possible publication configurations may include:

-   original date only;
-   Gregorian date only;
-   Hijri date only; or
-   Gregorian and Hijri dates together.

The genealogy database stores the authoritative imported historical-date
information.

Publication configuration and generation logic determine how that
information is presented in the generated book.

------------------------------------------------------------------------

## Design Principle -- Historical Date Fidelity

Historical dates are genealogical information, not merely conventional
database date values.

The original date expression and its calendar context shall be preserved
so that parsing, publication formatting, or future calendar conversion
does not destroy source information.

Derived or normalized date information may support generation and
sorting, but it shall not silently replace the preserved source
representation.

# Chapter 4 -- Family Entity

## DB-021 Purpose

The Family entity represents one parental family unit within the current
working genealogy.

A Family provides the structural relationship required to associate the
parent Persons with their children.

A Family is genealogical source structure and shall remain independent
of how that Family is visually presented in the generated book.

The Family entity is rebuilt when a successfully validated replacement
GEDCOM is imported.

------------------------------------------------------------------------

## DB-022 Required Information

The Family entity shall contain the following logical information.

| Field | Description |
|---|---|
| Family ID | Internal relational identifier for the Family within the current working genealogy. |
| GEDCOM Family ID | Original GEDCOM Family identifier retained for source traceability. |
| Publication Family ID | Identifier used where a Family identifier is printed in the generated family book. The Publication Family ID shall remain stable while the current working genealogy remains in effect but is not required to remain stable across a complete successful GEDCOM replacement. |
| Parent Person 1 | Reference to one parent Person when available. |
| Parent Person 2 | Reference to the other parent Person when available. |

The logical model describes two parent references without requiring duplicated Person information in Family.

The Physical Database Design shall determine the final physical field names and constraints used for these references.

------------------------------------------------------------------------

## DB-023 Parent Availability

A Family may contain:

-   both parent references;
-   one known parent and one unknown or unavailable parent; or
-   another source-supported parental combination that can be
    represented by the two parent references.

The absence of one parent shall not prevent the Family from being
represented or published.

A Family shall not require artificial or placeholder Person records for
unknown parents.

------------------------------------------------------------------------

## DB-024 Parent References

Each populated parent reference shall reference an existing Person in
the current working genealogy.

The Family entity shall not duplicate information stored in Person.

Names, historical dates, Publication IDs, and other Person information
required during generation shall be obtained from the referenced Person.

The logical Family relationship shall not depend on chart placement,
visual direction, box position, or other generated presentation
information.

------------------------------------------------------------------------

## DB-025 Multiple Families

A Person may participate as a parent in more than one Family.

Each distinct parental family unit represented by the source genealogy
shall be represented by a separate Family.

This supports structures such as:

-   multiple marriages or partnerships represented by the source;
-   remarriage; and
-   children belonging to different parental Families.

The existence of multiple Family records shall not create duplicate
Person records within the current working genealogy.

------------------------------------------------------------------------

## DB-026 Family Identity and Lifecycle

Every Family shall have an internal Family ID within the current working
genealogy.

The internal Family ID exists for relational integrity inside the
working database.

It is not required to remain stable across a complete successful GEDCOM
replacement.

The original GEDCOM Family ID shall be retained for traceability to the
source Family record.

The GEDCOM Family ID shall not be used as a substitute for the
application's internal relational identity.

Where the publication design requires an identifier to be printed for a
Family, a Publication Family ID may also be assigned.

The identifiers have distinct purposes:

  -----------------------------------------------------------------------
  Identifier                          Purpose
  ----------------------------------- -----------------------------------
  Family ID                           Internal relationships within the
                                      current working genealogy.

  GEDCOM Family ID                    Traceability to the source GEDCOM
                                      Family record.

  Publication Family ID               Human-readable identification where
                                      required within the generated
                                      publication.
  -----------------------------------------------------------------------

A Publication Family ID shall be unique within the current publication
context.

A Publication Family ID shall remain stable while the current working
genealogy remains in effect.

Regeneration caused by changes to Publication configuration, Publication
Content, Theme configuration, Production Profile selection, or
Production Profile Values shall not by itself cause Publication Family
IDs to change.

A Publication Family ID is not required to remain stable across a
complete successful GEDCOM replacement.

A replacement import may assign new Publication Family IDs without
reconciling them with Publication Family IDs belonging to the replaced
genealogy.

A new GEDCOM import shall not require reconciliation between either the
internal Family IDs or the Publication Family IDs of the replaced
genealogy and those of the newly imported genealogy.

------------------------------------------------------------------------

## DB-027 Excluded Information

The Family entity shall not store information that is not required by
Family Book Version 1.

Version 1 therefore does not require:

-   marriage date;
-   marriage place;
-   marriage status;
-   divorce information;
-   Family notes;
-   Family sources or citations;
-   Family multimedia; or
-   unsupported custom Family attributes.

These items may be introduced in a future version if an approved Family
Book requirement requires them.

Family Book shall not attempt to reproduce the complete GEDCOM Family
model.

------------------------------------------------------------------------

## DB-028 Children

Children shall not be stored as repeating fields within Family.

The relationship between a Family and each child Person shall be
represented separately by Family Child.

This allows a Family to contain any number of children while preserving
source child sequence where required.

The Family entity therefore defines the parental unit, while Family
Child defines membership of Persons as children of that Family.

Generated child placement or visual ordering shall not be stored in
Family.

------------------------------------------------------------------------

## Design Principle -- Family Structure Versus Presentation

A Family describes **which Persons form the parental unit** in the
current working genealogy.

Family Child describes **which Persons belong to that Family as children
and their relevant source sequence**.

Neither entity describes how the Family will be visually arranged in the
generated publication.

Chart occurrence, box placement, connector geometry, pagination and
other layout information are derived during generation and shall not
become Family data.

# Chapter 5 -- Family Child Entity

## DB-029 Purpose

The Family Child entity represents the relationship between a Family and
a Person who is a child of that Family within the current working
genealogy.

It provides the structural information required to reconstruct the
children belonging to a parental Family unit.

Family Child is a relationship entity. It does not represent a separate
genealogical Person or a generated chart occurrence.

------------------------------------------------------------------------

## DB-030 Required Information

Each Family Child relationship shall contain the following logical
information:

  -----------------------------------------------------------------------
  Field                               Description
  ----------------------------------- -----------------------------------
  Family ID                           Reference to the Family.

  Child Person ID                     Reference to the Person acting as a
                                      child of that Family.

  Child Sequence                      Preserves the child's position
                                      within the source Family record.
  -----------------------------------------------------------------------

No independent Family Child identifier is logically required.

The relationship is naturally identified by the combination of Family ID
and Child Person ID.

The Physical Database Design shall determine the exact implementation of
this relationship identity.

------------------------------------------------------------------------

## DB-031 Relationship Cardinality

Each Family Child relationship shall associate:

-   exactly one Family; and
-   exactly one Person acting as a child of that Family.

A Family may have zero or more Family Child relationships.

A Person may participate as a child in zero or more Families where
supported by the source genealogy.

A Person may participate as a child in one Family while also
participating as a parent in other Families.

Family Child relationships belong to the current working genealogy and
are rebuilt when a successfully validated replacement GEDCOM is
imported.

------------------------------------------------------------------------

## DB-032 Child Sequence

Child Sequence shall preserve the order in which children are supplied
by the source genealogy.

For GEDCOM imports, Child Sequence shall initially correspond to the
order of the `CHIL` references within the source Family record.

Child Sequence is source information.

It shall not by itself be interpreted as proof of biological birth
order.

It shall not be changed merely because the generator chooses a different
visual or publication order.

------------------------------------------------------------------------

## DB-033 Publication Ordering

The chart generator shall determine the displayed order of children
according to the approved publication-ordering rule.

Where reliable birth-date information is available, chronological birth
order may be derived from Person records.

Where birth dates are incomplete, approximate, unavailable, or
insufficient to establish chronological order, the preserved Child
Sequence may be used according to the generation rules.

Any publication ordering derived by the generator is temporary generated
information.

The original Child Sequence shall not be overwritten by a derived
publication order.

------------------------------------------------------------------------

## DB-034 Relationship Uniqueness

The same Person shall not appear more than once as a child of the same
Family within the current working genealogy.

The combination of:

-   Family ID; and
-   Child Person ID

shall therefore uniquely identify a Family Child relationship.

No separate logical surrogate identity is required for Family Child.

This does not prevent the Physical Database Design from choosing
implementation mechanisms necessary for the selected DBMS, but no
independent Family Child identity shall be introduced without a
demonstrated requirement.

------------------------------------------------------------------------

## DB-035 Referential Integrity

Every Family ID in Family Child shall reference an existing Family in
the current working genealogy.

Every Child Person ID shall reference an existing Person in the current
working genealogy.

A Family Child relationship shall not exist without both referenced
records.

When the current genealogy is replaced by a successful GEDCOM import,
Family Child relationships shall be replaced as part of the same
working-genealogy replacement operation.

------------------------------------------------------------------------

## DB-036 No Duplicated Person Information

Family Child shall not duplicate information belonging to Person.

It shall not contain:

-   child name;
-   sex;
-   birth date;
-   death date;
-   Publication Person ID; or
-   other Person attributes.

This information shall always be obtained from the referenced Person.

Likewise, Family Child shall not store generated presentation
information such as:

-   chart coordinates;
-   box positions;
-   connector geometry;
-   page assignment; or
-   generated display order.

------------------------------------------------------------------------

## Design Principle -- Source Relationship Versus Generated Placement

Family Child describes only the structural statement:

> **This Person is a child of this Family.**

Child Sequence additionally preserves relevant ordering supplied by the
source genealogy.

Information describing the Person belongs to Person.

Information describing the parental unit belongs to Family.

Information determining where or how the child appears in a generated
chart belongs to the generation process.

The database therefore preserves the source relationship and source
sequence while leaving visual arrangement to regeneration.

# Chapter 6 -- Theme Property Entity

## DB-037 Purpose

Theme Property represents the persistent visual and layout configuration
used when generating the Family Book.

Version 1 shall have one editable current Theme configuration.

The Theme is not represented as a separately identified or versioned
Theme entity. Instead, the current Theme is represented by the
collection of Theme Property records.

Changing Theme Property values shall change future generated output
without modifying the current working genealogy.

------------------------------------------------------------------------

## DB-038 Theme Property Scope

Theme Properties may define publication characteristics including:

-   page size;
-   permitted page orientations;
-   page margins;
-   Person box dimensions;
-   minimum Person box dimensions;
-   horizontal and vertical spacing;
-   fonts;
-   font sizes;
-   text styles;
-   colors;
-   borders;
-   relationship-line styles; and
-   other visual or layout properties required by the publication.

The detailed catalogue of supported properties and their permitted
values shall be defined by the Theme Specification and implemented
through Theme Property.

Theme Property shall describe persistent visual and layout rules,
preferences, and constraints, not technical production requirements or
the calculated result of a particular generation.

Technical production requirements imposed by an output environment,
printer, provider, or production standard shall belong to Production
Profile or Production Profile Value.

Where a technical production requirement affects available publication
layout, the generation process shall apply that requirement as a
constraint on the Theme-driven layout rather than duplicate the
requirement as Theme configuration.

For example, a required production bleed dimension belongs to Production
configuration. Theme and generation logic may determine how backgrounds,
artwork, or other publication content extend into the resulting bleed
area, but Theme Property shall not independently define the required
production bleed dimension.

------------------------------------------------------------------------

## DB-039 Current Theme Model

Version 1 shall maintain one current editable Theme.

No separate Theme selection is required.

The current Theme participates directly in publication generation.

Changing the Theme shall not modify:

-   Person records;
-   Family records;
-   Family Child relationships;
-   GEDCOM source information; or
-   genealogical relationships.

A Theme change affects subsequent generation.

If a generated PDF does not have the desired appearance, the Theme shall
be adjusted and the publication regenerated.

The generated PDF itself shall not become the place where Theme
corrections are maintained.

------------------------------------------------------------------------

## DB-040 Theme Property Definition and Value

Each Theme Property shall identify a supported configurable property and
hold its current configured setting.

Logical information may include:

  -----------------------------------------------------------------------
  Information                         Purpose
  ----------------------------------- -----------------------------------
  Property Code                       Stable application identifier for
                                      the supported Theme property.

  Group                               Logical grouping of related
                                      properties where required.

  Data Type                           Type of value accepted by the
                                      property.

  Unit                                Measurement unit where applicable.

  Value Mode                          Indicates whether the property uses
                                      a single value or another supported
                                      value form.

  Display Order                       Ordering metadata where required by
                                      the configuration interface.

  Current Value                       Current configured value where the
                                      property uses a single value.

  Minimum Value                       Lower bound where the property
                                      represents an allowed range or
                                      constraint.

  Preferred Value                     Preferred value where applicable.

  Maximum Value                       Upper bound where the property
                                      represents an allowed range or
                                      constraint.
  -----------------------------------------------------------------------

The exact physical representation and typing of these values shall be
defined in the Physical Database Design.

A separate Theme Value entity is not logically required for Version 1.

------------------------------------------------------------------------

## DB-041 Theme Identity and Versioning

Version 1 shall not require:

-   a separate Theme ID;
-   a Theme Name as database identity;
-   Theme versions;
-   Theme-version history;
-   Theme-version value records; or
-   Publication-specific Theme override records.

The current collection of Theme Property values is the Theme used for
the next generation.

If Theme settings change, future publications shall use the changed
settings.

Previously generated PDFs remain independent output files and do not
require the database to retain the previous Theme state merely because
those PDFs exist.

Where controlled production evidence requires information about a
retained output, that responsibility belongs to Production Artifact
rather than to a general Theme-versioning subsystem.

------------------------------------------------------------------------

## DB-042 Layout Constraints

Theme Property may provide numerical constraints used by the
chart-generation engine.

Examples include:

-   Person box width and height;
-   minimum Person box dimensions;
-   minimum spacing between Person boxes;
-   minimum generation spacing;
-   connector spacing; and
-   printable margins.

Theme values may express fixed values, preferences, minimums, maximums,
or other approved constraints required by the layout engine.

These values define permitted or preferred layout conditions.

They shall not determine the actual position of individual publication
objects.

------------------------------------------------------------------------

## DB-043 Automatic Layout Decisions

Properties determined dynamically for a particular Family chart or
generated publication shall not be stored as permanent Theme Properties.

Examples include:

-   actual Person-box coordinates;
-   actual connector routes;
-   number of child rows selected for a chart;
-   actual chart orientation selected during generation;
-   number of pages required by a chart;
-   page breaks;
-   pagination;
-   generated index entries; and
-   placement of repeated Person occurrences.

These values are derived by the generation process.

They may exist temporarily while generating the publication but shall
not become authoritative Theme configuration.

------------------------------------------------------------------------

## DB-044 Theme and Rendering

Theme Property shall remain logically independent of the rendering
engine.

Theme configuration shall describe required appearance and layout
constraints rather than contain renderer-specific instructions.

For example, the logical Theme may specify:

> Person box width = 45 mm

rather than:

> CSS width = 170px

The generation and rendering layers shall translate the logical Theme
configuration into the representation required by the selected renderer.

This separation allows the persistent Theme model to remain independent
of a specific HTML, CSS, SVG, PDF, or other rendering implementation.

------------------------------------------------------------------------

## Design Principle -- Configure, Generate, Regenerate

Theme Property defines the current publication visual rules and layout
constraints.

The Generator determines the actual layout.

The Renderer implements the visual result.

These responsibilities shall remain separate.

The Theme stores **how Family Book should attempt to generate the
publication**, not the generated geometry itself.

When the visual result is unsatisfactory:

``` text
Generated PDF
      |
      v
Adjust Theme Property
      |
      v
Regenerate
      |
      v
New PDF
```

No Theme history or generated-layout persistence is required merely to
support this regeneration workflow.

# Chapter 7 -- Relationships and Data Integrity

## DB-045 Logical Model

The Version 1 logical data model consists of the following persistent
logical entities:

### Source Provenance

-   Import

### Working Genealogy

-   Person
-   Family
-   Family Child

### Publication Configuration

-   Publication
-   Publication Content

### Theme Configuration

-   Theme Property

### Production Configuration

-   Production Profile
-   Production Profile Value

### Controlled Production Output

-   Production Artifact

Person, Family and Family Child together represent the current working
genealogy.

The remaining entities provide persistent provenance, publication
configuration, visual configuration, production configuration, and
controlled output evidence required by Family Book.

The logical model shall not include a separate Project entity.

Generated chart and page structures are not persistent logical entities.

------------------------------------------------------------------------

## DB-046 Entity Relationships

The principal persistent relationships are:

``` text
CURRENT WORKING GENEALOGY

Person
  ^
  |
  +------ Family.parent_1
  |
  +------ Family.parent_2
  |
  +------ Family Child.child_person
                    ^
                    |
Family -------------+


PUBLICATION CONFIGURATION

Publication
    |
    +------ Publication Content


PRODUCTION CONFIGURATION

Production Profile
    |
    +------ Production Profile Value


CONTROLLED OUTPUT

Production Artifact
    |
    +------ Production Profile
             where the retained artifact records
             the production context used
```

Import describes the provenance of the current working genealogy.

Theme Property collectively represents the single current editable Theme
and therefore does not require a parent Theme entity.

Genealogy, Publication configuration, Theme configuration, and a
selected Production Profile are combined by the generation process.

Their participation in generation shall not, by itself, create permanent
ownership relationships between those logical areas.

In particular, Publication shall not require a permanent Theme reference
or a permanent Production Profile reference merely because those inputs
are used together during generation.

------------------------------------------------------------------------

## DB-047 Cardinalities

The following logical cardinalities shall apply:

  -----------------------------------------------------------------------
  Relationship                        Cardinality
  ----------------------------------- -----------------------------------
  Family -\> Parent Person 1          Many -\> Zero or One Person

  Family -\> Parent Person 2          Many -\> Zero or One Person

  Family -\> Family Child             One -\> Zero or Many

  Family Child -\> Child Person       Many -\> One Person

  Person -\> Parent Families          One -\> Zero or Many

  Person -\> Child Families           One -\> Zero or Many

  Publication -\> Publication Content One -\> Zero or Many

  Production Profile -\> Production   One -\> Zero or Many
  Profile Value                       

  Production Profile -\> Production   One -\> Zero or Many retained
  Artifact                            controlled artifacts, where profile
                                      association is retained
  -----------------------------------------------------------------------

Version 1 conceptually contains:

-   one current Import provenance context;
-   one current working genealogy;
-   one Publication configuration;
-   one current editable Theme represented by Theme Property;
-   zero or more Production Profiles; and
-   zero or more retained controlled Production Artifacts.

The exact physical enforcement of singleton concepts shall be defined by
the Physical Database Design.

------------------------------------------------------------------------

## DB-048 Person Uniqueness

Within the current working genealogy:

-   Person ID shall be unique.
-   GEDCOM Person ID shall be unique when present and when the source
    semantics permit uniqueness.
-   Publication Person ID shall be unique when assigned.

Names shall not be required to be unique.

Two or more individuals may legitimately have identical names.

Person ID and Publication Person ID stability apply within the current
working genealogy according to their respective lifecycle rules.

Publication Person IDs shall remain stable during regeneration while the
current working genealogy remains in effect.

Neither internal Person IDs nor Publication Person IDs are required to
be reconciled with identifiers belonging to a genealogy that has been
replaced by a later successful GEDCOM import.

------------------------------------------------------------------------

## DB-049 Family Uniqueness

Within the current working genealogy:

-   Family ID shall be unique.
-   GEDCOM Family ID shall be unique when present and when the source
    semantics permit uniqueness.
-   Publication Family ID shall be unique when assigned.

The combination of the two parent references shall not be required to be
unique.

The database shall not infer that two Family records represent the same
Family merely because they reference the same parents.

Publication Family IDs shall remain stable during regeneration while the
current working genealogy remains in effect.

Neither internal Family IDs nor Publication Family IDs are required to
be reconciled with identifiers belonging to a genealogy that has been
replaced by a later successful GEDCOM import.

------------------------------------------------------------------------

## DB-050 Family Child Uniqueness

A Person shall occur at most once as a child within the same Family.

The combination of:

-   Family ID; and
-   Child Person ID

shall therefore uniquely identify the Family Child relationship.

No separate logical Family Child identity is required.

Child Sequence shall not form part of the relationship identity.

------------------------------------------------------------------------

## DB-051 Referential Integrity

All persistent relationships shall reference valid records.

For the working genealogy, the database shall prevent:

-   a Family referencing a nonexistent Parent Person 1;
-   a Family referencing a nonexistent Parent Person 2;
-   a Family Child relationship referencing a nonexistent Family; and
-   a Family Child relationship referencing a nonexistent Person.

For other persistent configuration areas, the database shall likewise
prevent orphaned dependent records, including:

-   Publication Content without its required Publication context where
    such a physical relationship is used;
-   Production Profile Value without its Production Profile; and
-   Production Artifact references to nonexistent persistent entities
    where such references are retained by the final physical design.

Broken persistent references shall not be permitted in the operational
database.

------------------------------------------------------------------------

## DB-052 Unknown Parents

An unknown parent shall be represented by the absence of the
corresponding parent reference.

The application shall not create artificial Person records such as:

-   Unknown Father;
-   Unknown Mother; or
-   Unnamed Parent

solely to satisfy database relationships.

The absence of one parent shall not prevent a valid Family from
existing.

------------------------------------------------------------------------

## DB-053 Self-Relationships

A Person shall not be permitted to:

-   occupy both a parent role and child role in the same Family in a
    logically self-referential manner;
-   be their own parent; or
-   otherwise create a direct genealogy self-reference.

Such conditions shall be treated as genealogy validation errors.

The exact validation mechanism may be implemented during import,
validation, or through physical constraints where practical.

------------------------------------------------------------------------

## DB-054 Circular Genealogy

The genealogy shall not contain ancestry cycles.

A Person shall not ultimately become their own ancestor through any
chain of Family relationships.

Cycle detection may be performed during import or genealogy validation
rather than through a simple database constraint.

A replacement GEDCOM shall not become the current working genealogy if
required validation determines that it violates approved
genealogy-integrity rules.

------------------------------------------------------------------------

## DB-055 Replacement and Deletion Integrity

Normal record deletion shall never leave broken persistent references.

Within the working genealogy:

-   deleting a Person referenced by a Family or Family Child
    relationship shall require the related genealogy structure to be
    resolved first;
-   deleting a Family shall remove or otherwise resolve its dependent
    Family Child relationships; and
-   deletion behavior shall never leave orphaned genealogy
    relationships.

A successful GEDCOM replacement is different from ordinary interactive
record deletion.

During replacement, Person, Family, Family Child, and current Import
provenance may be rebuilt as one controlled operation.

The replacement process shall preserve transactional integrity so that a
failed replacement does not leave a partially replaced genealogy.

The Physical Database Design shall define the exact transaction and
foreign-key behavior.

------------------------------------------------------------------------

## DB-056 Source Traceability

GEDCOM identifiers are source-reference values.

Internal genealogy relationships shall use application relational
identifiers rather than GEDCOM identifiers.

The application shall not depend on GEDCOM identifiers for relational
integrity.

GEDCOM identifiers may be retained to:

-   trace a Person or Family back to the current source GEDCOM;
-   support diagnostics;
-   support import validation; and
-   assist investigation of source data.

Source traceability does not imply cross-import identity reconciliation.

------------------------------------------------------------------------

## DB-057 Publication Independence

The database shall not permanently store generated publication layout
merely because a publication has been generated.

The following shall not form part of the authoritative genealogy or
persistent publication configuration:

-   page numbers;
-   chart coordinates;
-   Person-box coordinates;
-   connector paths;
-   generated page breaks;
-   printed occurrences;
-   dynamically selected chart orientation;
-   generated HTML;
-   generated SVG; or
-   generated PDF content as editable application state.

These are derived during publication generation.

A generated PDF may be retained as a file.

Where a retained PDF is deliberately accepted as a controlled production
output, Production Artifact may retain the evidence required to identify
and verify that output.

This does not convert the generated layout into editable database state.

------------------------------------------------------------------------

## DB-058 Derived Information

Information that can be reliably derived from authoritative stored data
should not be duplicated unless required for performance, controlled
production evidence, or another documented reason.

Examples of normally derived information include:

-   number of children in a Family;
-   number of Families associated with a Person;
-   whether a Person appears in multiple Families;
-   number of printed occurrences;
-   number of pages required by a chart;
-   generated page assignments;
-   connector geometry; and
-   generated index entries.

Such values shall normally be calculated when required.

A derived value shall become persistent only when an approved
requirement establishes a reason for persistence.

------------------------------------------------------------------------

## DB-059 Configuration Independence

Publication, Theme, and Production configuration describe different
responsibilities.

Publication describes the book and its persistent authored content.

Theme Property describes current visual and layout rules.

Production Profile and Production Profile Value describe technical
output requirements.

These areas shall remain logically separate.

The fact that they are combined during generation shall not require
permanent ownership relationships among them.

This permits the user to:

-   change Publication configuration and regenerate;
-   change Theme configuration and regenerate; or
-   select or change a Production Profile and regenerate

without altering the current working genealogy.

------------------------------------------------------------------------

## DB-060 Controlled Output Integrity

Production Artifact shall represent only a deliberately retained
controlled production output.

An ordinary experimental generation does not require a Production
Artifact record.

Where a Production Artifact is retained, the logical model may preserve
information required to identify and verify that exact output, such as:

-   file identity or reference;
-   checksum;
-   generation timestamp;
-   relevant production standard;
-   renderer identity/version;
-   validation or preflight result; and
-   approval information where required.

The logical scope of Production Artifact information is defined in the
Production Artifact logical definition in Chapter 13.

The Physical Database Design shall determine the exact physical fields,
data types, constraints, and representation required to implement that
logical scope.

Production Artifact shall not become a general version-history mechanism
for genealogy, Publication, or Theme.

------------------------------------------------------------------------

## Design Principle -- Current Authoritative State and Regeneration

The database shall preserve the minimum authoritative or intentionally
persistent information required to generate the Family Book and to
retain justified controlled production evidence.

Genealogy relationships shall be explicit.

Internal identities shall remain valid within the current working
genealogy but need not survive complete successful genealogy replacement
unless a separate approved requirement explicitly requires such
stability.

Source identifiers shall preserve traceability without becoming
relational keys.

Generated publication information shall remain derived.

When genealogy, Publication, Theme, or production configuration changes,
Family Book shall generate a new output from the resulting current state
rather than edit the previously generated publication.

# Chapter 8 -- Import Entity

## DB-061 Purpose

The Import entity records the provenance of the authoritative GEDCOM
source from which the current working genealogy was constructed.

Import describes the current source context.

It is not a historical archive of all GEDCOM files previously imported
into the database.

------------------------------------------------------------------------

## DB-062 Current Import Model

Version 1 shall maintain one current Import provenance context
corresponding to the current working genealogy.

A successfully validated replacement GEDCOM import shall replace:

-   the current Person data;
-   the current Family data;
-   the current Family Child relationships; and
-   the current Import provenance.

The replacement shall occur as one controlled operation.

If validation or replacement fails, the previous working genealogy and
its Import provenance shall remain intact.

------------------------------------------------------------------------

## DB-063 Import Provenance Information

Import shall preserve source information required to identify and trace
the current GEDCOM input.

Logical information may include:

  -----------------------------------------------------------------------
  Information                         Purpose
  ----------------------------------- -----------------------------------
  Source Filename                     Original name of the imported
                                      GEDCOM file.

  Source Checksum                     Fingerprint used to identify the
                                      exact imported source file.

  GEDCOM Version                      Detected GEDCOM version used to
                                      select the appropriate parser.

  Imported At                         Date and time at which the current
                                      source was successfully imported.

  Import Statistics                   Relevant counts or summary
                                      information where justified.

  Validation Information              Import validation information where
                                      persistence is justified.
  -----------------------------------------------------------------------

The exact physical fields shall be defined in the Physical Database
Design.

------------------------------------------------------------------------

## DB-064 GEDCOM Version Detection

The application shall detect the GEDCOM version before parsing genealogy
records.

The detected version shall determine the appropriate import parser or
interpretation rules.

Version-specific parsing differences shall be handled by the import
layer.

The logical genealogy model shall remain independent of GEDCOM version
wherever possible.

The detected GEDCOM version shall be retained as source provenance.

------------------------------------------------------------------------

## DB-065 Source Authority

GEDCOM is authoritative for genealogy imported into Family Book.

Person, Family, and Family Child are working relational representations
of the current authoritative source genealogy.

Family Book shall not treat manual correction of imported genealogy
inside the generated PDF as a substitute for correcting the
authoritative source.

Where a genealogy error is discovered:

``` text
Correct authoritative genealogy
          |
          v
Export corrected GEDCOM
          |
          v
Import
          |
          v
Replace current working genealogy
          |
          v
Regenerate
```

------------------------------------------------------------------------

## DB-066 No Cross-Import Reconciliation

Version 1 shall not require reconciliation between records from the
previous working genealogy and records from a newly imported GEDCOM.

In particular, the application shall not require:

-   old Person IDs to be matched to new Person IDs;
-   old Family IDs to be matched to new Family IDs;
-   old GEDCOM XREF values to remain unchanged;
-   internal relational identifiers to survive replacement; or
-   a permanent history of previous imported genealogy rows.

The new successfully imported source becomes the current working
genealogy.

------------------------------------------------------------------------

## DB-067 Import History

Version 1 does not require persistent history of previous GEDCOM
imports.

The database is designed around the current authoritative working state.

If operational logging is required for diagnostics, such logging shall
remain separate from the logical genealogy model unless an approved
requirement establishes a need for persistent import history.

------------------------------------------------------------------------

## DB-068 Import and Persistent Configuration

Replacing the working genealogy shall not, by itself, replace persistent
Family Book configuration.

The following shall remain independent of genealogy replacement:

-   Publication configuration;
-   Publication Content;
-   Theme Property configuration;
-   Production Profiles;
-   Production Profile Values; and
-   retained Production Artifacts.

A new GEDCOM import changes the genealogy source and working genealogy.

It does not imply that the user wants to discard the book design,
authored content, Theme settings, printer profiles, or previously
retained controlled output evidence.

------------------------------------------------------------------------

## Design Principle -- Validate, Replace, Regenerate

Import shall follow the conceptual lifecycle:

``` text
NEW GEDCOM
    |
    v
Detect version
    |
    v
Parse and validate
    |
    +-- failure --> preserve existing working state
    |
    v
Successful validation
    |
    v
Replace current genealogy + Import provenance
    |
    v
Regenerate when requested
```

The Import entity records where the current working genealogy came from.

It does not own the genealogy as a historical parent entity and does not
create a requirement to preserve obsolete imported datasets.

# Chapter 9 -- Publication Entity

## DB-069 Purpose

The Publication entity stores the persistent book-level configuration
describing the Family Book to be generated.

Version 1 shall maintain one current Publication configuration per
database.

Publication describes the book as an intended publication. It does not
represent a particular generated PDF, a publication-history record, or a
stored generated layout.

------------------------------------------------------------------------

## DB-070 Publication Scope

Publication may contain persistent book-level information including:

-   title;
-   subtitle where applicable;
-   author where applicable;
-   publisher where applicable;
-   intended publication date where applicable;
-   description where applicable; and
-   other approved book-level settings required by Family Book.

The exact logical information required by Publication shall be limited
to approved publication requirements.

Repeatable authored sections shall not be stored as repeating fields
within Publication. They shall be represented by Publication Content.

------------------------------------------------------------------------

## DB-071 Singleton Publication Model

Version 1 shall maintain one current Publication configuration.

The database is not required to support multiple independent
publications from the same working genealogy simultaneously.

The Publication configuration represents the book Family Book would
generate using the current genealogy and other selected generation
inputs.

The exact physical mechanism used to enforce or represent this singleton
concept shall be defined in the Physical Database Design.

A conventional multi-publication ownership hierarchy shall not be
introduced unless a future approved requirement requires it.

------------------------------------------------------------------------

## DB-072 Publication and Genealogy

Publication shall remain logically separate from the working genealogy.

Changing Publication configuration shall not modify:

-   Person;
-   Family;
-   Family Child; or
-   Import provenance.

Likewise, replacing the current genealogy shall not automatically
discard Publication configuration.

This allows a corrected GEDCOM to be imported and the same book
configuration to be used when generating the replacement publication.

------------------------------------------------------------------------

## DB-073 Publication and Theme

Publication shall not permanently own or reference a Theme merely
because Theme configuration is used during generation.

Version 1 has one current editable Theme represented by Theme Property.

The generation process combines Publication with the current Theme.

Changing Theme configuration affects subsequent generated output without
changing Publication itself.

Conceptually:

``` text
Publication
     +
Current Theme
     |
     v
Generation
```

No permanent Publication-to-Theme ownership relationship is required.

------------------------------------------------------------------------

## DB-074 Publication and Production Profile

Publication shall not permanently own a Production Profile.

Multiple Production Profiles may exist for different technical output
environments.

A Production Profile shall be selected when required for a generation or
controlled production operation.

Conceptually:

``` text
Publication
     +
Selected Production Profile
     |
     v
Generation
```

Changing the selected Production Profile shall not change the identity
or content of Publication.

A retained controlled Production Artifact may record the relevant
production context for that exact output where required.

------------------------------------------------------------------------

## DB-075 Publication Content

Repeatable authored sections associated with the Family Book shall be
represented through Publication Content.

Examples may include:

-   Dedication;
-   Preface;
-   Introduction;
-   Acknowledgements;
-   other approved front matter; and
-   other approved back matter.

Publication Content exists because these sections:

-   may occur independently;
-   may be enabled or disabled;
-   may have headings;
-   may require ordering; and
-   contain authored text that must persist across regeneration.

The detailed logical structure of Publication Content shall be defined
in the next chapter.

------------------------------------------------------------------------

## DB-076 Publication Versus Generated Output

Publication shall not store the calculated result of generation.

The following shall not become Publication attributes merely because
they are associated with a generated book:

-   generated page count;
-   generated chart count;
-   generated page breaks;
-   chart coordinates;
-   Person-box coordinates;
-   connector routes;
-   generated index entries;
-   generated HTML or SVG; or
-   generated PDF content.

These values are derived during generation.

A retained PDF is an output file.

Where that output is deliberately retained as a controlled production
artifact, the required evidence belongs to Production Artifact rather
than Publication.

------------------------------------------------------------------------

## DB-077 Publication Editing and Regeneration

Publication configuration is an upstream generation input.

If the user identifies a problem with book-level information or authored
publication configuration, the Publication or Publication Content shall
be corrected and the book regenerated.

Conceptually:

``` text
Generated PDF
      |
      | publication/content problem
      v
Publication / Publication Content
      |
      | correct configuration
      v
Regenerate
      |
      v
New PDF
```

The generated PDF shall not become the authoritative editable
representation of Publication.

------------------------------------------------------------------------

## DB-078 Publication History

Version 1 does not require Publication version history merely because
multiple PDFs have been generated over time.

The current Publication configuration describes what should be generated
now.

Previously generated PDFs may be retained independently by the user.

Controlled production evidence, where required, shall be represented by
Production Artifact and shall not require a general
Publication-versioning subsystem.

------------------------------------------------------------------------

## Design Principle -- Publication as Persistent Intent

Publication describes **what book Family Book intends to generate**.

Publication Content stores persistent authored sections of that book.

Theme Property describes how the book should look.

Production Profile describes technical output requirements.

The Generator derives the actual pages and layout.

The PDF is the generated result.

These responsibilities shall remain separate so that any upstream
configuration can be corrected and the publication regenerated without
treating the previous generated output as editable application state.

# Chapter 10 -- Publication Content Entity

## DB-079 Purpose

The Publication Content entity stores persistent authored sections that
form part of the Family Book but are not genealogy records.

Publication Content allows book sections to be maintained independently
from the generated PDF and reused whenever the publication is
regenerated.

Examples include:

-   Dedication;
-   Preface;
-   Introduction;
-   Acknowledgements;
-   other approved front matter; and
-   other approved back matter.

Publication Content is persistent authored input to generation.

------------------------------------------------------------------------

## DB-080 Relationship to Publication

Publication Content belongs logically to the current Publication
configuration.

Version 1 contains one current Publication configuration and zero or
more Publication Content items.

Conceptually:

``` text
Publication
     |
     +---- Publication Content
     +---- Publication Content
     +---- Publication Content
```

The Physical Database Design shall determine whether the singleton
Publication model requires an explicit Publication reference on every
Publication Content record.

A foreign key shall not be introduced merely to restate a singleton
relationship if the physical model can guarantee the context more
simply.

------------------------------------------------------------------------

## DB-081 Required Information

Each Publication Content item shall contain sufficient information to
identify, present, order, and enable the authored section.

Logical information shall include:

  -----------------------------------------------------------------------
  Information                         Purpose
  ----------------------------------- -----------------------------------
  Publication Content ID              Internal identity for the authored
                                      content item where required for
                                      editing and management.

  Content Type                        Identifies the semantic type of
                                      section.

  Heading                             Optional or required displayed
                                      heading according to the content
                                      type.

  Content                             Authored textual content of the
                                      section.

  Display Order                       Determines relative ordering among
                                      publication-content sections where
                                      required.

  Enabled                             Determines whether the section
                                      participates in generation.
  -----------------------------------------------------------------------

The exact physical field names, data types, nullability, and constraints
shall be defined in the Physical Database Design.

------------------------------------------------------------------------

## DB-082 Content Type

Content Type shall identify the role of the authored section.

Supported content types shall be controlled by the application rather
than treated as unrestricted arbitrary values.

Examples may include:

-   dedication;
-   preface;
-   introduction;
-   acknowledgements;
-   other approved front matter; and
-   other approved back matter.

The supported set shall be limited to content types required by the
approved publication design.

The logical model shall allow the Physical Database Design or
application layer to enforce the permitted values.

------------------------------------------------------------------------

## DB-083 Authored Content

The Content value shall store the authoritative authored text for the
Publication Content item.

The authored content shall persist independently of generated pages.

Regenerating the publication shall reuse the current authored content.

If the text is wrong, the Publication Content item shall be edited and
the publication regenerated.

The generated PDF shall not become the authoritative storage location
for authored Publication Content.

------------------------------------------------------------------------

## DB-084 Heading

A Publication Content item may have a heading where required by its
content type or publication design.

The heading belongs to the authored/configured publication content.

Visual characteristics of the heading, including:

-   font;
-   size;
-   weight;
-   color;
-   spacing; and
-   page-placement rules

shall not be stored as Publication Content attributes where those
characteristics are Theme responsibilities.

Publication Content defines **what the section says**.

Theme Property defines **how the section is presented**.

------------------------------------------------------------------------

## DB-085 Display Order

Publication Content may require a persistent Display Order so that
authored sections can be arranged predictably.

Display Order represents the intended semantic order of Publication
Content items.

It shall not represent:

-   generated page number;
-   calculated page position;
-   physical coordinates; or
-   a generated page break.

The generator may calculate the actual pages on which Publication
Content appears.

Those generated results shall not overwrite Display Order.

------------------------------------------------------------------------

## DB-086 Enabled State

A Publication Content item may be enabled or disabled.

An enabled item participates in publication generation according to the
applicable generation rules.

A disabled item remains persistent but is omitted from generated output.

Disabling a Publication Content item shall not delete its authored text.

This allows the user to temporarily omit a section and later re-enable
it without recreating its content.

------------------------------------------------------------------------

## DB-087 Repeatability

Publication Content shall support multiple persistent content items
where the publication design permits them.

The logical model shall not require all authored book material to be
compressed into fixed columns on Publication.

This separation allows:

-   independent editing;
-   independent enable/disable state;
-   explicit ordering;
-   content-type control; and
-   future extension of approved publication sections without expanding
    the Publication entity with repeating fields.

Whether a particular Content Type may occur once or multiple times shall
be determined by the approved publication rules and enforced at the
appropriate application or physical-design level.

------------------------------------------------------------------------

## DB-088 Separation from Genealogy

Publication Content shall not store genealogy facts belonging to Person,
Family, or Family Child.

Likewise, imported genealogy records shall not be used as storage for
authored book sections.

Correcting Publication Content shall not modify the current working
genealogy.

Replacing the current genealogy through a successful GEDCOM import shall
not automatically delete Publication Content.

This permits the same authored introduction, dedication, or other book
material to remain available when corrected genealogy is imported and
the book is regenerated.

------------------------------------------------------------------------

## DB-089 Separation from Theme

Publication Content shall not contain visual-style configuration that
belongs to Theme Property.

For example, Publication Content may contain:

``` text
Heading:
Our Family History

Content:
This book records...
```

but shall not itself define:

``` text
Heading font = ...
Heading size = ...
Heading color = ...
Top margin = ...
```

Those presentation rules belong to Theme Property.

This separation allows Theme changes to alter presentation without
changing authored content.

------------------------------------------------------------------------

## DB-090 Separation from Generated Layout

Publication Content shall not permanently store generation results such
as:

-   generated page number;
-   calculated vertical or horizontal position;
-   generated page break;
-   generated running header;
-   generated table-of-contents entry;
-   rendered HTML;
-   rendered SVG; or
-   rendered PDF fragment.

These are derived during generation.

The same Publication Content may therefore appear on different pages
after Theme, genealogy, production, or other generation inputs change.

------------------------------------------------------------------------

## DB-091 Editing and Regeneration

Publication Content follows the Family Book regeneration model.

``` text
Generated PDF
      |
      | authored-content problem
      v
Publication Content
      |
      | edit text / heading / order / enabled state
      v
Regenerate
      |
      v
New PDF
```

The application shall maintain the upstream authored content rather than
edit the generated PDF.

------------------------------------------------------------------------

## Design Principle -- Persistent Authorship, Derived Presentation

Publication Content stores authored book material that must survive
regeneration.

Its semantic type, text, heading, ordering, and enabled state are
persistent.

Its visual styling and generated page placement are derived from Theme
and generation logic.

This preserves a clear separation:

``` text
Publication Content
      |
      | what the book says
      v
Theme + Generator
      |
      | how and where it appears
      v
Generated PDF
```

# Chapter 11 -- Production Profile Entity

## DB-092 Purpose

The Production Profile entity stores a reusable set of technical output
requirements for a particular production environment.

A Production Profile may represent, for example:

-   a development or proofing environment;
-   a specific commercial printer;
-   a print-service provider;
-   a particular press-ready PDF requirement; or
-   another approved production target.

Production Profile describes **how an output must be prepared
technically**.

It does not describe genealogy, authored publication content, or visual
Theme design.

------------------------------------------------------------------------

## DB-093 Multiple Production Profiles

Unlike Publication and Theme, Version 1 may contain multiple Production
Profiles.

Examples include:

``` text
Development
Muscat Printer
Printer B
```

Each Production Profile represents the current known requirements for
that production environment.

The existence of multiple Production Profiles allows the same Family
Book to be generated for different technical destinations without
duplicating the genealogy, Publication configuration, or Theme
configuration.

------------------------------------------------------------------------

## DB-094 Production Profile Information

A Production Profile shall contain the persistent information required
to identify and describe the production environment.

Logical information may include:

  -----------------------------------------------------------------------
  Information                         Purpose
  ----------------------------------- -----------------------------------
  Production Profile ID               Internal identity of the reusable
                                      Production Profile.

  Name                                Human-readable name used to select
                                      the profile.

  Description                         Optional explanation of the profile
                                      or its intended use.

  Printer Name                        Name of the printer or production
                                      provider where applicable.

  Printer Reference                   External reference, job reference,
                                      specification reference, or similar
                                      identifier where applicable.

  PDF Standard                        Required PDF production standard
                                      where applicable.

  ICC Profile Reference               Reference to the required color
                                      profile where applicable.

  ICC Profile Checksum                Integrity fingerprint for the
                                      referenced ICC profile where
                                      required.

  ICC Profile Source                  Provenance or source information
                                      for the ICC profile where required.

  Enabled                             Indicates whether the Production
                                      Profile is currently available for
                                      selection.
  -----------------------------------------------------------------------

Additional production information already established by approved
production requirements may be retained where justified.

The exact physical fields, data types, constraints, and file-reference
strategy shall be defined in the Physical Database Design.

------------------------------------------------------------------------

## DB-095 Production Profile Values

Some production requirements may vary between Production Profiles and
may not justify dedicated columns on Production Profile.

Such requirements shall be represented through Production Profile Value.

Conceptually:

``` text
Production Profile
        |
        +---- Production Profile Value
        +---- Production Profile Value
        +---- Production Profile Value
```

Production Profile therefore contains stable profile-level identity and
core metadata.

Production Profile Value contains the variable technical requirements
belonging to that profile.

The detailed logical model for Production Profile Value shall be defined
in the next chapter.

------------------------------------------------------------------------

## DB-096 Current Requirements Model

A Production Profile represents the **current requirements** for its
production environment.

If a printer changes its technical requirements, the corresponding
Production Profile may be updated.

Future generations using that profile shall use the updated
requirements.

Version 1 shall not require a new Production Profile version merely
because one or more requirements changed.

The database therefore models current reusable production configuration
rather than a mandatory version history of every previous configuration
state.

------------------------------------------------------------------------

## DB-097 Production Profile Versioning

Version 1 shall not require:

-   Production Profile Version entities;
-   mandatory version numbers;
-   DRAFT / ACTIVE / SUPERSEDED version lifecycle;
-   immutable historical copies of every Production Profile change; or
-   a general Production Profile history subsystem.

If future regulatory, contractual, archival, or production requirements
establish a genuine need for profile version history, that capability
may be introduced through an approved design change.

Previously generated PDFs do not by themselves justify Production
Profile versioning.

Controlled evidence concerning an exact retained production output
belongs to Production Artifact.

------------------------------------------------------------------------

## DB-098 Enabled State

A Production Profile may be enabled or disabled.

An enabled Production Profile is available for selection during
generation or controlled production.

A disabled Production Profile remains stored but is not normally offered
for new generation.

Disabling a Production Profile shall not invalidate or delete Production
Artifacts that were previously generated using that profile.

The exact behavior of disabled profiles shall be defined by application
rules.

------------------------------------------------------------------------

## DB-099 Relationship to Publication

Publication shall not permanently own a Production Profile.

A Production Profile is selected as an input when a generation requires
that production environment.

Conceptually:

``` text
Current Genealogy
       +
Publication
       +
Current Theme
       +
Selected Production Profile
       |
       v
    Generate
```

The same Publication may therefore be generated using different
Production Profiles at different times.

No change to Publication identity or authored content is required merely
because a different Production Profile is selected.

------------------------------------------------------------------------

## DB-100 Relationship to Theme

Production Profile and Theme Property have separate responsibilities.

Theme Property describes visual and layout configuration.

Production Profile describes technical output requirements.

For example:

``` text
Theme Property
    -> Person box appearance
    -> typography
    -> spacing
    -> visual borders
    -> layout preferences

Production Profile
    -> PDF production standard
    -> printer requirements
    -> ICC/color-management requirements
    -> technical validation requirements
```

Where a technical production constraint affects generation, the
generator shall reconcile the applicable Theme and Production Profile
requirements according to approved generation rules.

This interaction shall not merge Theme and Production Profile into one
logical entity.

------------------------------------------------------------------------

## DB-101 Production Profile Selection

Selecting a Production Profile is a generation decision.

The selection determines which technical production requirements apply
to the output being generated.

The selection does not permanently alter:

-   the working genealogy;
-   Publication Content;
-   Theme Property; or
-   other Production Profiles.

Where an ordinary generated PDF is discarded, no permanent
generation-history record is required merely because a Production
Profile was selected.

Where an output is deliberately retained as a controlled Production
Artifact, the relevant production context may be retained with that
artifact.

------------------------------------------------------------------------

## DB-102 Production Validation

A Production Profile may define or reference requirements used during
technical validation or preflight.

Examples may include:

-   required PDF standard;
-   required color profile;
-   permitted or required output conditions;
-   technical limits;
-   mandatory production checks; and
-   other approved printer or press requirements.

The Production Profile describes the requirements.

The validation or preflight process evaluates a generated output against
those requirements.

The result of validating a particular retained controlled output belongs
to Production Artifact or its associated controlled evidence, not to the
Production Profile itself.

------------------------------------------------------------------------

## DB-103 Separation from Generated Output

Production Profile shall not store generated-output facts such as:

-   generated filename;
-   generated file checksum;
-   generation timestamp;
-   renderer version used for a particular output;
-   validation result for a particular generated file;
-   preflight result for a particular generated file; or
-   approval of a particular generated file.

Those facts describe a specific generated output and belong to
Production Artifact where persistence is required.

Production Profile stores reusable requirements.

Production Artifact stores evidence concerning a particular retained
controlled result.

------------------------------------------------------------------------

## DB-104 Editing and Regeneration

Production Profile follows the Family Book regeneration model.

If technical production requirements change:

``` text
Production requirement changes
          |
          v
Edit Production Profile
          |
          v
Generate again
          |
          v
New PDF
```

If the wrong Production Profile was selected:

``` text
Generated PDF
      |
      v
Select correct Production Profile
      |
      v
Regenerate
      |
      v
New PDF
```

The previous generated PDF is not edited to transform it into an output
for a different Production Profile.

------------------------------------------------------------------------

## Design Principle -- Reusable Current Production Requirements

A Production Profile is a reusable description of the **current
technical requirements** for an output environment.

Multiple Production Profiles may coexist.

They are independent of genealogy, Publication, and Theme.

The selected Production Profile participates in generation without
becoming permanent ownership of Publication.

Changes to production requirements are made upstream in the Production
Profile and applied by regeneration.

Evidence concerning an exact retained production output belongs to
Production Artifact rather than to a Production Profile version-history
system.

# Chapter 12 -- Production Profile Value Entity

## DB-105 Purpose

The Production Profile Value entity stores variable technical
requirements belonging to a Production Profile.

It exists because different production environments may define different
sets of technical requirements, and not every requirement justifies a
dedicated field on Production Profile.

Production Profile Value therefore provides a controlled mechanism for
representing profile-specific technical requirements while keeping
Production Profile focused on stable profile-level identity and core
metadata.

------------------------------------------------------------------------

## DB-106 Relationship to Production Profile

Each Production Profile Value shall belong to exactly one Production
Profile.

A Production Profile may contain zero or more Production Profile Values.

Conceptually:

``` text
Production Profile
        |
        +---- Production Profile Value
        +---- Production Profile Value
        +---- Production Profile Value
```

A Production Profile Value shall not exist independently of its
Production Profile.

Removing a Production Profile shall require its dependent Production
Profile Values to be removed or otherwise resolved so that orphaned
values cannot remain.

The exact physical foreign-key and deletion behavior shall be defined in
the Physical Database Design.

------------------------------------------------------------------------

## DB-107 Required Information

Each Production Profile Value shall contain sufficient information to
identify the technical requirement and its configured value.

Logical information may include:

  -----------------------------------------------------------------------
  Information                         Purpose
  ----------------------------------- -----------------------------------
  Production Profile                  Identifies the Production Profile
                                      to which the value belongs.

  Property Code                       Stable application identifier for
                                      the technical production property.

  Category                            Logical grouping of related
                                      production requirements where
                                      required.

  Requirement Level                   Indicates the significance or
                                      enforcement level of the
                                      requirement where applicable.

  Value                               Configured value for the technical
                                      requirement.
  -----------------------------------------------------------------------

The exact physical representation, data typing, constraints, and
controlled values shall be defined in the Physical Database Design.

------------------------------------------------------------------------

## DB-108 Relationship Identity

A separate independent Production Profile Value identity is not
logically required merely because the relationship is implemented as a
separate table.

A Production Profile Value is conceptually identified by:

-   the Production Profile to which it belongs; and
-   the Property Code identifying the technical requirement.

Therefore, within one Production Profile, the same Property Code shall
normally occur at most once unless an approved requirement explicitly
defines a repeatable production property.

The Physical Database Design shall determine the exact key
implementation.

No surrogate Production Profile Value identifier shall be introduced
without a demonstrated requirement.

------------------------------------------------------------------------

## DB-109 Property Code

Property Code shall be a stable application identifier for a supported
technical production requirement.

Examples may include properties relating to:

-   bleed requirements;
-   image-resolution requirements;
-   color-space requirements;
-   ink or coverage limits;
-   font-embedding requirements;
-   transparency requirements;
-   page-box requirements;
-   technical PDF restrictions; or
-   other approved production requirements.

The exact supported catalogue shall be defined by the applicable
production specification and application configuration.

Property Code shall describe the semantic requirement rather than a
renderer-specific implementation instruction.

------------------------------------------------------------------------

## DB-110 Controlled Property Semantics

Production Profile Value shall not become an unrestricted arbitrary
key/value store.

Each supported Property Code shall have known semantics defined by the
application or production specification.

Those semantics may define:

-   expected data type;
-   unit where applicable;
-   permitted values;
-   validation rules;
-   whether the property is mandatory or optional;
-   whether a Requirement Level is applicable; and
-   how the property participates in generation or preflight.

The Physical Database Design and application validation shall enforce
these semantics at the appropriate level.

------------------------------------------------------------------------

## DB-111 Category

Category may be used to group related technical requirements for
configuration, validation, or presentation.

Examples may include:

-   PDF;
-   color;
-   images;
-   fonts;
-   page geometry;
-   transparency;
-   preflight; or
-   another approved production category.

Category shall not replace Property Code as the identity of the
technical requirement.

Where Category can be reliably derived from Property Code, the Physical
Database Design shall consider whether storing it is justified.

------------------------------------------------------------------------

## DB-112 Requirement Level

Where applicable, Requirement Level may describe how strongly a
production requirement must be enforced.

Examples may include concepts such as:

-   mandatory;
-   recommended; or
-   informational.

The exact permitted values and semantics shall be defined by the
approved production rules.

Requirement Level shall not be used as a substitute for actual
validation logic.

Where a production property has a fixed requirement level defined by its
property definition, the Physical Database Design shall consider whether
repeating the level on every profile value is necessary.

------------------------------------------------------------------------

## DB-113 Value

Value shall contain the configured setting for the technical production
requirement.

The logical model does not require all production values to share the
same conceptual data type.

Depending on Property Code, a value may represent:

-   a number;
-   a Boolean state;
-   a controlled textual value;
-   a measurement;
-   a threshold;
-   a standard identifier; or
-   another approved technical setting.

The Physical Database Design shall define a representation that
preserves validation and type safety as far as practical.

The use of a flexible value representation shall not permit unsupported
arbitrary properties.

------------------------------------------------------------------------

## DB-114 Units

Where a technical requirement uses a measurement unit, the unit shall
normally be defined by the semantics of Property Code rather than
repeated independently on every Production Profile Value.

For example, if a property is defined as:

``` text
minimum_bleed_mm
```

or is otherwise defined by the production-property catalogue as a
millimetre measurement, each profile value does not need to redefine the
unit.

A unit shall be stored with an individual value only where the approved
requirement genuinely permits different units for the same Property
Code.

This avoids contradictory combinations of property meaning and unit.

------------------------------------------------------------------------

## DB-115 Separation from Production Profile Core Fields

Production Profile Value shall be used for variable technical
requirements.

Stable profile-level information that is intrinsic to the Production
Profile shall remain on Production Profile.

Examples include:

``` text
Production Profile
    -> profile identity
    -> name
    -> printer/provider identity
    -> core PDF standard where approved as a core field
    -> ICC profile reference where approved as a core field
    -> enabled state

Production Profile Value
    -> variable technical requirements
    -> thresholds
    -> controlled production settings
```

The Physical Database Design shall avoid storing the same requirement
simultaneously as both a dedicated Production Profile field and a
Production Profile Value.

------------------------------------------------------------------------

## DB-116 Separation from Validation Results

Production Profile Value describes **what is required**.

It shall not store the result of evaluating a particular generated PDF.

For example:

``` text
Production Profile Value
    minimum_image_resolution = required threshold

Production Artifact / validation evidence
    actual output passed or failed the requirement
```

Results concerning a specific retained controlled output belong to
Production Artifact or its associated validation evidence where
persistence is required.

------------------------------------------------------------------------

## DB-117 Editing and Regeneration

Changing a Production Profile Value changes the current requirements of
its Production Profile.

Future generation using that Production Profile shall use the changed
requirement.

Conceptually:

``` text
Production requirement changes
          |
          v
Edit Production Profile Value
          |
          v
Generate again
          |
          v
New PDF
```

The previous generated PDF is not edited.

No Production Profile version shall be created merely because a value
changed unless a future approved requirement introduces explicit
versioning.

------------------------------------------------------------------------

## DB-118 Independence from Theme Property

Production Profile Value and Theme Property may both influence
generation, but they describe different kinds of configuration.

Theme Property describes publication appearance and layout preferences
or constraints.

Production Profile Value describes technical output requirements imposed
by the selected production environment.

A production requirement shall not be moved into Theme merely because it
affects layout, and a visual Theme preference shall not be moved into
Production Profile merely because the final output is printed.

Where the two interact, technical production requirements shall constrain
the permitted generated output, while Theme Property shall determine the
visual and layout intent within those constraints.

For example:

    Production Profile Value
        -> required bleed = 3 mm

    Theme Property / generation logic
        -> determine how publication backgrounds or artwork extend
           through the available bleed area

The required bleed dimension belongs to Production configuration and
shall not be duplicated as an independent Theme Property.

Where a Theme preference cannot satisfy a mandatory Production Profile
requirement, the mandatory production requirement shall take precedence.

The generation or validation process shall detect incompatible
configuration where it cannot produce output satisfying both the Theme
and the selected Production Profile.

The exact precedence and compatibility rules for supported properties
shall be defined by the applicable generation and production
specifications.

------------------------------------------------------------------------

## Design Principle -- Controlled Flexible Requirements

Production Profile Value provides flexibility without turning the
database into an uncontrolled generic key/value system.

Each value belongs to a Production Profile and corresponds to a known
technical Property Code.

The property semantics define what the value means, how it is validated,
and what unit or type applies.

The Production Profile stores reusable current requirements.

The generator and validation process consume those requirements.

Evidence concerning the result of a particular controlled output belongs
to Production Artifact.

# Chapter 13 -- Production Artifact Entity

## DB-119 Purpose

The Production Artifact entity records evidence for a generated PDF that
has been deliberately retained as a controlled production output.

Production Artifact shall not represent every Generate operation.

Most generated PDFs may be reviewed, discarded, or regenerated without
creating persistent artifact records.

A Production Artifact is created only when an output is intentionally
retained under the application's controlled production process.

------------------------------------------------------------------------

## DB-120 Ordinary Output Versus Controlled Artifact

Family Book distinguishes between an ordinary generated output and a
controlled Production Artifact.

``` text
GENERATE
   |
   v
  PDF
   |
   +---- discard / regenerate
   |          |
   |          +---- no Production Artifact required
   |
   +---- deliberately retain as controlled output
              |
              v
       Production Artifact
```

The existence of a generated PDF shall therefore not automatically
create database history.

Production Artifact exists to preserve justified evidence concerning an
exact retained output.

------------------------------------------------------------------------

## DB-121 Required Information

A Production Artifact shall contain sufficient information to identify
and verify the retained controlled output and its relevant production
context.

Logical information may include:

| Information | Purpose |
|---|---|
| Production Artifact ID | Internal identity of the retained controlled artifact. |
| Production Profile | Production Profile associated with the controlled output where required. |
| File Name / File Reference | Identifies or locates the retained PDF. |
| File Checksum | Fingerprint used to verify the exact retained file. |
| Generated At | Date and time at which the retained output was generated. |
| PDF Standard | Relevant PDF standard applied or verified for the output. |
| Renderer Name | Renderer used to produce the output where required. |
| Renderer Version | Renderer version used to produce the output where required. |
| Validation Result | Relevant validation result where persistence is required. |
| Preflight Result | Relevant production-preflight result where persistence is required. |
| Approved At | Date and time of approval where an approval process is required. |

These information categories define the logical scope available to
Production Artifact in Version 1.

A Production Artifact shall contain only the information required by the
applicable controlled-production requirements.

The Physical Database Design shall determine the exact physical fields,
data types, nullability, constraints, and representation used for the
required information.

Information not justified by the controlled-production requirements
shall not be persisted merely because Production Artifact provides a
possible logical location for it.

------------------------------------------------------------------------

## DB-122 Artifact Identity

Each retained controlled Production Artifact shall have an internal
identity.

Unlike relationship entities such as Family Child or Production Profile
Value, a Production Artifact represents a distinct retained event/output
and therefore may require independent identity.

The file checksum shall identify the exact retained file content for
integrity purposes.

Artifact identity and file checksum have different responsibilities:

``` text
Production Artifact ID
    -> identifies the database artifact record

File Checksum
    -> verifies the exact retained file content
```

The exact physical key and checksum algorithm shall be defined in the
Physical Database Design or applicable technical specification.

------------------------------------------------------------------------

## DB-123 File Storage

Production Artifact does not require the PDF binary itself to be stored
inside the database.

The retained PDF may be stored externally in the application's
controlled file-storage location.

The database may retain:

-   file name;
-   controlled path or file reference;
-   checksum; and
-   other information required to identify and verify the file.

The Physical Database Design and storage architecture shall define the
exact file-reference mechanism.

A database record shall not falsely imply that a controlled file exists
if the associated file cannot be located or verified according to the
approved storage rules.

------------------------------------------------------------------------

## DB-124 Production Profile Context

Where a controlled output is produced for a specific Production Profile,
Production Artifact may reference that Production Profile.

The relationship records the production context associated with the
retained output.

However, the current Production Profile may later be edited.

Therefore, a Production Artifact shall not be interpreted as a complete
historical snapshot of every Production Profile value merely because it
references the profile.

If exact historical production evidence beyond the retained file and
artifact metadata is required, that evidence shall be defined explicitly
rather than reintroducing a general Production Profile version-history
system by implication.

------------------------------------------------------------------------

## DB-125 Theme and Publication Context

Production Artifact shall not require historical Theme Version or
Publication Version entities.

Version 1 does not maintain general version histories of Theme or
Publication merely to explain previously generated PDFs.

The retained PDF itself, together with justified artifact evidence,
represents the controlled output.

Production Artifact shall not automatically snapshot the entire current
database state.

If future archival, legal, contractual, or regulatory requirements
require exact input-state snapshots, such a requirement shall be
introduced explicitly through an approved design change.

------------------------------------------------------------------------

## DB-126 Integrity Evidence

A controlled Production Artifact should preserve sufficient integrity
evidence to establish which exact file was retained.

A cryptographic file checksum may be used for this purpose.

The checksum allows the application or operator to determine whether the
retained PDF still matches the file originally accepted as the
controlled artifact.

The checksum shall describe the retained file.

It shall not be used as a substitute for the Production Artifact's
relational identity.

------------------------------------------------------------------------

## DB-127 Validation and Preflight Evidence

Where production validation or preflight is required, Production
Artifact may retain the relevant result for the exact controlled output.

The Production Profile and Production Profile Values describe **what was
required**.

Production Artifact describes relevant evidence concerning **what
happened to the retained output**.

Conceptually:

``` text
Production Profile
      |
      | requirements
      v
Generated PDF
      |
      | validation / preflight
      v
Controlled retained output
      |
      v
Production Artifact
```

The exact representation of validation and preflight results shall be
finalized during the Physical Database Design.

Detailed validation logs need not be stored in the Production Artifact
table unless an approved requirement requires them.

------------------------------------------------------------------------

## DB-128 Renderer Evidence

Where reproducibility or production diagnostics require it, Production
Artifact may record:

-   renderer name; and
-   renderer version.

These values describe the software used to produce that particular
controlled output.

They do not belong to Publication, Theme Property, or Production Profile
as permanent generation results.

Renderer evidence shall be retained only to the extent justified by
production-control requirements.

------------------------------------------------------------------------

## DB-129 Approval

Where the production workflow requires explicit approval of a controlled
output, Production Artifact may retain approval information.

At minimum, this may include an approval timestamp.

If future requirements require additional approval information such as
approver identity, approval status, comments, or multi-stage approval,
those requirements shall be introduced explicitly.

Version 1 shall not assume a complex approval workflow without an
approved requirement.

------------------------------------------------------------------------

## DB-130 Immutability of Controlled Evidence

Once a Production Artifact represents an accepted controlled output,
information identifying the exact retained file shall not be silently
changed to make the record describe a different PDF.

If a new PDF is generated and deliberately retained as a new controlled
output, it shall be represented as a new Production Artifact.

Conceptually:

``` text
Controlled PDF A
      |
      v
Production Artifact A

requirements/configuration change
      |
      v
regenerate
      |
      v
Controlled PDF B
      |
      v
Production Artifact B
```

This preserves the evidential meaning of each retained artifact without
requiring version histories for every upstream configuration entity.

------------------------------------------------------------------------

## DB-131 No Generated Layout Persistence

Production Artifact shall not store the editable internal layout model
used to generate the PDF.

It shall not persist:

-   chart occurrences;
-   Person-box coordinates;
-   connector routes;
-   generated page assignments;
-   generated page breaks;
-   generated index entries;
-   temporary HTML structures;
-   temporary SVG structures; or
-   other generation geometry.

Those structures remain temporary.

Production Artifact records evidence concerning the retained final
output, not the generator's transient working model.

------------------------------------------------------------------------

## DB-132 Relationship to Regeneration

Retaining a Production Artifact does not freeze the application or
prevent further generation.

The user may subsequently:

-   correct the authoritative genealogy and re-import;
-   change Publication configuration;
-   edit Publication Content;
-   change Theme Property;
-   update a Production Profile;
-   update Production Profile Values; or
-   select another Production Profile.

Family Book may then generate another PDF.

The previous Production Artifact remains evidence of the earlier
deliberately retained controlled output.

The new output becomes a Production Artifact only if it is also
deliberately retained as controlled output.

------------------------------------------------------------------------

## DB-133 Artifact History Versus Generation History

Production Artifact history is intentionally narrower than generation
history.

Family Book does not require a persistent record of every attempt to
generate a publication.

For example:

``` text
Generate 1 -> inspect -> discard
Generate 2 -> inspect -> discard
Generate 3 -> acceptable -> keep as controlled output
```

Only Generate 3 requires a Production Artifact record.

This prevents experimental and iterative generation from creating
unnecessary permanent database history.

------------------------------------------------------------------------

## Design Principle -- Retain Evidence, Not Editable Output

Production Artifact exists to identify and verify a deliberately
retained controlled PDF.

It is not:

-   an editable publication;
-   a saved layout model;
-   a snapshot of every database entity;
-   a Theme version;
-   a Production Profile version; or
-   a record of every Generate operation.

The Family Book workflow remains:

``` text
Persistent upstream inputs
          |
          v
       Generate
          |
          v
         PDF
          |
      +---+---+
      |       |
   discard   keep as controlled output
              |
              v
       Production Artifact
```

Corrections continue to be made upstream and regenerated.

Production Artifact preserves justified evidence about an accepted
output without changing that fundamental architecture.

# Chapter 14 -- Complete Logical Model and ERD

## DB-134 Complete Version 1 Logical Model

The Family Book Version 1 persistent logical model consists of ten
logical entities:

  -----------------------------------------------------------------------
  \#                      Logical Entity          Responsibility
  ----------------------- ----------------------- -----------------------
  1                       Import                  Provenance of the
                                                  GEDCOM source used to
                                                  construct the current
                                                  working genealogy.

  2                       Person                  Individuals in the
                                                  current working
                                                  genealogy.

  3                       Family                  Parental family units
                                                  in the current working
                                                  genealogy.

  4                       Family Child            Family-to-child
                                                  relationships and
                                                  preserved source child
                                                  sequence.

  5                       Publication             Persistent book-level
                                                  configuration.

  6                       Publication Content     Persistent authored
                                                  publication sections.

  7                       Theme Property          Definition and current
                                                  setting of the single
                                                  editable Theme.

  8                       Production Profile      Reusable current
                                                  technical configuration
                                                  for a production
                                                  environment.

  9                       Production Profile      Variable controlled
                          Value                   technical requirements
                                                  belonging to a
                                                  Production Profile.

  10                      Production Artifact     Evidence for a
                                                  deliberately retained
                                                  controlled production
                                                  output.
  -----------------------------------------------------------------------

These entities define the persistent information required by the Version
1 workflow.

They do not imply that every entity must use the same physical identity
strategy or that every conceptual association must become a physical
foreign key.

The Physical Database Design shall translate this logical model into the
selected DBMS representation.

------------------------------------------------------------------------

## DB-135 Logical Data Areas

The ten logical entities are organized into six responsibility areas.

``` text
SOURCE PROVENANCE
    Import

WORKING GENEALOGY
    Person
    Family
    Family Child

PUBLICATION CONFIGURATION
    Publication
    Publication Content

THEME CONFIGURATION
    Theme Property

PRODUCTION CONFIGURATION
    Production Profile
    Production Profile Value

CONTROLLED PRODUCTION OUTPUT
    Production Artifact
```

Each area has a distinct responsibility.

The logical model shall avoid duplicating information between these
areas merely because the information is combined during generation.

------------------------------------------------------------------------

## DB-136 Complete Logical ERD

The persistent logical relationships are represented conceptually as
follows:

``` text
                         +----------------------+
                         |        Import        |
                         | current GEDCOM       |
                         | provenance           |
                         +----------+-----------+
                                    |
                         describes source of
                                    |
                                    v
                +---------------------------------------+
                |       CURRENT WORKING GENEALOGY       |
                |                                       |
                |   +-----------+                       |
                |   |  Person   |<------------------+   |
                |   +-----+-----+                   |   |
                |         ^                         |   |
                |         | parent references       |   |
                |         |                         |   |
                |   +-----+-----+        +----------+--+|
                |   |  Family   |------->| Family Child ||
                |   +-----------+        +-------------+|
                |                             |          |
                |                             +--------->|
                |                              child     |
                +---------------------------------------+

 +-----------------------+       +-----------------------+
 |      Publication      |       |    Theme Property     |
 | book-level config     |       | one editable Theme    |
 +-----------+-----------+       +-----------------------+
             |
             v
 +-----------------------+
 | Publication Content   |
 | authored sections     |
 +-----------------------+


 +--------------------------+
 |   Production Profile     |
 | production environment   |
 +------------+-------------+
              |
              +--------------------+
              |                    |
              v                    v
 +--------------------------+   +-----------------------+
 | Production Profile Value |   | Production Artifact   |
 | variable requirements    |   | controlled output     |
 +--------------------------+   | evidence              |
                                +-----------------------+
```

Import provenance is associated conceptually with the current working
genealogy but is not required to act as a historical parent row for
every Person and Family.

Theme Property collectively represents the single current editable Theme
and therefore requires no parent Theme entity.

Publication is singleton configuration in Version 1.

Production Profile is genuinely repeatable because multiple production
environments may coexist.

Production Artifact is repeatable because more than one controlled
output may intentionally be retained over time.

------------------------------------------------------------------------

## DB-137 Generation Relationship

The most important relationship in the Family Book architecture is a
processing relationship rather than a persistent ownership hierarchy.

``` text
Current Working Genealogy
          +
Publication Configuration
          +
Publication Content
          +
Current Theme Property
          +
Selected Production Profile
          |
          v
      GENERATOR
          |
          | derives temporarily
          |
          +-- charts
          +-- Person occurrences
          +-- box dimensions/positions
          +-- connectors
          +-- page assignments
          +-- page breaks
          +-- pagination
          +-- index entries
          +-- rendering structures
          |
          v
         PDF
          |
      +---+---+
      |       |
   discard   deliberately retain
              |
              v
       Production Artifact
```

The fact that these inputs participate together in generation shall not
be interpreted as requiring permanent ownership relationships among
them.

------------------------------------------------------------------------

## DB-138 Persistent and Derived Boundary

The logical model shall maintain a strict boundary between persistent
inputs and generated results.

### Persistent

-   current Import provenance;
-   current Person data;
-   current Family data;
-   current Family Child relationships;
-   Publication configuration;
-   Publication Content;
-   Theme Property configuration;
-   Production Profiles;
-   Production Profile Values; and
-   justified Production Artifact evidence.

### Derived or Temporary

-   chart instances;
-   repeated Person occurrences;
-   Person boxes;
-   box coordinates;
-   connector paths;
-   actual chart orientation;
-   page assignments;
-   page breaks;
-   pagination;
-   generated index entries;
-   generated table-of-contents placement;
-   temporary HTML;
-   temporary SVG;
-   other rendering structures; and
-   generated layout geometry.

A generated value shall not become persistent merely because it is
useful during rendering.

Persistence requires an approved reason.

------------------------------------------------------------------------

## DB-139 Current-State Lifecycle

Family Book Version 1 follows a current-state and regeneration
lifecycle.

### Genealogy Correction

``` text
Correct authoritative genealogy
          |
          v
Export corrected GEDCOM
          |
          v
Validate and import
          |
          v
Replace current working genealogy
          |
          v
Regenerate
```

### Publication Correction

``` text
Edit Publication / Publication Content
          |
          v
Regenerate
```

### Appearance or Layout Correction

``` text
Edit Theme Property
          |
          v
Regenerate
```

### Production Requirement Change

``` text
Edit/select Production Profile
or Production Profile Value
          |
          v
Regenerate
```

The generated PDF is not the authoritative editable model.

------------------------------------------------------------------------

## DB-140 Genealogy Replacement Boundary

A successful GEDCOM replacement rebuilds the current genealogy area:

``` text
Import provenance
Person
Family
Family Child
```

Persistent book and production configuration remains independent:

``` text
Publication
Publication Content
Theme Property
Production Profile
Production Profile Value
Production Artifact
```

Therefore, replacing genealogy shall not automatically destroy the
user's publication design, authored content, Theme settings, production
configurations, or previously retained controlled artifacts.

A failed replacement shall leave the previous current working genealogy
and its provenance intact.

------------------------------------------------------------------------

## DB-141 Identity Summary

The logical model distinguishes three different identity purposes.

### Internal Relational Identity

Used to maintain database relationships within the current state.

Examples:

-   Person ID;
-   Family ID;
-   Production Profile ID; and
-   Production Artifact ID.

Internal Person and Family identifiers are not required to survive
complete successful GEDCOM replacement.

### Source Identity

Used to preserve traceability to imported GEDCOM records.

Examples:

-   GEDCOM Person ID;
-   GEDCOM Family ID.

Source identifiers shall not be used as substitutes for internal
relational integrity.

### Publication-Facing Identity

Used where identifiers are printed or referenced in the generated Family
Book.

Examples include:

-   Publication Person ID;
-   Publication Family ID.

Publication-facing identifiers shall be unique within the current
publication context.

Publication Person IDs and Publication Family IDs shall remain stable
while the current working genealogy remains in effect.

Changes to Publication configuration, Publication Content, Theme
configuration, Production Profile selection, or Production Profile
Values shall not by themselves require publication-facing identifiers to
change.

Publication-facing identifiers are not required to remain stable across
a complete successful GEDCOM replacement.

A replacement import may assign new publication-facing identifiers
without reconciling them with identifiers belonging to the replaced
genealogy.

------------------------------------------------------------------------

## DB-142 Singleton and Repeatable Concepts

Version 1 conceptually contains:

``` text
ONE current Import provenance context
ONE current working genealogy
ONE Publication configuration
ONE current editable Theme

MANY or ZERO Production Profiles
ZERO or MORE Publication Content items
ZERO or MORE Production Profile Values per Production Profile
ZERO or MORE retained Production Artifacts
```

Person, Family, and Family Child cardinalities are determined by the
imported genealogy.

The exact physical mechanism used to represent singleton concepts shall
be determined in the Physical Database Design.

A synthetic ownership entity shall not be introduced solely to enforce
singleton scope.

------------------------------------------------------------------------

## DB-143 Concepts Explicitly Excluded from the Version 1 Persistent Model

The following concepts are not required as separate persistent logical
entities in Version 1:

-   Project;
-   Theme;
-   Theme Version;
-   Theme Value;
-   Theme Version Value;
-   Publication Theme Override;
-   Production Profile Version;
-   Chart;
-   Chart Person;
-   Person Box;
-   Page;
-   Connector;
-   Layout;
-   generated Index Entry; and
-   general Generation History.

This exclusion does not mean that corresponding temporary objects cannot
exist in application memory during generation.

It means they are not authoritative persistent logical entities.

------------------------------------------------------------------------

## DB-144 Responsibility Matrix

  -----------------------------------------------------------------------
  Information                         Logical Owner
  ----------------------------------- -----------------------------------
  Current GEDCOM source provenance    Import

  Individual genealogy data           Person

  Parental family structure           Family

  Child membership and source         Family Child
  sequence                            

  Book-level metadata/configuration   Publication

  Authored book sections              Publication Content

  Visual/layout configuration         Theme Property

  Production-environment identity and Production Profile
  core requirements                   

  Variable technical production       Production Profile Value
  requirements                        

  Evidence for retained controlled    Production Artifact
  PDF                                 

  Generated coordinates and geometry  Generator -- temporary

  Generated pages and pagination      Generator -- temporary

  Generated PDF                       Output file

  Ordinary discarded generation       No persistent entity required
  -----------------------------------------------------------------------

This matrix shall be used when resolving ambiguity about where
information belongs.

------------------------------------------------------------------------

## DB-145 Logical Model Invariants

The following invariants shall hold for Version 1:

1.  There is only one current working genealogy per database.
2.  A failed replacement import shall not destroy the current working
    genealogy.
3.  A successful replacement import does not require old/new Person or
    Family reconciliation.
4.  Person, Family, and Family Child represent genealogy, not
    publication layout.
5.  Publication and Publication Content represent persistent book intent
    and authorship.
6.  Theme Property represents one current editable Theme.
7.  Multiple Production Profiles may coexist.
8.  Production Profile Value represents controlled variable
    requirements, not arbitrary application data.
9.  Ordinary generation does not require persistent generation history.
10. Production Artifact represents only deliberately retained controlled
    output evidence.
11. Generated layout remains temporary.
12. Corrections are made upstream and followed by regeneration.
13. The generated PDF is output, not an editable database model.
14. Source identifiers preserve traceability but do not replace internal
    relational identifiers.
15. Publication Person IDs and Publication Family IDs remain stable
    while the current working genealogy remains in effect but are not
    required to survive or be reconciled across a complete successful
    GEDCOM replacement.
16. Persistent ownership relationships shall be introduced only where
    the underlying data responsibility requires them.

------------------------------------------------------------------------

## DB-146 Transition to Physical Database Design

This Logical Database Design defines:

-   persistent logical entities;
-   entity responsibilities;
-   logical relationships;
-   cardinalities;
-   identity semantics;
-   lifecycle rules;
-   persistence boundaries; and
-   data-integrity principles.

The Physical Database Design shall translate these decisions into the
selected DBMS representation.

The Physical Database Design shall determine, for each logical entity:

-   table structure;
-   exact column names;
-   physical data types;
-   primary keys;
-   foreign keys;
-   composite keys;
-   nullability;
-   uniqueness constraints;
-   CHECK constraints;
-   default values;
-   deletion behavior;
-   indexes;
-   singleton enforcement;
-   controlled-value implementation; and
-   DBMS-specific integrity mechanisms.

The Physical Database Design shall preserve the logical responsibilities
established by this document and shall not reintroduce removed logical
concepts without an approved design change.

------------------------------------------------------------------------

# Final Design Principle

> **Family Book stores the current authoritative genealogy and the
> persistent configuration required to generate a family book. It
> derives publication layout temporarily, produces a PDF, and retains
> only deliberately justified controlled-output evidence. When
> genealogy, content, appearance, or production requirements change, the
> appropriate upstream input is corrected and the publication is
> regenerated.**

This principle is the governing boundary between the Logical Database
Design and the Physical Database Design.
