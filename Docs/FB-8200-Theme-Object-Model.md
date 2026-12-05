# FB-8200 — Theme Object Model

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This specification defines the logical Theme Object used throughout the Family Book application.

The Theme Object provides a strongly typed representation of the active Theme.

It is the only Theme representation visible outside the Theme subsystem.

The Theme Object is independent of:

- Theme Definition Files
- Database schema
- User Interface

---

# 2. Design Goals

The Theme Object shall:

- Represent the complete Theme.
- Hide all storage details.
- Provide structured access to Theme information.
- Remain independent of database implementation.
- Remain independent of Theme Definition Files.

---

# 3. Architectural Principles

## 3.1 Theme Object is the Public Contract

All consuming subsystems interact exclusively with the Theme Object.

No subsystem shall access Theme Definition Files.

No subsystem shall access the theme_property table.

---

## 3.2 Strong Typing

The Theme Object shall provide strongly typed access to Theme information.

Consumers shall work with presentation objects rather than individual database properties.

---

## 3.3 Presentation Ownership

Each Theme component owns all presentation information associated with that component.

Typography, colours, spacing and other presentation attributes are not organised as global objects.

Instead, they belong to the presentation component they describe.

---

## 3.4 Storage Independence

The Theme Object intentionally differs from the organisation of the theme_property table.

The Theme Manager is responsible for translating between persistent storage and the Theme Object.

---

# 4. Theme Object

## 4.1 Overview

The Theme Object represents the complete presentation configuration of a Family Book publication.

It is the public contract between the Theme subsystem and all consuming subsystems.

The Theme Object intentionally does not mirror the organisation of the database schema.

Instead, it is organised around the visual components that make up a Family Book publication together with a collection of reusable presentation assets.

The Theme Object consists of the following major components.

```
Theme

├── Assets
│
│   ├── Fonts
│   ├── Colors
│   └── Symbols
│
├── Page
│
├── Chart
│
├── PersonBox
│
├── RelationshipLines
│
├── Publication
│
└── Index
```

---

## 4.2 Assets

### Purpose

The Assets component provides reusable presentation assets that may be shared by one or more presentation components.

Assets are not visual components.

Instead, they define reusable resources used throughout the publication.

Examples include:

- Fonts
- Colors
- Symbols

Future versions may introduce additional asset types.

Examples include:

- Patterns
- Images
- Logos
- Decorative elements

### Responsibilities

The Assets component owns reusable presentation resources.

Presentation components own presentation decisions.

For example, the Person Box decides which font should be used to render a person's name.

The font itself is supplied by the Assets component.

This separation prevents duplication while maintaining clear ownership.

---

## 4.3 Presentation Components

The remaining Theme components represent visual elements of the publication.

Each presentation component owns all presentation information required to render itself.

Presentation components do not share typography, colours or spacing through global objects.

Instead, every presentation component contains the presentation decisions appropriate for that component while referencing reusable assets where appropriate.

This organisation produces a cohesive and maintainable object model.

---

# 5. Theme Components

## 5.1 Page

### Purpose

The Page component describes the physical presentation of the publication page.

It defines the visual characteristics of the page itself and provides the foundation upon which all publication content is rendered.

The Page component is responsible for presentation only.

It does not define print-production characteristics such as bleed, crop marks, colour profiles or PDF settings.

These belong to the Production Profile subsystem.

### Responsibilities

The Page component owns presentation decisions relating to:

- Physical page dimensions
- Page orientation
- Margins
- Background appearance
- Printable area

---

## 5.2 Chart

### Purpose

The Chart component describes the visual presentation of an individual family chart.

A Chart represents the visual container within which a family tree is rendered.

The Chart component controls appearance only.

It does not determine chart layout, routing or positioning.

Those responsibilities belong to the Layout Engine.

### Responsibilities

The Chart component may own presentation decisions relating to:

- Chart title
- Chart border
- Chart background
- Chart padding
- Chart margin
- Family-tree layout spacing
- Chart caption
- Chart styling

