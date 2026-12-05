# 0400 – Publication Model

## Purpose

This document defines the logical publication model used to generate the family book.

The publication model transforms the genealogy into printable objects without modifying the underlying genealogy.

The publication model is independent of the database implementation and independent of the PDF rendering engine.

---

## PM-001 Family Book

A Family Book represents the complete published work.

A Family Book consists of:

- Front Matter (optional)
- Family Charts
- Individual Index
- Back Matter (optional)

The Family Book is the highest-level publication object.

---

## PM-002 Family Chart

A Family Chart represents one family.

A chart is generated from exactly one family in the genealogy database.

A chart contains:

- Parent person boxes
- Child person boxes
- Relationship lines
- Chart title (optional)
- Chart identifier

One chart shall occupy one or more printed pages.

---

## PM-003 Person Box

A Person Box represents one printed occurrence of a person.

Each Person Box displays:

- Name
- Publication ID
- Birth Date (when available)
- Death Date (when available)

Each Person Box references exactly one database person.

The same database person may appear in multiple Person Boxes throughout the publication.

---

## PM-004 Relationship Lines

Relationship lines visually connect Person Boxes.

Relationship lines represent:

- Parent relationships
- Child relationships

Relationship lines are generated automatically.

Relationship lines are graphical objects only.

They are not stored in the database.

---

## PM-005 Printed Occurrence

A Printed Occurrence represents one appearance of a database person in the publication.

Printed occurrences are created automatically during publication generation.

Printed occurrences are temporary publication objects and shall not be stored in the genealogy database.

Multiple printed occurrences may reference the same database person.

---

## PM-006 Page

A Page represents one printable page.

A page contains one or more publication objects.

A page may contain:

- One complete chart
- Part of a large chart
- Front matter
- Back matter
- Index entries

Page numbers are assigned during publication generation.

---

## PM-007 Individual Index

The Individual Index provides navigation within the publication.

Each entry shall contain:

- Name
- Publication ID
- Page reference(s)

Additional information may be included according to the publication configuration.

The index shall be generated automatically.

---

## PM-008 Themes

The visual appearance of the publication is determined by a Theme.

A Theme defines the presentation of publication objects without changing their content.

Theme properties may include:

- Fonts
- Font sizes
- Colors
- Person box styles
- Line styles
- Spacing
- Margins
- Page size
- Orientation

Changing a Theme shall not modify the genealogy database.

---

## PM-009 Rendering Independence

The publication model shall not contain renderer-specific information.

Publication objects shall be capable of being rendered by any compliant rendering engine.

---

## Design Principle

The genealogy database describes people and their relationships.

The publication model describes how those people and relationships appear in the published family book.

These two models shall remain independent.