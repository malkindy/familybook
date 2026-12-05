# Stage 02 --- Project Component Engineering Workbook

**Status:** Planned

**Stage:** 2 of 7

**Subsystem:** Database Subsystem

**Component:** Project Component

------------------------------------------------------------------------

# Part I --- Engineering Design

## 1. Purpose

### 1.1 Objective

-   Purpose of the workbook
-   Engineering objectives
-   Relationship between architecture and implementation

### 1.2 Scope

-   Scope of Stage 02
-   Exclusions

### 1.3 Relationship to Approved Design

-   FB-1200
-   FB-1300
-   FB-1400
-   Database Subsystem Implementation Plan

### 1.4 Engineering Philosophy

-   Implementation realizes architecture.
-   No new architectural concepts.
-   Full traceability to approved design.
-   Engineering discipline.

------------------------------------------------------------------------

## 2. Architectural Context

### 2.1 Purpose

### 2.2 Architectural Position

### 2.3 Component Responsibilities

-   Create Project
-   Open Project
-   Validate Project
-   Close Project

### 2.4 Component Boundaries

### 2.5 Component Dependencies

### 2.6 Architectural Constraints

### 2.7 Summary

------------------------------------------------------------------------

## 3. Component Analysis

### 3.1 Purpose

### 3.2 Component Mission

### 3.3 Component State

### 3.4 Information Ownership

### 3.5 Published Services

### 3.6 Consumed Services

### 3.7 Operational Lifetime

### 3.8 Engineering Constraints

### 3.9 Summary

------------------------------------------------------------------------

## 4. Component Behaviour

### 4.1 Purpose

### 4.2 Workflow Overview

  Workflow           Purpose
  ------------------ --------------------------------------
  Create Project     Create a new Family Book project
  Open Project       Open an existing Family Book project
  Validate Project   Verify that a project is valid
  Close Project      Close the currently open project

### 4.3 Workflow Structure

Each workflow contains: - Purpose - Trigger - Preconditions - Workflow -
Failure Handling - Postconditions

### 4.4 Create Project Workflow

### 4.5 Open Project Workflow

### 4.6 Validate Project Workflow

### 4.7 Close Project Workflow

### 4.8 Summary

------------------------------------------------------------------------

## 5. Component Collaboration

### 5.1 Purpose

### 5.2 Collaboration Principles

### 5.3 Collaborating Components

-   Persistence Component
-   Operations Component
-   Stewardship Component

### 5.4 Collaboration by Workflow

-   Create Project
-   Open Project
-   Validate Project
-   Close Project

### 5.5 Collaboration Boundaries

### 5.6 Summary

------------------------------------------------------------------------

## 6. Implementation Design

### 6.1 Purpose

### 6.2 Design Principles

### 6.3 Software Realization

### 6.4 Public Interface

### 6.5 Internal State

### 6.6 Collaboration

### 6.7 Repository Allocation

### 6.8 Design Verification

### 6.9 Summary

------------------------------------------------------------------------

## 7. Implementation Process

### 7.1 Purpose

Defines the engineering process used throughout Stage 02.

### 7.2 Implementation Principles

-   Follow the approved engineering design.
-   Preserve the approved architecture.
-   Implement incrementally.
-   Verify continuously.
-   Record engineering decisions.
-   Commit completed work.

### 7.3 Engineering Cycle

1.  Select the next implementation objective.
2.  Identify the minimum software artifact required.
3.  Verify architectural consistency.
4.  Implement.
5.  Verify.
6.  Record repository changes.
7.  Record engineering decisions.
8.  Commit.

### 7.4 Repository Growth

Only introduce repository artifacts that are immediately justified.

### 7.5 Engineering Decisions

Engineering decisions may refine implementation but shall never modify
the approved architecture.

### 7.6 Implementation Readiness Review

Verify: - Architectural understanding is complete. - Behaviour is
understood. - Collaboration is understood. - Implementation design is
approved. - The implementation process is agreed.

------------------------------------------------------------------------

# IMPLEMENTATION BEGINS

------------------------------------------------------------------------

# Part II --- Engineering Execution

## 8. Repository Changes

### 8.1 Purpose

Permanent record of repository growth.

### 8.2 Change Recording Rules

### 8.3 Repository Change Log

  ------------------------------------------------------------------------------
  Date   Artifact   Purpose   Architectural            Implementation
                              Justification            Justification
  ------ ---------- --------- ------------------------ -------------------------
                                                       

  ------------------------------------------------------------------------------

### 8.4 Review

------------------------------------------------------------------------

## 9. Engineering Journal

### 9.1 Purpose

Permanent engineering diary.

### 9.2 Engineering Decisions

### 9.3 Issues Encountered

### 9.4 Alternatives Considered

### 9.5 Lessons Learned

------------------------------------------------------------------------

## 10. Verification

### 10.1 Purpose

### 10.2 Functional Verification

-   Create Project
-   Open Project
-   Validate Project
-   Close Project

### 10.3 Boundary Verification

### 10.4 Error Handling Verification

### 10.5 Unit Tests

### 10.6 Verification Summary

------------------------------------------------------------------------

## 11. Completion Review

### 11.1 Completion Criteria

### 11.2 Architectural Compliance Review

### 11.3 Repository Review

### 11.4 Verification Review

### 11.5 Stage Acceptance

### 11.6 Authorization for Stage 03
