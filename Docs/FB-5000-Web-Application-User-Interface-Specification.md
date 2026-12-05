# FB-5000
# Family Book Web Application User Interface Specification

**Version:** 0.1 (Draft)

---

# 1. Purpose

## 1.1 Overview

The Family Book Web Application provides the primary interaction environment
for the Family Book ecosystem. It enables genealogists to create, manage,
review, optimize and publish Family Book projects through a unified and
integrated workspace.

The application is not merely a user interface for the Family Book engine,
nor a collection of independent web pages. Instead, it provides a cohesive
working environment that guides users through the complete lifecycle of a
Family Book project, from the creation of a project and the import of
genealogical data, to the generation of charts, optimization of layouts,
configuration of publication themes, and production of professionally
published books.

The web application serves as the central point of interaction between the
user and all Family Book subsystems.

---

## 1.2 Scope

This specification defines the overall user interface architecture,
interaction principles, application layout, navigation model, and common user
interface components of the Family Book Web Application.

Detailed specifications for individual workspaces and future subsystems,
including chart layout, publication design, theme management and other
specialized components, are intentionally excluded from this document and will
be defined by their respective subsystem specifications.

---

## 1.3 Objectives

The objectives of the Family Book Web Application are to:

- Provide a unified workspace for the management of Family Book projects.

- Guide users naturally through the lifecycle of a Family Book publication.

- Present complex publishing workflows through a simple and intuitive user
  experience.

- Maximize the available workspace for visual activities such as chart layout,
  publication design and document review.

- Provide consistent interaction patterns across all Family Book subsystems.

- Integrate existing and future Family Book subsystems into a single coherent
  application.

  # 2. Design Philosophy

The Family Book Web Application is designed as a professional publishing
environment for genealogists. Its purpose is not merely to expose the
capabilities of the underlying software, but to provide a coherent and
productive workspace through which users transform genealogical information
into professionally published family books.

The design of the application is governed by the following principles.

---

## 2.1 User-Oriented Design

The application is designed around the user's objective rather than the
internal software architecture.

Users interact with projects, publications, layouts and themes, not with
database tables, services or implementation details. The internal architecture
of the Family Book ecosystem shall remain transparent to the user whenever
possible.

---

## 2.2 Workflow-Oriented Design

The application reflects the natural lifecycle of a Family Book project.

Rather than presenting isolated functions, the user interface guides users
through successive stages of the publishing process, allowing each completed
activity to become the foundation for the next.

The application shall encourage progression through the publishing workflow
while allowing users to revisit previous stages whenever refinement is
required.

---

## 2.3 Workspace-First Design

The primary purpose of the application is to provide an effective working
environment.

Visual workspaces, including chart layout, publication design and document
review, shall receive the maximum practical screen area. Navigation, menus,
toolbars and auxiliary controls shall remain compact and subordinate to the
user's working area.

The application shall prioritize the user's work over the surrounding user
interface.

---

## 2.4 Unified User Experience

The Family Book Web Application shall behave as a single integrated
application.

Users should experience a continuous working environment rather than a
collection of independent web pages.

Navigation between workspaces shall preserve context and maintain the user's
awareness of the current project and its state.

---

## 2.5 Interactive Information

Information stored within a Family Book project is intended for interaction,
not merely storage.

The application shall provide users with the ability to explore, review,
validate, compare, configure, optimize and publish project information.

Data shall be presented as meaningful information within the publishing
workflow rather than as database records.

---

## 2.6 Progressive Integration

The Family Book ecosystem consists of multiple specialized subsystems.

As additional subsystems are developed, they shall integrate naturally into
the existing application framework without altering the overall interaction
model or disrupting the user's workflow.

The application architecture shall support long-term growth while preserving a
consistent user experience.

# 3. Application Architecture

## 3.1 Overview

The Family Book Web Application constitutes the primary interaction layer of
the Family Book ecosystem.

It provides a unified workspace through which users access and coordinate the
capabilities of the underlying Family Book subsystems. The web application
does not replace these subsystems; instead, it presents their functionality
through a consistent and integrated user experience.

The application shall remain independent of the implementation details of the
underlying services and shall communicate exclusively through the public
interfaces exposed by the Family Book engine.

---

## 3.2 Architectural Position

