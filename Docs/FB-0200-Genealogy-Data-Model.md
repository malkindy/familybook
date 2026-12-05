# 0200 – Genealogy Data Model

## Purpose

This document defines the logical genealogy model used by the application.

It describes the relationships between individuals and families independently of the physical database implementation.

---

## GM-001 Person

A Person represents one unique human being.

A person shall exist only once in the database regardless of how many times that individual appears in the published family book.

Each person has one unique internal identifier and one unique publication identifier.

---

## GM-002 Family

A Family represents a parental unit.

A family consists of:

- One father (optional)
- One mother (optional)
- Zero or more children

A family is the basic unit from which family charts are generated.

---

## GM-003 Parent Relationships

Parents are represented through the family.

A person is not directly connected to another person as a parent.

Instead:

Person
← Father
Family
Mother →
Person

Children belong to the family.

This model guarantees a consistent genealogy structure.

---

## GM-004 Child Relationships

A child belongs to one family.

The family defines the child's biological parents for the purpose of chart generation.

Children shall preserve their birth order.

---

## GM-005 Multiple Families

A person may belong to multiple families.

Examples include:

- Multiple marriages
- Remarriage after widowhood
- Remarriage after divorce

Each marriage produces a separate family.

The same person may therefore participate in multiple family charts.

---

## GM-006 Publication Occurrences

A database person may appear multiple times in the published family book.

Each printed occurrence represents the same individual.

All occurrences share the same Publication ID.

Printed occurrences are generated automatically and are not stored in the database.

---

## GM-007 Identity

Three identifiers exist within the application:

- Internal Person ID
- Original GEDCOM Person ID
- Publication ID

Only the Internal Person ID is used for database relationships.

Only the Publication ID is displayed in the published family book.

The GEDCOM Person ID is retained solely for traceability.

---

## Design Principle

The genealogy model represents biological and family relationships.

The publication model determines how those relationships are presented in the family book.

These two concerns shall remain independent.