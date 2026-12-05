# FB-5100
# Family Book Web Application Capability Inventory

**Version:** 0.1 (Draft)

---

# 1. Purpose

This document identifies the user capabilities that will be provided through
the Family Book Web Application.

It serves as the functional inventory for the web application and provides a
roadmap for progressively exposing the capabilities of the Family Book engine
through an intuitive and integrated user interface.

The capabilities identified within this document are independent of their
implementation and are organized according to the user's workflow rather than
the internal software architecture.

This document is intended for planning and prioritization. Detailed behaviour,
interaction and visual design will be specified separately as each capability
is implemented.

---

# 2. Project Lifecycle

## 2.1 Project Creation

| Capability | Status |
|------------|--------|
| Create a new project | Complete |
| Specify project name | Complete |
| Specify project location | Complete |
| Specify project description | Complete |
| Initialize project | Complete |
| Open newly created project | Complete |

---

## 2.2 Project Management

| Capability | Status |
|------------|--------|
| Open an existing project | Complete |
| Close the active project | Complete |
| Display the active project | Complete |
| Rename a project | Planned |
| Delete a project | Planned |
| Duplicate a project | Planned |
| Archive a project | Planned |
| Restore a project | Planned |

---

## 2.3 Project Information

| Capability | Status |
|------------|--------|
| View project information | Planned |
| View project statistics | Planned |
| View project properties | Planned |
| Edit project properties | Planned |
| View project activity | Planned |
| View project status | Planned |

---

## 2.4 Project Maintenance

| Capability | Status |
|------------|--------|
| Backup project | Planned |
| Restore project | Planned |
| Compact project database | Planned |
| Validate project | Planned |
| Repair project | Planned |
---

# 3. Import Lifecycle

## 3.1 GEDCOM Import

- Select GEDCOM file.
- Import genealogy.
- Monitor import progress.
- Cancel import.
- Resume interrupted import.

---

## 3.2 Import Review

- View import summary.
- View import statistics.
- Review imported persons.
- Review imported families.
- Review family relationships.
- Review warnings.
- Review skipped records.
- Review unresolved references.

---

## 3.3 Import History

- View previous imports.
- Compare imports.
- Re-import genealogy.
- Remove import history.

---

# 4. Genealogy

## 4.1 Persons

- Browse persons.
- Search persons.
- Filter persons.
- View person details.
- Edit person information.
- View related families.

---

## 4.2 Families

- Browse families.
- Search families.
- View family details.
- View family members.
- View family relationships.

---

## 4.3 Navigation

- Navigate between persons.
- Navigate between families.
- Navigate through relationships.
- Locate referenced records.

---

# 5. Charts

*(Future subsystem)*

## 5.1 Chart Generation

- Generate charts.
- Select chart type.
- Configure chart options.

---

## 5.2 Layout Optimization

- Generate layout.
- Compare layouts.
- Evaluate layout quality.
- Regenerate layout.
- Save layout.

---

## 5.3 Layout Review

- View generated charts.
- Inspect chart placement.
- Accept layout.
- Reject layout.

---

# 6. Themes

*(Future subsystem)*

## 6.1 Theme Management

- Browse themes.
- Create theme.
- Duplicate theme.
- Delete theme.
- Edit theme.

---

## 6.2 Theme Configuration

- Configure typography.
- Configure colours.
- Configure spacing.
- Configure page layout.
- Configure chart appearance.

---

## 6.3 Theme Preview

- Preview theme.
- Compare themes.
- Apply theme.

---

# 7. Publication

*(Future subsystem)*

## 7.1 Publication Preparation

- Configure publication.
- Validate publication.
- Review publication.

---

## 7.2 Publication Generation

- Generate publication.
- Preview publication.
- Export PDF.
- Produce publication editions.

---

## 7.3 Publication Management

- View generated publications.
- Regenerate publication.
- Archive publication.
- Compare publication versions.

---

# 8. Application

## 8.1 Preferences

- Configure application settings.
- Configure default project location.
- Configure working directories.

---

## 8.2 Help

- View documentation.
- View diagnostics.
- View application information.

---

# 9. Capability Status

Each capability progresses through the following implementation stages.

| Status | Description |
|---------|-------------|
| Planned | Capability identified but not yet designed. |
| Specified | Functional specification completed. |
| Engine | Implemented within the Family Book engine. |
| Web | Available through the web application. |
| Complete | Fully implemented and integrated. |

---

# 10. Prioritization

Capabilities will be implemented incrementally according to project priorities.

Initial development will focus on:

1. Project Lifecycle
2. Import Lifecycle
3. Genealogy
4. Charts
5. Themes
6. Publication

The priority order may evolve as the Family Book ecosystem expands.



## The Golden Rule

Every feature begins with a capability and ends with a user experience.

Meaning we always follow this sequence:

Capability
        │
        ▼
Application Service
        │
        ▼
Engine
        │
        ▼
Persistence
        │
        ▼
Web Workspace

This keeps us from ever writing Flask code "just because we need a page."

I also suggest a branch objective

Let's write it down so we know when this branch is complete.

## Branch Goal

Transform the existing Family Book engine into an interactive web application without changing the underlying business architecture.

Success means that a user can perform the complete Project Lifecycle through the browser using the same engine that is currently exercised by the verification scripts.

Our first implementation milestone

I think we should deliberately keep it small.

Milestone 1 — Project Lifecycle

Deliverables:

Project Workspace
Create Project
Open Project
Close Project
View Project Information

No GEDCOM import.

No genealogy.

No charts.

Just one polished, complete workflow.

Then Milestone 2

Only after Milestone 1 feels good do we move to:

Import Workspace

Because now we'll already have:

active project
navigation
dialogs
application services
project context

Everything the import subsystem needs.