The Family Book ecosystem is composed of multiple cooperating subsystems,
each responsible for a specific domain of functionality.

The web application acts as the orchestration layer through which users
interact with these subsystems.

Examples include, but are not limited to:

- Project Management
- Data Import
- Genealogical Data Management
- Chart Generation
- Layout Optimization
- Theme Management
- Publication Generation

The web application shall provide a unified interaction model regardless of
which subsystem is currently active.

---

## 3.3 Workspace Model

The application is organized as a collection of workspaces.

A workspace represents a complete working environment dedicated to a specific
activity within the lifecycle of a Family Book project.

Unlike conventional web pages, workspaces maintain the user's context and
provide all information and tools required to accomplish a particular task.

Each workspace may expose one or more underlying Family Book subsystems while
preserving a consistent application layout and interaction model.

---

## 3.4 Project-Centric Operation

All activities within the application are performed in the context of an
active Family Book project.

The currently active project provides the operational context for all
subsystems, including data import, chart generation, theme configuration and
publication management.

The application shall continuously communicate the identity and status of the
active project to the user.

When no project is open, the application shall guide the user toward creating
or opening an existing project before other project-dependent functionality
becomes available.

---

## 3.5 Separation of Responsibilities

The web application is responsible for:

- Presenting information to the user.

- Managing user interaction.

- Coordinating user workflows.

- Displaying the current state of Family Book projects.

The Family Book engine remains responsible for:

- Business rules.

- Data validation.

- Data persistence.

- Import processing.

- Chart generation.

- Publication processing.

The web application shall avoid duplicating business logic implemented within
the Family Book engine.

# 4. Application Layout

## 4.1 Overview

The Family Book Web Application shall provide a consistent and unified
application layout throughout the lifetime of a user session.

Regardless of the active workspace, the overall application structure shall
remain familiar, allowing users to concentrate on their work rather than on
the mechanics of navigation.

The application layout shall prioritize the working area while maintaining
continuous awareness of the current project and application status.

---

## 4.2 Layout Structure

The application consists of four principal interface regions:

1. Application Header

2. Navigation Bar

3. Workspace

4. Status Bar

These regions form the permanent framework of the application.

Only the workspace changes as the user moves between different activities.

---

## 4.3 Application Header

The Application Header provides high-level information about the running
application.

It shall include, where appropriate:

- Application identity.

- Active project name.

- Project status.

- Application version.

The header shall occupy the minimum practical vertical space while remaining
clearly visible throughout the session.

---

## 4.4 Navigation Bar

The Navigation Bar provides access to the principal workspaces of the
application.

Navigation shall remain simple, predictable and consistent.

The navigation mechanism shall not dominate the interface and shall occupy
only the space necessary to support efficient movement between workspaces.

Future workspaces may be added without altering the overall navigation model.

---

## 4.5 Workspace

The Workspace is the primary working area of the application.

It is the central location where users perform all meaningful project
activities including project management, data review, chart layout, theme
configuration and publication preparation.

The workspace shall receive the maximum practical screen area.

All supporting interface components shall remain subordinate to the workspace.

The workspace shall adapt to the needs of the currently active activity while
preserving the overall application structure.

---

## 4.6 Status Bar

The Status Bar communicates the operational state of the application.

Typical information presented within the status bar may include:

- Current operation.

- Progress information.

- Validation messages.

- Processing status.

- Completion notifications.

The status bar provides continuous feedback without interrupting the user's
workflow.

---

## 4.7 Adaptive Workspace

Although the application framework remains consistent, individual workspaces
may adapt their internal layout to support specialized activities.

Visual workspaces, including chart layout and publication design, may reduce
or reorganize secondary interface elements in order to maximize the available
working area.

Such adaptations shall preserve the overall identity of the application while
optimizing the user's working environment.

---

## 4.8 Responsive Design

The application shall make efficient use of the available display area across
supported screen sizes.

On larger displays, additional workspace shall be allocated to visual
activities.

On smaller displays, navigation and supporting interface components shall
adapt appropriately while preserving the usability of the primary workspace.

Regardless of display size, the workspace shall remain the dominant element of
the user interface.

# 5. Workspace Model

## 5.1 Overview

The Family Book Web Application is organized as a collection of workspaces.

