# FB-8100 — Theme Architecture

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This document defines the internal architecture of the Theme subsystem.

It specifies the major Theme components, their responsibilities, and the interaction between those components.

This document does not define the internal structure of the Theme Object or individual Theme properties. Those are specified separately in FB-8200.

---

# 2. Design Goals

The Theme subsystem shall satisfy the following goals.

- Provide a complete Theme at all times.
- Isolate all Theme storage from consuming subsystems.
- Support automatic initialization using built-in Theme definition files.
- Provide a single source of Theme configuration.
- Allow future expansion without affecting consuming subsystems.
- Hide all implementation details from Theme consumers.

---

# 3. Architectural Principles

The Theme subsystem is based on the following principles.

## 3.1 Theme Always Exists

The application shall always have a complete Theme available.

If no Theme has yet been configured, the Theme subsystem shall automatically initialize itself using the default built-in Theme.

---

## 3.2 Separation of Responsibilities

Each Theme component has a single clearly defined responsibility.

No component performs the responsibilities of another.

---

## 3.3 Encapsulation

The database schema is internal to the Theme subsystem.

Other subsystems shall never access Theme tables directly.

---

## 3.4 Theme Object as the Public Contract

The Theme Object is the public contract between the Theme subsystem and all consuming subsystems.

Consumers shall interact only with the Theme Object.

Consumers shall never interpret database records or Theme Definition Files.

---

## 3.5 Storage Independence

The internal organisation of the Theme Object is independent of both the Theme Definition Files and the database schema.

The Theme Manager is responsible for translating persistent Theme storage into the Theme Object.

---

# 4. Theme Components

The Theme subsystem consists of the following components.

## 4.1 Theme Loader

Responsible for loading Theme Definition Files and populating the Theme database.

Responsibilities

- Read Theme Definition Files.
- Validate file structure.
- Populate `theme_property`.
- Replace the active Theme.

The Theme Loader does not construct Theme Objects.

---

## 4.2 Theme Manager

Responsible for providing the current Theme.

Responsibilities

- Load Theme information from the database.
- Construct the Theme Object.
- Save Theme changes.
- Coordinate Theme initialization.
- Translate between persistent storage and the Theme Object.

The Theme Manager is the only component permitted to access the Theme database.

---

## 4.3 Theme Object

Represents the complete Theme used by the application.

The Theme Object provides structured access to Theme information.

The Theme Object is intentionally independent of:

- Theme Definition Files
- Database schema
- User Interface

The internal structure of the Theme Object is defined in FB-8200.

---

## 4.4 Theme Editor

Provides the user interface for editing Theme properties.

Responsibilities

- Display Theme properties.
- Validate user input.
- Save modifications.
- Load built-in Theme Definition Files.

---

## 4.5 Theme Validator

Validates Theme configuration.

Responsibilities

- Validate property values.
- Validate property relationships.
- Report configuration errors.

---

# 5. Theme Architecture

The Theme subsystem is organised as follows.

```
Built-in Theme Definition Files
                │
                ▼
          Theme Loader
                │
                ▼
         theme_property
                │
                ▼
          Theme Manager
                │
                ▼
          Theme Object
        ┌───────┼────────┐
        ▼       ▼        ▼
   Layout    Publication  Renderer
```

---

# 6. Theme Initialization

The initialization sequence shall be:

```
Application Starts

        │

        ▼

   Theme Manager

        │

Theme Configured?

   │           │
  Yes         No
   │           │
   ▼           ▼

Load Theme   Theme Loader

                │

      Load Default Theme

                │

      Populate theme_property

                │

                ▼

         Load Theme

                ▼

     Construct Theme Object

                ▼

        Provide Theme
```

---

# 7. Theme Editing

Theme editing follows the sequence below.

```
Theme Editor

      │

      ▼

Theme Manager

      │

      ▼

theme_property

      │

      ▼

Reload Theme

      │

      ▼

Construct Theme Object

      │

      ▼

Notify Consumers
```

---

# 8. Theme Consumption

Consuming subsystems shall request the Theme from the Theme Manager.

Consumers shall never:

- Access the Theme database.
- Parse Theme Definition Files.
- Interpret Theme storage.

Consumers operate exclusively on the Theme Object.

---

# 9. Public Interface

The Theme subsystem exposes a single public access point.

**Theme Manager**

The Theme Manager provides access to the active Theme Object.

---

# 10. Error Handling

If the Theme database is empty, the Theme subsystem shall automatically initialize the default Theme.

If a Theme Definition File is invalid, the Theme Loader shall reject the file and preserve the existing Theme.

If Theme validation fails, the existing Theme shall remain active.

---

# 11. Version 1 Constraints

Version 1 supports one active Theme.

The Theme database contains a single Theme configuration.

Built-in Theme Definition Files may be supplied with the application.

Loading a built-in Theme replaces the active Theme.

Support for multiple simultaneously stored Themes is outside the scope of Version 1.

---

# 12. Related Specifications

- FB-8000 — Theme Subsystem Overview
- FB-8150 — Theme Definition File Specification
- FB-8200 — Theme Object Model
- FB-8250 — Theme Property Catalog
- FB-8300 — Theme Loader
- FB-8400 — Theme Manager
- FB-8500 — Theme Editor