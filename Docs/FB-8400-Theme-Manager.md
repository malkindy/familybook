# FB-8400 — Theme Manager

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This specification defines the Theme Manager, the central runtime service of the Theme subsystem.

The Theme Manager is responsible for loading the current Theme from persistent Theme storage, constructing and maintaining Theme Objects, and providing Theme Objects to the remainder of the Family Book application.

The Theme Manager is the only component permitted to access persistent Theme storage.

Theme Definition Files are handled by the Theme Loader.

---

# 2. Scope

This specification defines:

- Loading the current Theme from persistent Theme storage.
- Saving permitted Theme changes.
- Theme validation coordination.
- Theme Object construction.
- Theme Asset resolution.
- Theme caching.
- Theme access.
- Error handling.

This specification does not define:

- Theme Definition File loading or parsing.
- Theme editing user interface.
- Page layout.
- Rendering.
- PDF generation.
- Publication generation.

Theme Definition File loading is defined by the Theme Loader.
---

# 3. Architectural Principles

## 3.1 Single Authority

The Theme Manager is the only component permitted to access persistent Theme storage.

No other subsystem shall directly access:

- `theme_property`
- Theme persistence implementation details

Theme Definition Files are accessed by the Theme Loader.

The Theme Loader shall submit resolved Theme property sets to the Theme Manager when a Theme Definition is to be persisted.

The Theme Manager shall remain the sole authority through which those properties are persisted to Theme storage.

Runtime consumers shall obtain Theme information exclusively through the Theme Manager.

The Theme Manager shall remain responsible for translating persistent Theme storage into the Theme Object.
---

## 3.2 Single Runtime Entry Point

The Theme Manager provides the single runtime access point for Theme consumers.

Runtime consumers shall interact with Themes exclusively through the Theme Manager.

Theme Definition loading is performed by the Theme Loader.

The Theme Loader and Theme Manager shall cooperate according to the Theme subsystem architecture while preserving their separate responsibilities.

---

## 3.3 Storage Independence

The Theme Manager hides all Theme storage details from the remainder of the application.

Consumers interact only with the Theme Object.

They remain completely independent of:

- Theme Definition Files
- Storage implementation
- Asset locations

---

## 3.4 Immutable Theme Objects

Theme Objects provided by the Theme Manager are read-only.

Consumers shall never modify a Theme Object directly.

Any Theme modification shall occur through the Theme Manager.

---

# 4. Responsibilities

The Theme Manager shall be responsible for:

- Loading the current Theme from persistent Theme storage.
- Receiving complete resolved Theme property sets from the Theme Loader and persisting them through the Database Subsystem.
- Saving permitted Theme changes.
- Requesting Theme validation.
- Resolving Theme Assets required by the current Theme.
- Constructing the Theme Object.
- Caching the Theme Object.
- Reloading the Theme Object when Theme configuration changes.
- Providing the Theme Object to consumers.

The Theme Manager shall operate on the single current Theme configuration defined for Family Book Version 1.

Theme Definition Files are loaded by the Theme Loader.

---

# 5. Non-Responsibilities

The Theme Manager shall not be responsible for:

- Editing user interface
- Family chart layout
- Relationship routing
- Rendering
- PDF generation
- Publication generation
- Project management
- Reading Theme Definition Files
- Parsing Theme Definition Files
- Interpreting or resolving Theme Definition File properties

---

# 6. Theme Operations

The Theme Manager provides the following logical operations for the current Theme:

- Load Current Theme
- Replace Current Theme
- Save Theme Changes
- Validate Current Theme
- Reload Theme
- Retrieve Theme Object

Theme Definition loading is performed by the Theme Loader.

When a Theme Definition File has been successfully interpreted and resolved, the Theme Loader shall submit the complete resolved Theme property set to the Theme Manager.

The Theme Manager shall perform the Replace Current Theme operation by persisting the complete resolved Theme property set atomically through the Database Subsystem.

Replace Current Theme shall replace the persistent Theme configuration only when the complete replacement succeeds.

Version 1 does not require operations for:

- Creating multiple Themes
- Cloning Themes
- Deleting Themes
- Listing multiple available Themes

Such capabilities require explicit future specification.

The implementation of the Theme Manager operations is outside the scope of this specification.

---

# 7. Theme Lifecycle

The Version 1 Theme lifecycle concerns the single current Theme configuration.

```text
Persistent Theme Configuration
        │
        ▼
Load Current Theme
        │
        ▼
Validate Theme
        │
        ▼
Resolve Theme Assets
        │
        ▼
Construct Theme Object
        │
        ▼
Cache Theme Object
        │
        ▼
Provide Theme Object
        │
        ▼
Theme Configuration Changes
        │
        ▼
Save Theme Changes
        │
        ▼
Reload Theme Object
```

Theme Definition File loading is initiated and controlled by the Theme Loader.

The Theme Loader interprets the Theme Definition File and submits the complete resolved Theme property set to the Theme Manager.