A workspace represents a complete working environment dedicated to a specific
activity within the lifecycle of a Family Book project. Each workspace
provides the information, tools and interactions necessary to accomplish a
particular objective while preserving the overall application framework.

The workspace is the fundamental interaction unit of the application.

---

## 5.2 Purpose

Unlike traditional web pages, which primarily present information, a
workspace supports productive work.

Each workspace is designed to enable users to perform meaningful activities
without unnecessary navigation or context switching.

Examples include:

- Managing a project.
- Importing genealogical data.
- Reviewing imported information.
- Designing chart layouts.
- Configuring publication themes.
- Preparing publications.

---

## 5.3 Workspace Characteristics

Every workspace shall:

- Operate within the context of the active Family Book project.

- Preserve the common application layout.

- Present only information relevant to the current activity.

- Maximize the available working area.

- Provide immediate access to the tools required for the current task.

- Present contextual information rather than unrelated application features.

---

## 5.4 Context Preservation

Navigation between workspaces shall preserve the operational context of the
current project.

Users should not lose awareness of:

- The active project.

- The current stage of work.

- The current operation.

- The current selection.

Whenever practical, users shall be able to return to a previously visited
workspace without unnecessary reconfiguration.

---

## 5.5 Workspace Independence

Each workspace represents a self-contained working environment.

Changes to one workspace should not require users to understand the internal
implementation of another workspace.

Individual workspaces may evolve independently while preserving a consistent
overall interaction model.

---

## 5.6 Visual Workspaces

Certain Family Book activities are inherently visual.

Examples include:

- Chart layout.

- Theme configuration.

- Publication preview.

- Document review.

Visual workspaces shall prioritize the presentation of visual information over
traditional forms or tabular data.

The majority of the available display area shall be dedicated to the user's
work rather than to interface controls.

---

## 5.7 Information Workspaces

Other activities are primarily information-oriented.

Examples include:

- Project management.

- Import history.

- Data review.

- Validation.

These workspaces may present lists, tables and forms where appropriate while
remaining consistent with the overall application philosophy.

---

## 5.8 Workspace Evolution

The set of available workspaces shall evolve as additional Family Book
subsystems are introduced.

The addition of new workspaces shall not require changes to the fundamental
interaction model of the application.

The workspace concept provides a stable framework capable of supporting the
future growth of the Family Book ecosystem.

# 6. Navigation Model

## 6.1 Overview

Navigation within the Family Book Web Application is designed to support the
natural progression of work while preserving user context.

The navigation model shall encourage continuous interaction with the active
Family Book project rather than movement between unrelated application pages.

Users should experience the application as a single, coherent working
environment.

---

## 6.2 Persistent Application Framework

The principal structural components of the application shall remain visible
throughout the user session.

These include:

- Application Header.

- Navigation Bar.

- Workspace.

- Status Bar.

Navigation between workspaces shall modify only the workspace while preserving
the surrounding application framework.

---

## 6.3 Project Context

The currently active project defines the operational context of the entire
application.

Navigation shall never obscure which project is currently active.

Whenever practical, the project identity shall remain continuously visible.

When no project is active, the application shall guide the user toward opening
or creating a project before project-dependent workspaces become available.

---

## 6.4 Workflow Navigation

Navigation should reflect the logical progression of a Family Book project.

Although users may move freely between workspaces, the application shall
encourage progression through the normal publishing workflow.

Where appropriate, the application may indicate completed, current and pending
activities.

---

## 6.5 Context Preservation

Users shall not lose their working context while navigating.

Navigation shall preserve, whenever practical:

- Active project.

- Current selection.

- User preferences.

- Workspace configuration.

Returning to a previously visited workspace should restore the user's working
environment whenever possible.

---

## 6.6 Minimal Navigation

Navigation elements shall occupy the minimum practical display area.

Navigation exists to support productive work rather than to dominate the user
interface.

Visual workspaces shall always receive priority over navigation components.

---

## 6.7 Future Expansion

The navigation model shall accommodate future Family Book workspaces without
requiring structural changes to the application.

New workspaces shall integrate naturally into the existing navigation
framework while preserving a consistent user experience.

---

## 6.8 Direct Access

Users may access any available workspace directly when appropriate.

The application shall not require users to repeatedly traverse unnecessary
intermediate steps in order to perform routine activities.