Family-tree layout spacing includes:

- Sibling Gap
- Generation Gap
- Spouse Gap
- Child Row Gap
- Family Gap

These properties define presentation spacing requirements consumed by the Layout Engine.

They do not prescribe the placement, routing or positioning algorithm used by the Layout Engine.

Version 1 may implement only a subset of these responsibilities.

---

## 5.3 Person Box

### Purpose

The Person Box component describes the visual presentation of an individual person.

It defines how a person's information is displayed within a family chart.

The Person Box controls appearance only.

It does not determine the position of the individual within the chart.

### Responsibilities

The Person Box owns presentation decisions relating to:

- Presentation variants
- Geometry
- Interior layout
- Borders
- Fill
- Name presentation
- Birth presentation
- Death presentation
- Publication Number presentation

Presentation Variants define alternative visual appearances for the Person Box.

Version 1 defines:

- Default
- Male
- Female

The application selects the appropriate Presentation Variant.

The Theme defines the visual appearance of each Presentation Variant.

---

## 5.4 Relationship Lines

### Purpose

The Relationship Lines component defines the visual presentation of relationships between people.

The component controls only appearance.

Routing, path selection and connector placement belong entirely to the Layout Engine.

### Responsibilities

The Relationship Lines component owns presentation decisions relating to:

- Line width
- Line colour
- Line style
- Junction appearance

---

## 5.5 Publication

### Purpose

The Publication component describes the presentation of publication-level content.

This includes textual sections which exist outside the family charts.

### Responsibilities

The Publication component owns presentation decisions relating to:

- Title page
- Introduction
- Dedication
- Acknowledgements
- Explanatory text
- Shared publication text styles

---

## 5.6 Index

### Purpose

The Index component describes the presentation of the publication index.

The Index is treated as an independent publication component because it has its own typography, spacing and layout requirements.

### Responsibilities

The Index component owns presentation decisions relating to:

- Heading presentation
- Entry presentation
- Leader dots
- Page numbers
- Columns
- Entry spacing

---

# 6. Presentation Ownership

## 6.1 Principle

Each presentation component owns all presentation information required to render itself.

The Theme Object is organised around presentation components rather than presentation attributes.

---

## 6.2 Assets versus Presentation

Reusable resources belong to the Assets component.

Presentation decisions belong to the presentation components.

For example:

- The Assets component owns the available fonts.
- The Person Box owns the decision to use a particular font for rendering a person's name.
- The Publication component owns the decision to use a particular font for publication headings.

This separation provides clear ownership while avoiding duplication.

---

## 6.3 Storage Independence

The Theme Object intentionally differs from the organisation of the `theme_property` table.

The database exists solely for persistence.

The Theme Manager is responsible for translating the flat relational representation stored in the database into the hierarchical Theme Object consumed by the application.

Neither the Layout Engine nor any other consuming subsystem shall depend upon the organisation of the database schema.

---

## 6.4 Design Principle

The Theme subsystem follows a single guiding principle:

> **A presentation component owns everything required to render itself, while reusable assets are provided by the Assets component.**

This principle ensures:

- High cohesion
- Clear ownership
- Reduced duplication
- Independence from storage
- Simpler implementation
- Easier future evolution
---

# 9. Theme Construction

The Theme Object is constructed exclusively by the Theme Manager.

Consumers shall never construct Theme Objects directly.

---

# 7. Theme Consumption

The Theme Object is consumed by:

- Layout Engine
- Publication
- Renderer

Consumers treat the Theme Object as read-only.

---

# 8. Future Evolution

Future versions may introduce additional Theme components.

Such extensions shall remain backward compatible with existing consumers whenever possible.

---

# 9. Related Specifications

FB-8000 — Theme Subsystem Overview

FB-8100 — Theme Architecture

FB-8150 — Theme Definition File Specification

FB-8250 — Theme Property Catalog

FB-8400 — Theme Manager