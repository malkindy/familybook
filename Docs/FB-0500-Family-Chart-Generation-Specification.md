# 0500 – Family Chart Generation Specification

## Purpose

This document defines the process used by the application to generate family charts from the genealogy database.

The objective is to produce clear, readable and consistent family charts that can be assembled into a professional family book.

The specification defines the generation process independently of the rendering technology and independently of the physical database implementation.

---

# Chapter 1 – Chart Selection

## FCG-001 Source Family

A family chart shall be generated from exactly one family contained in the genealogy database.

The selected family becomes the root family of the chart.

---

## FCG-002 Retrieved Information

For the selected family, the chart generation process shall retrieve:

- Father
- Mother
- Children
- Birth order of children

Only information required to generate the chart shall be retrieved.

---

## FCG-003 Related Families

The chart generator shall identify all related families required to complete the chart.

Examples include:

- Families created by a child's marriage.
- Families resulting from multiple marriages.
- Other connected family branches required by the publication rules.

The genealogy database shall not be modified during this process.

---

## FCG-004 Printed Occurrences

The chart generator shall determine where each person appears within the chart.

If a person participates in multiple families, the generator may create multiple printed occurrences of that person.

All printed occurrences shall reference the same database person and shall display the same Publication ID.

Printed occurrences exist only during publication generation and shall not be stored in the database.

---

## FCG-005 Chart Completeness

Before layout begins, the chart generator shall verify that all required people and family relationships have been identified.

Layout shall not begin until the chart definition is complete.

---

## Design Principle

The first responsibility of the chart generator is to determine **what** must appear in the chart.

Only after the complete chart has been identified shall the layout process determine **where** each element is placed.

# Chapter 2 – Chart Planning

## FCG-006 Chart Analysis

Before layout begins, the chart generator shall analyse the complete chart.

The analysis shall determine:

- Number of generations.
- Number of families.
- Number of person boxes.
- Maximum number of children in a family.
- Maximum number of spouses for any individual.
- Estimated chart width.
- Estimated chart height.

This information shall be used for layout planning only.

---

## FCG-007 Chart Dimensions

The chart generator shall estimate the minimum space required to display the complete chart.

The estimate shall consider:

- Person box dimensions.
- Minimum spacing between boxes.
- Relationship line spacing.
- Page margins.
- Theme configuration.

The estimate shall be independent of the rendering engine.

---

## FCG-008 Page Orientation

The chart generator shall automatically select the page orientation that best accommodates the chart.

The available orientations are:

- Portrait
- Landscape

The orientation shall maximize readability while minimizing unused page space.

---

## FCG-009 Chart Scaling

The chart generator shall not reduce the size of person boxes below the configured minimum dimensions in order to fit the chart onto a page.

When a chart exceeds the available page area, the chart shall be divided across multiple pages.

---

## FCG-010 Layout Constraints

Before layout begins, the generator shall establish the constraints that must be respected throughout the layout process.

These constraints include:

- No overlapping person boxes.
- No overlapping text.
- No relationship line passing through a person box.
- Minimum spacing between adjacent boxes.
- Minimum spacing between relationship lines.
- Complete visibility of all person boxes.

These constraints shall not be violated during chart generation.

---

## FCG-011 Layout Grid

The chart generator may construct an internal layout grid or coordinate system to assist in positioning publication objects.

The layout grid is an implementation detail and shall not appear in the published output.

---

## Design Principle

Planning precedes placement.

The chart generator shall determine the required space and establish all layout constraints before calculating the position of any publication object.

# Chapter 3 – Person Placement

## FCG-012 Parent Placement

The chart generator shall place the parent person boxes before placing any child person boxes.

The parent generation establishes the primary reference line for the family.

---

## FCG-013 Parent Order

Where both parents exist:

- The father shall be placed on the left.
- The mother shall be placed on the right.

This ordering shall be consistent throughout the publication.

Where only one parent is known, the available parent shall occupy the appropriate position.

---

## FCG-014 Child Placement

Children shall be placed beneath their parents.

Children shall appear in their recorded birth order unless the publication configuration specifies an alternative ordering.

---

## FCG-015 Generation Alignment

All individuals belonging to the same generation shall share the same horizontal alignment.

A generation shall not contain person boxes positioned on different vertical levels.

---

## FCG-016 Person Box Spacing

The spacing between adjacent person boxes shall not be less than the minimum spacing defined by the active theme.

Additional spacing may be introduced where required to improve readability.

---

## FCG-017 Relationship Preservation

The placement of person boxes shall preserve the logical genealogy.

Visual positioning shall never imply relationships that do not exist in the genealogy database.

---

## FCG-018 Repeated Individuals

Where a person participates in multiple families, the chart generator may create additional printed occurrences.

Each printed occurrence shall:

- Represent the same database person.
- Display the same Publication ID.
- Be positioned according to the requirements of the chart.

Repeated occurrences are publication objects only.

---

## FCG-019 Layout Optimization

The chart generator shall attempt to minimize:

- Excessive whitespace.
- Unnecessary page usage.
- Long relationship lines.