While the application encourages a natural publishing workflow, experienced
users shall retain the flexibility to move directly to the workspace required
for their current task.

# 7. Project Lifecycle

## 7.1 Overview

A Family Book project progresses through a number of successive stages from
its initial creation to the production of a professionally published family
book.

The web application shall support this lifecycle by presenting an integrated
working environment that naturally guides users from one stage to the next.

Although users may revisit previous stages at any time, the overall workflow
shall encourage orderly progression through the publication process.

---

## 7.2 Project Creation

Every Family Book publication begins with the creation of a project.

The project establishes the operational context within which all subsequent
activities are performed.

Project information may include, but is not limited to:

- Project name.

- Project location.

- Project description.

- Creation date.

- Project status.

Once created, the project becomes the active working environment.

---

## 7.3 Project Development

During the lifetime of a project, users progressively enrich the project by
performing activities provided by the Family Book ecosystem.

Examples include:

- Importing genealogical data.

- Reviewing imported information.

- Correcting identified issues.

- Designing chart layouts.

- Configuring publication themes.

- Preparing publication content.

Each activity contributes to the evolution of the project toward its final
published form.

---

## 7.4 Iterative Development

Family Book projects are inherently iterative.

Users are expected to revisit previous activities as new information becomes
available or as publication requirements evolve.

Examples include:

- Re-importing updated genealogical data.

- Regenerating chart layouts.

- Refining publication themes.

- Producing multiple publication drafts.

The application shall encourage experimentation and refinement without
penalizing the user for repeating activities.

---

## 7.5 Project State

The application shall continuously maintain and communicate the current state
of the active project.

Examples of project state include:

- Imported.

- Under Review.

- Layout in Progress.

- Publication Draft.

- Publication Ready.

The current project state provides users with an immediate understanding of
their progress.

---

## 7.6 Project Completion

The objective of every Family Book project is the production of one or more
professionally published publications.

Completion of a publication does not necessarily terminate the project.

Projects may continue to evolve through additional corrections, improved
layouts, revised themes and subsequent publication editions.

---

## 7.7 Long-Term Project Evolution

Family Book projects are expected to remain active over extended periods.

As genealogical information grows or publication requirements change, users
may return to an existing project to incorporate additional information,
produce revised publications or generate alternative editions.

The application shall support the long-term evolution of projects throughout
their lifecycle.

# 8. Common User Interface Components

## 8.1 Overview

The Family Book Web Application shall provide a consistent collection of user
interface components that are shared across all workspaces.

These components establish a common interaction model and contribute to a
cohesive user experience throughout the application.

---

## 8.2 Application Header

The Application Header provides continuous awareness of the running
application.

The header shall present high-level information including, where appropriate:

- Application identity.
- Active project.
- Project status.
- Application version.

The header shall remain visible throughout the user session.

---

## 8.3 Navigation

The navigation component provides access to the principal workspaces of the
application.

Navigation shall remain simple, predictable and visually unobtrusive.

The navigation mechanism shall support future expansion without requiring
fundamental changes to the application structure.

---

## 8.4 Workspace

The workspace is the principal working area of the application.

Every workspace shall provide:

- Contextual information.
- Activity-specific tools.
- Visual feedback.
- Results.
- User interaction.

The workspace shall occupy the largest practical portion of the application
window.

---

## 8.5 Status Bar

The Status Bar communicates the operational state of the application.

Information presented may include:

- Ready state.
- Current operation.
- Progress information.
- Warnings.
- Errors.
- Completion notifications.

Status information should be informative without interrupting the user's work.

---

## 8.6 Dialogs

Dialogs provide focused interaction for short-duration tasks.

Typical uses include:

- Confirmation requests.
- Project creation.
- Project selection.
- Warning messages.
- Error reporting.
- Configuration requiring immediate user attention.

Dialogs shall remain concise and task-oriented.

Long-running activities shall be performed within dedicated workspaces rather
than modal dialogs.

---

## 8.7 Notifications

The application shall provide non-intrusive notifications to communicate
important events.

Examples include:

- Operation completed.
- Import finished.
- Publication generated.
- Validation completed.
- Configuration saved.

Notifications shall inform the user without unnecessarily disrupting the
current workflow.

---

