# FB-6100 — Import Progress Reporting

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

This document defines how the Family Book application reports the
progress of a genealogy import.

Its objective is to allow the Application Layer to report progress
without coupling the Import Subsystem to any presentation technology.

The design shall support future web interfaces, desktop interfaces,
command-line tools and automated testing.

---

# 2. Motivation

Importing a GEDCOM file is a long-running operation.

Users should receive progress information while the import is running.

Progress reporting shall not become part of the import logic itself.

---

# 3. Architectural Principles

Import progress is application state.

Import progress is not business logic.

Import progress is not presentation logic.

The Import Subsystem reports progress.

The Application Layer decides how to use that information.

The Web Application decides how to display it.

---

# 4. Architecture

```
Web Application
        │
        ▼
Application Layer
        │
Progress Callback
        │
        ▼
ImportService
```

The Import Service never communicates directly with Flask,
templates, HTML, JavaScript or HTTP.

---

# 5. Progress Events

The Import Service shall report the following milestones.

1. Registering Import
2. Importing Persons
3. Importing Families
4. Importing Family Relationships
5. Import Complete

Future milestones may be added without changing the public contract.

---

# 6. Progress Callback

The Import Service shall optionally receive a callback function.

Example:

```python
ImportService(
    operations,
    progress_callback,
)
```

The callback receives a single string describing the current activity.

Example:

```python
progress_callback(
    "Importing persons..."
)
```

If no callback is supplied, the Import Service shall continue normally.

---

# 7. Responsibilities

## Import Service

Responsible for reporting progress.

Responsible for deciding when progress changes.

Not responsible for displaying progress.

---

## Application Layer

Responsible for supplying the callback.

Responsible for deciding how progress information is propagated.

---

## Web Application

Responsible for presenting progress.

Examples include:

- Status text
- Progress bar
- Server-Sent Events
- WebSocket
- Command-line output

The Web Application shall not modify Import Service behaviour.

---

# 8. Design Rules

## Rule 1

Import logic shall never depend upon presentation.

---

## Rule 2

Progress reporting shall be optional.

---

## Rule 3

The absence of a callback shall not change import behaviour.

---

## Rule 4

Progress messages shall describe application milestones rather than
implementation details.

---

# 9. Future Extensions

This architecture supports future implementations including:

- Browser polling
- Server-Sent Events
- WebSockets
- Desktop applications
- Console applications
- Automated test logging

No modification to Import Service shall be required.

---

# 10. Compliance

All future progress reporting shall conform to this document.

Presentation technologies may evolve independently of the Import
Subsystem.