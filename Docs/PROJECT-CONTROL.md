# Family Book Publication — Project Control

**Document:** PROJECT-CONTROL.md

**Version:** 2.0

**Status:** Active

**Last Updated:** 2026-08-01

---

# 1. Objective

Develop software that transforms genealogical data from a GEDCOM (`.ged`)
file into a complete, professional, press-ready Family Book.

The complete production pipeline is:

    GEDCOM
        │
        ▼
    SQLite Database
        │
        ▼
    Publication Model
        │
        ▼
    Automatic Family Charts
        │
        ▼
    HTML/CSS/SVG
        │
        ▼
    Prince
        │
        ▼
    PDF/X-4

The generated publication shall require no manual editing before
professional printing.

---

# 2. Project Vision

The Family Book project is intended to become a deterministic publication
system rather than a genealogy viewer.

Every publication shall be reproducible from the same genealogy and the
same approved specifications.

Implementation shall follow approved architecture rather than allowing
implementation decisions to redefine the system.

---

# 3. Non-Negotiable Requirements

The Version 1 system shall:

- import genealogy from GEDCOM;
- preserve genealogy accurately;
- store genealogy in a structured SQLite database;
- generate family charts automatically;
- generate publication-ready page content;
- generate a complete individual index;
- support configurable themes;
- support configurable typography;
- produce professional print-quality output; and
- generate PDF/X-4 requiring no manual layout correction.

---

# 4. Project Approach

Development follows a specification-first engineering methodology.

The governing principles are:

- architecture before implementation;
- approved specifications remain authoritative;
- implementation is translation rather than redesign;
- important decisions remain frozen unless deliberately reopened;
- repository documents constitute the project record;
- implementation shall remain reproducible.

---

# 5. Decision Status

Project decisions use the following states.

**DECIDED**

Approved and frozen unless deliberately reopened.

**OPEN**

Requires further design.

**VALIDATION REQUIRED**

Requires technical demonstration before becoming architecture.

---

# 6. Technical Risks

The principal technical risks identified during project definition have
been addressed.

| Risk | Status |
|------|--------|
| Automatic chart layout | ✅ Cleared |
| Large and complex genealogies | ✅ Cleared |
| GEDCOM import fidelity | ✅ Cleared |
| Automated professional PDF generation | ✅ Cleared |

Future implementation risks shall be managed through controlled
engineering rather than architectural redesign.

---

# 7. Working Rules

The repository is the authoritative project memory.

Conversation history shall never be considered authoritative.

At the completion of each significant stage the repository shall record:

- current project phase;
- current implementation authority;
- current working document;
- completed milestone;
- current engineering objective; and
- next implementation milestone.

---

# 8. System Architecture

| Component | Choice |
|------------|--------|
| Programming Language | Python |
| Web Backend | Flask |
| Database | SQLite |
| Frontend | HTML + CSS + JavaScript |
| Chart Representation | HTML / CSS / SVG |
| Production Renderer | Prince |
| Final Output | PDF/X-4 |

---

# 9. Specification Baseline

The Family Book Version 1 specification corpus is complete.

The authoritative specifications are:

| Document | Status |
|----------|--------|
| FB-0600 — Logical Database Design | ✅ Frozen |
| FB-1000 — Physical Database Schema | ✅ Frozen |
| FB-1100 — SQLite DDL Implementation Standard | ✅ Frozen |

Together these documents define the approved Version 1 database
implementation baseline.

No further architectural database work is planned before implementation.

---

# 10. Project Timeline

| Phase | Status |
|------|--------|
| Vision & Feasibility | ✅ Complete |
| Logical Database Design | ✅ Complete |
| Physical Database Design | ✅ Complete |
| SQLite Implementation Standard | ✅ Complete |
| Executable SQLite Schema | ▶ In Progress |
| Schema Verification | ⏳ Planned |
| Database Initialisation | ⏳ Planned |
| GEDCOM Import | ⏳ Planned |
| Publication Generation | ⏳ Planned |
| Chart Generation | ⏳ Planned |
| PDF/X-4 Production | ⏳ Planned |

---

# 11. Project Progress

| # | Milestone | Status |
|---|-----------|--------|
| 1 | Technical feasibility | ✅ Complete |
| 2 | Logical database architecture | ✅ Complete |
| 3 | Physical database architecture | ✅ Complete |
| 4 | Publication specification | ✅ Complete |
| 5 | Chart specification | ✅ Complete |
| 6 | Theme specification | ✅ Complete |
| 7 | Rendering specification | ✅ Complete |
| 8 | Production specification | ✅ Complete |
| 9 | SQLite implementation standard | ✅ Complete |
| 10 | Executable SQLite schema | ▶ In Progress |
| 11 | Schema verification | ⏳ Planned |
| 12 | Database initialisation | ⏳ Planned |
| 13 | GEDCOM importer | ⏳ Planned |
| 14 | Publication engine | ⏳ Planned |
| 15 | Chart engine | ⏳ Planned |
| 16 | Production pipeline | ⏳ Planned |

---

# 12. Current Project Position

The Family Book project has completed its architecture phase.

The logical architecture, physical architecture and SQLite implementation
standard have been approved and frozen.

The project has now entered the implementation phase.

Implementation proceeds directly from the approved specification stack:

    FB-0600
        │
        ▼
    FB-1000
        │
        ▼
    FB-1100
        │
        ▼
    Executable SQLite Implementation

No further database architecture work is planned before implementation.

---

# 13. Current Working Point

**Current Phase**

    Phase 2
    Executable SQLite Database Implementation

**Current Implementation Authority**

    FB-0600
    FB-1000
    FB-1100

**Current Engineering Objective**

Create the executable Version 1 SQLite database.

**Current Deliverables**

    schema.sql

    verify_schema.py

    create_database.py

**Last Completed Milestone**

FB-1100 engineering review completed.

SQLite implementation standard approved.

---

# 14. Immediate Roadmap

The immediate implementation sequence is:

    schema.sql
          │
          ▼
    verify_schema.py
          │
          ▼
    create_database.py
          │
          ▼
    GEDCOM Import
          │
          ▼
    Publication Model
          │
          ▼
    Family Charts
          │
          ▼
    Book Assembly
          │
          ▼
    Prince Rendering
          │
          ▼
    PDF/X-4

Every implementation stage shall conform to the frozen specifications.

Implementation shall introduce no new architectural decisions.

---

# 15. Next Engineering Milestone

The next milestone is completion of the executable SQLite schema.

This milestone includes:

- implementation of all eleven approved application-data tables;
- implementation of all approved SQLite constraints;
- implementation of all approved foreign keys;
- implementation of all approved indexes;
- successful schema verification; and
- establishment of the executable Version 1 database baseline.

---

# 16. Project Status

**Current Status**

    Phase 2 Active

**Architecture**

    Complete

**Implementation**

    Commenced

**Current Deliverable**

    schema.sql

**Specification Baseline**

    Frozen

**Overall Project State**

The project has transitioned from architecture to implementation.

Future work shall focus on engineering execution of the approved
specifications rather than further database design.

The repository specifications constitute the authoritative implementation
baseline for Family Book Version 1.