Optimization shall never violate the mandatory layout constraints defined in this specification.

---

## Design Principle

Person placement establishes the visual structure of the genealogy.

Every placement decision shall prioritize genealogical correctness and readability over compactness.

# Chapter 4 – Layout Rules and Optimization

## FCG-020 Mandatory Layout Rules

The following rules are mandatory and shall never be violated during chart generation.

### Genealogy Integrity

The generated chart shall accurately represent the genealogy stored in the database.

No visual arrangement shall create or imply relationships that do not exist.

---

### Person Visibility

Every person included in the chart shall be fully visible.

Person boxes shall not overlap.

Person boxes shall not extend beyond the printable chart area unless continued on another page.

---

### Relationship Integrity

Every parent-child relationship shall be represented.

Every spouse relationship shall be represented.

No required relationship shall be omitted.

---

### Relationship Lines

Relationship lines shall not pass through person boxes.

Relationship lines shall clearly identify the intended relationship.

Relationship lines shall not create visual ambiguity.

---

### Generation Alignment

Members of the same generation shall share a common generation level.

Generations shall remain visually distinct.

---

### Child Order

Children shall appear in their recorded birth order.

---

### Identity Preservation

Every printed occurrence shall represent exactly one database person.

Repeated printed occurrences shall display the same Publication ID.

---

## FCG-021 Layout Optimization Goals

After all mandatory rules have been satisfied, the chart generator should optimize the layout.

Optimization goals include:

- Reduce unused page space.
- Minimize the total number of pages.
- Reduce unnecessary whitespace.
- Shorten relationship lines where practical.
- Produce a visually balanced chart.
- Reduce unnecessary page breaks.
- Improve overall readability.

Optimization goals shall never override mandatory layout rules.

---

## FCG-022 Conflict Resolution

When two layout objectives conflict:

1. Mandatory layout rules take precedence.
2. Genealogical correctness takes precedence over visual appearance.
3. Readability takes precedence over compactness.
4. Compactness takes precedence over aesthetic preferences.

The chart generator shall always select the solution that preserves the integrity of the genealogy.

---

## Design Principle

The objective of the layout engine is not to create the smallest possible chart.

The objective is to create the clearest possible chart while faithfully representing the genealogy.

# Chapter 5 – Relationship Line Routing

## FCG-023 Purpose

Relationship lines connect person boxes to represent family relationships.

Relationship lines are graphical elements generated automatically during chart generation.

They do not exist as database objects.

---

## FCG-024 Parent Connection

The father and mother shall be connected by a horizontal relationship line.

Where only one parent exists, no partner line shall be generated.

---

## FCG-025 Child Spine

A vertical child spine shall originate from the center of the parent relationship line.

The child spine represents the connection between the parent generation and the child generation.

Only one child spine shall be generated for each family.

---

## FCG-026 Child Connections

Each child shall connect to the child spine using an individual connector.

Child connectors shall preserve the recorded birth order.

The connector layout shall clearly indicate that all children belong to the same parental unit.

---

## FCG-027 Multiple Marriages

Each family shall have its own independent relationship line and child spine.

Where an individual belongs to multiple families, separate relationship structures shall be generated for each family.

---

## FCG-028 Line Routing

Relationship lines shall be routed automatically.

Routing shall ensure that:

- Person boxes are never crossed.
- Text is never crossed.
- Relationship lines remain unambiguous.
- The chart remains easy to read.

---

## FCG-029 Line Intersections

Relationship lines should avoid intersecting other relationship lines whenever practical.

Where an intersection cannot reasonably be avoided, the routing shall preserve visual clarity.

---

## FCG-030 Line Style

The visual appearance of relationship lines shall be determined entirely by the active theme.

Theme properties may include:

- Line thickness
- Line color
- Line style
- Corner style

Routing logic shall remain independent of visual styling.

---

## FCG-031 Consistency

All families within the publication shall use the same routing rules.

Equivalent genealogy structures shall produce equivalent relationship layouts.

---

## Design Principle

Relationship lines shall communicate genealogy, not decoration.

Their primary purpose is to make family relationships immediately understandable with the least possible visual complexity.

# Chapter 6 – Multi-Page Chart Generation

## FCG-032 Purpose

When a family chart cannot be displayed within the available printable area, the chart generator shall divide the chart across multiple pages.

The objective is to preserve genealogical continuity while maintaining readability.

The chart shall remain a single logical chart regardless of the number of printed pages.

## FCG-033 Chart Independence

A family chart is the largest unit of graphical continuity within the publication.

Each chart represents exactly one root family.

A chart may occupy one or more printed pages.

Charts shall remain independent of one another.

Charts shall never merge into a single continuous genealogy diagram.

Relationships between charts shall be represented through repeated printed occurrences of individuals rather than by merging charts.

---

## FCG-033 Automatic Page Division

The chart generator shall automatically determine whether a chart exceeds the printable page area.

If sufficient space is unavailable, additional pages shall be allocated automatically.

No manual intervention shall be required.

---

## FCG-034 Chart Continuation

When a chart spans multiple pages:

- Every page shall remain part of the same chart.
- The chart identifier shall remain unchanged.
- Page numbering shall be handled automatically by the publication generator.

The continuation shall be visually obvious to the reader.

---

## FCG-035 Preservation of Genealogy

Splitting a chart across pages shall never alter the genealogy.

Parent-child relationships shall remain correct.

Spouse relationships shall remain correct.

Repeated individuals shall preserve their identity.

---

## FCG-036 Split Location

Page breaks should occur at natural genealogical boundaries whenever practical.

Preferred split locations include:

- Between generations.
- Between independent family branches.
- Between sibling groups where continuity is preserved.

Page breaks should avoid separating parents from their immediate children unless no practical alternative exists.

---

## FCG-037 Continuation References

When a relationship continues onto another page, the publication shall provide sufficient visual information to allow the reader to follow the continuation.

The exact visual presentation is determined by the publication theme.

---

## FCG-038 Layout Consistency

All pages belonging to the same chart shall use:

- The same orientation.
- The same scale.
- The same theme.
- The same layout rules.

---

## FCG-039 Page Independence

Each printed page shall remain readable on its own.

No page shall require the reader to rotate, crop or manipulate the publication.

---

## FCG-040 Completion

The chart shall be considered complete only when every required person and relationship has been placed on one or more pages.

No person or relationship may be omitted due to page limitations.

---

## Design Principle

A large genealogy shall produce a larger publication, not a smaller chart.

The layout engine shall preserve readability by increasing the number of pages rather than reducing the quality of the chart.

# Chapter 7 – Chart Validation

## FCG-041 Purpose

Before a family chart is rendered, the chart generator shall validate the completed layout.

The purpose of validation is to ensure that the generated chart is both genealogically correct and suitable for publication.

No chart shall be rendered until all mandatory validation rules have been satisfied.

---

## FCG-042 Genealogy Validation

The chart generator shall verify that:

- Every required person has been placed.
- Every required family has been represented.
- Every required parent-child relationship has been generated.
- Every required spouse relationship has been generated.
- No additional relationships have been introduced.

The generated chart shall faithfully represent the genealogy database.

---

## FCG-043 Identity Validation

The chart generator shall verify that:

- Every printed occurrence references one valid database person.
- All repeated occurrences display the correct Publication ID.
- No duplicate database identities have been created.

---

## FCG-044 Layout Validation

The chart generator shall verify that:

- Person boxes do not overlap.
- Text does not overlap.
- Person boxes remain fully visible.
- Minimum spacing requirements are satisfied.
- Relationship lines do not pass through person boxes.
- Relationship lines remain visually unambiguous.

---

## FCG-045 Page Validation

For multi-page charts, the chart generator shall verify that:

- Every page belongs to the correct chart.
- Continuation between pages is preserved.
- No page is omitted.
- No person or relationship is lost during pagination.

---

## FCG-046 Publication Validation

The completed chart shall satisfy the publication requirements defined by the active theme.

Validation shall include:

- Page dimensions.
- Margins.
- Orientation.
- Typography.
- Theme consistency.

---

## FCG-047 Validation Result

If all validation rules are satisfied, the chart shall be approved for rendering.

If one or more mandatory validation rules fail, the chart shall not be rendered.

Validation failures shall be reported to the application.

---

## Design Principle

Validation is the final quality assurance stage of chart generation.

A chart that does not satisfy the mandatory validation rules shall never become part of the published family book.

# Chapter 8 – Publication Export

## FCG-048 Purpose

The chart generator shall export validated family charts to the publication model.

The publication model becomes the authoritative representation of the family book prior to rendering.

The chart generator shall not communicate directly with the rendering engine.

---

## FCG-049 Publication Objects

The chart generator shall create the publication objects required to represent the completed chart.

These objects include:

- Family Chart
- Person Boxes
- Relationship Lines
- Printed Occurrences
- Page Objects
- Chart Metadata

The publication model shall contain all information required for rendering.

---

## FCG-050 Rendering Independence

The exported publication model shall not contain renderer-specific information.

No publication object shall depend on:

- HTML
- CSS
- SVG
- PDF
- Prince
- Any specific rendering technology

The publication model shall remain independent of the rendering implementation.

---

## FCG-051 Theme Application

The chart generator shall reference the active publication theme when creating publication objects.

The theme defines the visual presentation of the publication.

Changing the active theme shall not modify the genealogy database or the logical publication model.

---

## FCG-052 Export Completeness

The exported publication model shall contain:

- Every page
- Every chart
- Every person box
- Every relationship line
- Every printed occurrence
- All page references
- All chart identifiers

No additional genealogy processing shall be required after export.

---

## FCG-053 Rendering Readiness

A successfully exported publication model shall be immediately suitable for rendering by any compliant rendering engine.

The rendering engine shall not be required to interpret genealogy relationships or perform chart layout.

Its responsibility is limited to producing the final publication from the supplied publication model.

---

## Design Principle

The chart generator determines **what** the publication contains and **where** every publication object is located.

The rendering engine determines only **how** those objects are visually rendered.

