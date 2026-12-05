# FB-8000 — Theme Subsystem Overview

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The Theme subsystem provides all visual and layout configuration required to produce a Family Book publication.

The Theme subsystem is responsible for supplying configuration information to other subsystems. It does not perform layout calculations, page rendering, or PDF generation.

Its primary responsibility is to provide a consistent and validated Theme object that describes the appearance and presentation characteristics of the publication.

---

# 2. Scope

The Theme subsystem is responsible for:

- Page configuration
- Typography
- Person box configuration
- Relationship line configuration
- Layout spacing configuration
- Colour and styling configuration
- Publication presentation configuration

The Theme subsystem is not responsible for:

- GEDCOM import
- Database population
- Layout algorithms
- Tree construction
- Page routing
- Publication rendering
- PDF generation
- Print production

---

# 3. Design Philosophy

The Theme subsystem is configuration driven.

All presentation decisions are described by configurable properties rather than hard-coded values.

The Layout Engine, Publication subsystem and Renderer consume a Theme object and never access the underlying configuration storage directly.

---

# 4. Theme Model

Version 1 supports a single global Theme.

The Theme always exists.

The user is never required to configure the Theme before using Family Book.

If no Theme has yet been configured, Family Book automatically provides the built-in default Theme.

---

# 5. Built-in Theme

Family Book ships with one or more built-in Theme definition files.

These files are distributed with the application.

A built-in Theme serves as the initial configuration for the application.

During the first execution, or whenever the Theme database is empty, the built-in Theme is automatically loaded into the database.

This guarantees that a complete Theme is always available.

---

# 6. Theme Architecture

The Theme subsystem consists of the following components.

## 6.1 Theme Loader

Responsible for loading Theme definition files and populating the Theme database.

## 6.2 Theme Manager

Responsible for loading Theme information from the database and constructing the Theme object consumed by the application.

## 6.3 Theme Object

Provides a strongly typed representation of the current Theme.

All consuming subsystems interact only with the Theme object.

## 6.4 Theme Editor

Provides the user interface used to modify Theme properties.

## 6.5 Theme Validator

Validates Theme configuration before it is accepted.

---

# 7. Theme Life Cycle

The Theme subsystem follows the workflow below.

Application Startup

↓

Theme Manager

↓

Is Theme configured?

↓

Yes → Load Theme from Database

↓

No → Theme Loader loads built-in Theme

↓

Populate Database

↓

Construct Theme Object

↓

Provide Theme Object to consuming subsystems

---

# 8. Theme Consumers

The following subsystems consume the Theme object.

- Layout Engine
- Publication
- Renderer

The Theme subsystem is independent of these consumers.

Consumers never access Theme storage directly.

---

# 9. Theme Storage

Theme properties are stored in the `theme_property` table.

The Theme Manager is solely responsible for translating database records into the Theme object.

The Layout Engine and all other consumers remain completely independent of the database schema.

---

# 10. Theme Definition Files

Built-in Themes are stored as external configuration files.

These files provide the initial Theme configuration for the application.

Theme definition files are loaded by the Theme Loader and written into the Theme database.

The file format is specified separately in FB-8150.

---

# 11. Version 1 Constraints

Version 1 intentionally supports only a single global Theme.

The database schema is frozen and therefore does not support multiple named Themes.

Support for a Theme library and project-specific Theme selection is deferred to a future major version.

---

# 12. Future Evolution

Future versions may introduce:

- Multiple named Themes
- Theme libraries
- Theme import and export
- Project-specific Theme selection
- Theme inheritance
- Theme versioning

These capabilities will require an evolution of the database schema and are outside the scope of Version 1.

---

# 13 Theme Principle

The Theme Object is the public contract between the Theme subsystem and all consuming subsystems.

The internal organisation of the Theme Object is independent of both the Theme Definition File and the database schema.

The Theme Manager is responsible for translating persistent Theme storage into the Theme Object.

---

# 14. Related Specifications

- FB-8100 — Theme Architecture
- FB-8150 — Theme File Format
- FB-8200 — Theme Property Catalog
- FB-8300 — Theme Loader
- FB-8400 — Theme Manager
- FB-8500 — Theme Editor