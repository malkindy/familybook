# FB-6000 — Application Architecture

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

This document defines the architecture of the Family Book application.

Its purpose is to define the responsibilities of each architectural layer and the collaboration between them.

The objective is to ensure that every responsibility exists in exactly one layer and that future development follows a consistent architectural model.

This document is normative.

Implementations shall conform to this architecture.

---

# 2. Architectural Principles

The Family Book application is divided into independent architectural layers.

Each layer has a single responsibility.

Each layer communicates only with the layer immediately below it.

Higher layers shall never depend directly upon lower implementation details.

---

# 3. Architecture

```
+------------------------------------------------------+
|                  Web Application                     |
+------------------------------------------------------+
| Routes                                               |
| Templates                                            |
| HTTP Requests                                        |
| User Session                                         |
+------------------------------------------------------+
                        │
                        ▼
+------------------------------------------------------+
|               Application Layer                      |
+------------------------------------------------------+
| Application Services                                 |
| Application Workflows                                |
| Use Cases                                            |
+------------------------------------------------------+
                        │
                        ▼
+------------------------------------------------------+
|                  Domain Layer                        |
+------------------------------------------------------+
| Project                                              |
| ImportService                                        |
| ChartService (future)                                |
| BookService (future)                                 |
+------------------------------------------------------+
                        │
                        ▼
+------------------------------------------------------+
|                 Database Layer                       |
+------------------------------------------------------+
| Operations                                            |
| Persistence                                           |
| SQLite                                                |
+------------------------------------------------------+
```

---

# 4. Layer Responsibilities

## 4.1 Web Application

The Web Application is responsible for:

- User interaction.
- Navigation.
- HTTP request handling.
- HTML rendering.
- Session management.

The Web Application shall not:

- Execute SQL.
- Parse GEDCOM files.
- Perform business operations.
- Access Persistence directly.

The Web Application communicates exclusively with the Application Layer.

---

## 4.2 Application Layer

The Application Layer represents the public interface of the Family Book system.

Every public operation represents one application use case.

Typical examples include:

- Create Project
- Open Project
- Close Project
- Import Genealogy
- Generate Book
- Publish Book

The Application Layer coordinates lower components.

The Application Layer contains no HTML and no SQL.

---

## 4.3 Domain Layer

The Domain Layer implements Family Book functionality.

Examples include:

- Project management
- GEDCOM import
- Book generation
- Chart generation

The Domain Layer contains no HTTP concepts and no presentation logic.

---

## 4.4 Database Layer

The Database Layer stores and retrieves information.

Responsibilities include:

- Database connections.
- SQL execution.
- Persistence.
- Transactions.

The Database Layer contains no business logic.

## 4.5 Components

The Family Book architecture is composed of independent components.

A component is an architectural unit that owns one well-defined responsibility.

Each component:

- exposes a well-defined public interface,
- hides its implementation,
- collaborates only through defined interfaces,
- owns exactly one architectural responsibility.

Components shall not duplicate responsibilities.

---

# 5. Component Ownership

Each responsibility belongs to exactly one component.

| Responsibility | Owner |
|----------------|-------|
| User Interface | Web Application |
| Navigation | Web Application |
| Session Management | Web Application |
| Application Use Cases | Application Layer |
| Project Management | Project |
| Genealogy Import | ImportService |
| Chart Generation | ChartService |
| Book Generation | BookService |
| Database Operations | Operations |
| Persistence | Persistence |

No responsibility shall exist in more than one component.

---

## 5.1 Project Component

The Project component is responsible for the management of Family Book projects.

Typical responsibilities include:

- Create a project.
- Delete a project.
- Verify project existence.
- Verify project integrity.
- Install the project database schema.
- Verify the project database schema.
- Acquire access to the project database.
- Release access to the project database.

The Project component is not responsible for:

- User interaction.
- Application workflows.
- GEDCOM import.
- Book generation.
- Chart generation.

---

## 5.2 ImportService Component

ImportService is responsible for importing genealogy into a Family Book project.

Typical responsibilities include:

- Read GEDCOM data.
- Validate imported genealogy.
- Create domain objects.
- Store genealogy through the Database Layer.

ImportService is not responsible for:

- Project selection.
- User interaction.
- Application workflows.
- Database connection management.

---

## 5.3 Operations Component

Operations provides high-level database operations required by Domain Components.

It represents the only interface between Domain Components and Persistence.

Operations is responsible for:

- Executing database operations.
- Managing transactions.
- Calling Persistence.

Operations is not responsible for:

- SQL implementation details.
- Business rules.
- User interaction.

---

## 5.4 Persistence Component

Persistence is responsible for communication with the database engine.

Responsibilities include:

- Opening database connections.
- Closing database connections.
- Executing SQL.
- Managing SQLite resources.

Persistence contains no business logic and no application workflow.
---

# 6. Current Project

The Current Project represents the project selected by the user.

It is application state.

It is not a database connection.

The Current Project may be stored by the Web Application and supplied to Application Services whenever required.

---

# 7. Database Connections

Database connections are implementation details.

They shall never become part of the Web Application.

They shall never become part of the user session.

Application use cases shall acquire the required resources, perform their work, and release those resources before returning.

Application Components shall acquire the required implementation resources, perform the requested use case, and release those resources before returning control to the caller.

The Presentation Layer shall never acquire or release implementation resources directly.
---

# 8. Public Contract

The Web Application communicates exclusively through the Application Layer.

Changes below the Application Layer shall not require modifications to:

- Routes
- Templates
- Navigation
- Session management

---

# 9. Design Rules

## Rule 1

Every responsibility has exactly one owner.

---

## Rule 2

Every layer depends only upon the layer immediately below it.

---

## Rule 3

Implementation details shall never leak into higher layers.

---

## Rule 4

Application use cases define the public behaviour of the system.

They form the contract between the Web Application and the Family Book core.

---

## Rule 5

Architectural decisions shall be documented before implementation.

No implementation shall introduce architectural behaviour that is not defined by this document.

---

# 10. Compliance

All future development shall conform to this architecture.

If implementation reveals behaviour not covered by this document, this document shall be updated before the implementation proceeds.

