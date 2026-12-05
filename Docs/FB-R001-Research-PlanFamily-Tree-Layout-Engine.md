# FB-R001 — Research Strategy for the Family Tree Layout Engine

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This document defines the research strategy for the Family Tree Layout
Engine.

The objective of this research phase is **not** to find software that
replaces the Layout Engine.

Instead, the objective is to understand existing knowledge, evaluate
applicable techniques, identify useful ideas, and determine which
approaches can contribute to the design of a publication-quality Family
Tree Layout Engine.

Research supports architectural decisions.

Research does not replace architectural design.

---

# 2. Relationship to the FB-7000 Series

The FB-R series supports the FB-7000 series.

Research documents record investigations, experiments, evaluations,
observations, and conclusions.

The FB-7000 series records the architectural decisions that result from
that research.

Research informs architecture.

Architecture governs implementation.

---

# 3. Research Philosophy

The Family Book project does not seek to reinvent mature solutions to
well-understood problems.

Neither does it seek to adopt existing software without critical
evaluation.

Every significant technical decision shall be supported by:

- literature review;
- evaluation of existing software;
- evaluation of algorithms;
- prototype experimentation where appropriate;
- documented conclusions.

---

# 4. Research Objectives

The research phase seeks to answer the following questions.

## Genealogy

How do existing genealogy systems represent and organize family
relationships?

---

## Layout

How do existing systems compute family tree layouts?

---

## Algorithms

Which graph and tree layout algorithms are applicable to genealogy?

---

## Routing

How are relationship lines generated and optimized?

---

## Scalability

How do existing systems handle very large family trees?

---

## Publication

How do existing systems support publication-quality output?

---

## Extensibility

Which ideas can be incorporated into the Family Book project while
remaining consistent with its architecture?

---

# 5. Research Principles

The following principles shall guide all research.

---

## Principle 1

Understand before designing.

---

## Principle 2

Evaluate before adopting.

---

## Principle 3

Experiment before committing.

---

## Principle 4

Prefer evidence over assumptions.

---

## Principle 5

Adopt ideas rather than implementations whenever appropriate.

---

## Principle 6

Research shall remain implementation independent.

---

# 6. Research Scope

The research phase includes:

- genealogy software;
- genealogy visualization;
- graph drawing;
- tree drawing;
- routing algorithms;
- computational geometry;
- graph libraries;
- layout engines;
- academic publications;
- open-source software.

The following subjects are outside the scope of this phase:

- rendering engines;
- PDF libraries;
- database implementation;
- user interface design;
- programming language selection.

---

# 7. Research Categories

Research activities are organized into the following categories.

---

## Category A

Existing genealogy software.

Examples include desktop, web, and commercial genealogy systems.

Objective:

Understand how current systems organize and present genealogical
information.

---

## Category B

Academic research.

Objective:

Review published work related to genealogy visualization, graph drawing,
tree layout, and computational geometry.

---

## Category C

Graph and tree layout algorithms.

Objective:

Evaluate the applicability of existing algorithms to publication-quality
genealogy.

---

## Category D

Open-source libraries.

Objective:

Determine whether mature libraries exist that solve well-defined
technical problems without compromising the Family Book architecture.

---

## Category E

Prototype experiments.

Objective:

Validate assumptions through small, controlled experiments before
architectural decisions are made.

---

# 8. Evaluation Criteria

Every algorithm, library, or software package shall be evaluated using
consistent criteria.

Examples include:

- suitability for genealogy;
- support for multiple parents;
- support for multiple spouses;
- readability;
- scalability;
- determinism;
- publication suitability;
- implementation complexity;
- extensibility;
- licensing;
- long-term maintainability.

Additional criteria may be introduced as required.

---

# 9. Expected Deliverables

The research phase will produce a series of focused research reports.

Examples include:

- FB-R002 — Existing Genealogy Software
- FB-R003 — Genealogy Visualization Techniques
- FB-R004 — Tree and Graph Layout Algorithms
- FB-R005 — Routing Techniques
- FB-R006 — Graph Libraries
- FB-R007 — Prototype Experiments

The numbering may evolve as research progresses.

---

# 10. Expected Outcomes

At the completion of the research phase the project should possess:

- a comprehensive understanding of existing genealogy layout systems;
- knowledge of applicable academic work;
- a clear understanding of available algorithms;
- documented evaluations of candidate libraries;
- prototype results where appropriate;
- sufficient evidence to support the architectural decisions made in the
  FB-7000 series.

---

# 11. Success Criteria

The research phase shall be considered successful when:

- major architectural decisions are supported by evidence;
- assumptions have been validated or rejected;
- applicable existing knowledge has been identified;
- opportunities for reuse have been evaluated;
- the project can proceed to FB-7010 with confidence.

---

# 12. Initial Research Roadmap

The following research sequence is recommended.

1. Existing genealogy software.
2. Genealogy visualization techniques.
3. Classical tree layout algorithms.
4. General graph layout algorithms.
5. Genealogy-specific layout techniques.
6. Routing strategies.
7. Candidate open-source libraries.
8. Prototype experiments.
9. Consolidation of findings.

The sequence may be refined as research progresses.

---

# 13. Initial Observations

Recent academic work confirms that genealogy visualization differs
fundamentally from classical tree drawing because genealogies routinely
contain multiple roots, two-parent relationships, pedigree loops,
multiple marriages, and other structures that violate the assumptions of
traditional tree-layout algorithms. Current research explores adaptations
of layered graph layouts, clustering techniques, and genealogy-specific
approaches rather than relying on a single general-purpose algorithm. :contentReference[oaicite:0]{index=0}

Commercial and research systems also commonly model families as explicit
entities connecting parents and children, rather than representing
parent-child relationships as simple tree edges. This reinforces the
architectural direction already established by the Family Book schema and
supports further investigation during subsequent research documents. :contentReference[oaicite:1]{index=1}

---

# 14. Conclusion

The purpose of the research phase is to acquire knowledge rather than to
select an implementation.

The Family Book Layout Engine will be designed using evidence gathered
through systematic investigation, experimentation, and evaluation.

Only after the research phase has produced sufficient understanding
shall the project proceed to the architectural design defined by the
FB-7000 series.