The Theme Manager persists the resolved Theme property set through the Database Subsystem within the project context established by the Project subsystem.

Following successful persistence, the Theme Manager governs the current runtime Theme used by application consumers.

---

# 8. Theme Loading

## 8.1 Purpose

The Theme Manager is responsible for loading the current Theme from persistent Theme storage.

The Theme Manager shall not read or parse Theme Definition Files.

Theme Definition Files are handled by the Theme Loader.

## 8.2 Loading Process

The Theme Manager loading process consists of the following stages.

1. Read the current Theme properties from `theme_property`.
2. Validate that the persistent Theme configuration is usable.
3. Resolve Theme Assets.
4. Construct the Theme Object.
5. Cache the Theme Object.
6. Provide the Theme Object to consumers.

Only successfully validated Themes shall be made available to consumers.
---

# 9. Theme Saving

## 9.1 Purpose

The Theme Manager is responsible for persisting permitted modifications to the current Theme.

Saving Theme changes is distinct from replacing the current Theme from a Theme Definition File.

Complete Theme replacement initiated by the Theme Loader shall use the Replace Current Theme operation defined in Section 6.

## 9.2 Saving Process

Before Theme changes are persisted, the Theme Manager shall:

- Validate the resulting Theme configuration.
- Verify Theme Assets affected by the changes.
- Translate the permitted Theme changes into their persistent representation.
- Persist the Theme changes through the Database Subsystem.
- Reload the Theme Object when required.

Invalid Theme configurations shall not be persisted.

The Theme Manager shall not read, parse or serialize Theme Definition Files as part of the Save Theme Changes operation.

---
## 9.2 Saving Process

Before a Theme is saved the Theme Manager shall:

- Validate the Theme
- Verify Theme Assets
- Serialize the Theme Definition
- Persist the Theme

Invalid Themes shall not be saved.

---

# 10. Theme Validation

## 10.1 Purpose

The Theme Manager shall ensure that only valid persistent Theme configurations are made available to consumers.

Detailed reusable Theme validation is the responsibility of the Theme Validator.

## 10.2 Validation

Before constructing or providing a Theme Object, the Theme Manager shall request validation of the persistent Theme configuration.

Validation may include:

- Required Theme properties.
- Property data types.
- Enumeration values.
- Missing properties.
- Invalid property values.
- Asset availability.
- Version compatibility where applicable.

The Theme Manager shall not duplicate validation rules owned by the Theme Validator.

Only valid Themes may be made available to consumers.

---

# 11. Theme Asset Resolution

## 11.1 Purpose

The Theme Manager resolves Theme Assets referenced by the persistent Theme configuration when constructing the Theme Object.

The Theme Manager shall not read Theme Definition Files for asset resolution.

Theme Definition Files are interpreted by the Theme Loader before their values become persistent Theme configuration.

## 11.2 Supported Assets

Version 1 Theme Assets include:

- Fonts
- Images
- Symbols

Colors are Theme property values and are not Theme Assets.

The Theme Manager shall verify that referenced Theme Assets required by the current Theme are available before constructing the Theme Object.
---

# 12. Theme Object Construction

## 12.1 Purpose

The Theme Manager constructs the runtime Theme Object defined by FB-8200.

The Theme Object is independent of both Theme Definition Files and the persistent storage implementation.

## 12.2 Transformation

```text
theme_property
      │
      ▼
Theme Manager
      │
      ▼
Theme Object
```

The Theme Manager is responsible for translating persistent Theme properties into the hierarchical Theme Object consumed by the application.

The Theme Manager shall not read or interpret Theme Definition Files when constructing the Theme Object.

---

# 13. Theme Cache

## 13.1 Purpose

Constructed Theme Objects may be cached for reuse.

## 13.2 Cache Behaviour

Theme Objects shall:

- Be immutable
- Be shared by consumers
- Be reloaded only when the Theme changes

Caching is an implementation detail managed exclusively by the Theme Manager.

---

# 14. Consumer Interface

Consumers obtain Theme information exclusively through the Theme Manager.

Consumers shall receive only a Theme Object.

Consumers shall never access:

- Theme Definition Files
- Theme Assets
- Storage implementation

The Theme Manager provides complete isolation between Theme storage and Theme consumption.

---

# 15. Error Handling

The Theme Manager shall detect and report errors related to persistent Theme loading and Theme Object construction.

These may include:

- Missing persistent Theme configuration.
- Invalid persistent Theme values.
- Missing Theme Assets.
- Invalid property values.
- Theme validation failure.
- Theme Object construction failure.

Errors related specifically to reading or parsing Theme Definition Files belong to the Theme Loader.

Invalid Themes shall not be made available to consumers.
---

# 16. Related Specifications

- FB-8000 — Theme Subsystem Overview
- FB-8100 — Theme Architecture
- FB-8150 — Theme Definition File Specification
- FB-8200 — Theme Object Model
- FB-8250 — Theme Property Catalog