## 8.8 Progress Indicators

Operations requiring noticeable processing time shall communicate progress to
the user.

Examples include:

- GEDCOM import.
- Chart generation.
- Layout optimization.
- Publication generation.

Progress indicators shall communicate the current operation together with the
overall processing status whenever practical.

---

## 8.9 Validation Feedback

Whenever user input requires validation, the application shall provide clear
and immediate feedback.

Validation messages shall:

- Identify the affected information.
- Explain the nature of the problem.
- Assist the user in resolving the issue.

Validation should encourage successful completion rather than merely reporting
errors.

---

## 8.10 Contextual Actions

Actions presented within a workspace shall relate directly to the current
activity.

Users should not be presented with unrelated or unavailable actions.

Whenever practical, actions shall appear close to the information they affect,
thereby reducing unnecessary cursor movement and improving workflow
efficiency.

# 9. Initial Workspaces

## 9.1 Overview

Version 1 of the Family Book Web Application provides a set of core
workspaces that support the current capabilities of the Family Book
ecosystem.

These workspaces establish the interaction model upon which future
workspaces will be integrated.

As additional Family Book subsystems become available, new workspaces shall
be introduced without altering the overall application architecture.

---

## 9.2 Home Workspace

The Home Workspace is the initial entry point of the application.

When no project is active, it guides the user toward creating a new project
or opening an existing one.

When a project is active, the Home Workspace provides a high-level overview
of the current project and its progress.

The Home Workspace shall provide immediate access to the most frequently
performed project-level activities.

---

## 9.3 Project Workspace

The Project Workspace provides facilities for managing Family Book projects.

Typical activities include:

- Creating projects.

- Opening existing projects.

- Closing projects.

- Viewing project information.

- Maintaining project metadata.

The Project Workspace establishes and maintains the active project context
used throughout the application.

---

## 9.4 Import Workspace

The Import Workspace supports the import of genealogical information into
the active project.

The workspace provides facilities for:

- Selecting source files.

- Initiating imports.

- Monitoring import progress.

- Reviewing import results.

- Reviewing warnings and detected inconsistencies.

The Import Workspace shall present sufficient information to allow users to
understand the outcome of each import operation.

---

## 9.5 Review Workspace

The Review Workspace enables users to examine the information contained
within the active Family Book project.

Typical activities include:

- Browsing imported persons.

- Browsing imported families.

- Reviewing family relationships.

- Searching project information.

- Examining imported genealogical data.

The Review Workspace is intended to support understanding and verification
of project information rather than project configuration.

---

## 9.6 Future Workspaces

The application architecture anticipates the addition of further workspaces
as new Family Book subsystems are developed.

Examples include:

- Chart Layout Workspace.

- Theme Workspace.

- Publication Workspace.

These workspaces are outside the scope of this specification and shall be
defined by their respective subsystem specifications while remaining
consistent with the principles established in this document.

# 10. Future Evolution

## 10.1 Overview

The Family Book Web Application has been designed as an extensible framework
capable of supporting the continued evolution of the Family Book ecosystem.

This specification establishes the interaction model and application
framework upon which future subsystems will be integrated.

---

## 10.2 Extensibility

Future Family Book subsystems shall integrate into the existing application
through additional workspaces while preserving the principles defined within
this specification.

The introduction of new functionality shall not require fundamental changes
to the application architecture or user interaction model.

---

## 10.3 Consistency

Future workspaces shall remain consistent with the established application
framework.

They shall preserve:

- Application identity.

- Navigation model.

- Workspace philosophy.

- Project-centric operation.

- Visual consistency.

- User interaction principles.

---

## 10.4 Subsystem Specifications

Specialized workspaces shall be specified by their respective subsystem
specifications.

Examples include:

- Chart Layout Specification.

- Theme Management Specification.

- Publication Specification.

Each subsystem specification shall define the detailed behavior, interaction
patterns and visual requirements of its own workspace while remaining
consistent with the principles established by this document.

---

## 10.5 Living Architecture

The Family Book ecosystem is expected to evolve over time.

This specification intentionally defines stable architectural principles
rather than implementation details.

As additional capabilities become available, the application shall evolve by
extending the existing framework rather than replacing it.

The objective is to preserve a coherent user experience throughout the
lifetime of the Family Book project.

