# FB-R002 — Computational Models for Genealogical Publication

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

The purpose of this research is to investigate the computational models
used to transform genealogical information into publication-quality
family tree charts.

Unlike traditional research into graph-layout algorithms, this document
focuses on the sequence of internal representations that exist between a
normalized genealogical database and the final rendered publication.

The objective is to identify architectural patterns rather than
individual algorithms.

---

# 2. Research Hypothesis

The production of publication-quality family trees is not performed by a
single layout algorithm.

Instead, it is achieved through a sequence of computational
transformations.

Each transformation solves one well-defined problem and produces a new
representation that becomes the input to the next stage.

The objective of this research is to discover those intermediate
representations and determine whether common architectural patterns exist
across genealogy systems.

---

# 3. Primary Research Question

What sequence of computational models most effectively transforms a
normalized genealogical database into a publication-ready family tree?

---

# 4. Secondary Research Questions

The research will investigate the following questions.

## Computational Models

What intermediate representations exist?

---

## Charts

What is a chart?

Is it:

- a graph?
- a tree?
- a forest?
- another structure entirely?

---

## Families

How are families represented internally?

---

## Multiple Marriages

How are multiple spouses represented?

---

## Cross References

How are repeated individuals represented?

---

## Pagination

At what stage are pages introduced?

---

## Geometry

At what stage are coordinates introduced?

---

## Routing

At what stage are connectors generated?

---

## Rendering

What information is ultimately handed to the renderer?

---

# 5. Research Sources

The following sources will be investigated.

- commercial genealogy software;
- open-source genealogy software;
- academic papers;
- graph drawing research;
- genealogy visualization research;
- conference proceedings;
- implementation case studies.

The objective is to identify architectural patterns rather than
implementation details.

---

# 6. Expected Outcome

The research is expected to identify one or more computational pipelines
that transform genealogical information into publication-ready charts.

These findings will directly influence the architecture defined in
FB-7010.

# FB-R002 — Computational Models for Genealogical Publication

**Status:** Draft

**Version:** 1.0

---

# 2. Initial Research Findings

## Research Question

What computational models exist between a normalized genealogical model
and a publication-ready family tree?

---

# Observation 1

Genealogy visualization is **not** equivalent to classical tree drawing.

Unlike ordinary rooted trees, genealogies routinely contain:

- two-parent relationships;
- multiple marriages;
- remarriages;
- pedigree collapse;
- cousin marriages;
- disconnected branches;
- missing information;
- multiple roots.

These characteristics violate the assumptions of many traditional tree
layout algorithms. Modern research therefore treats genealogy as a
specialized graph-visualization problem rather than a conventional tree
drawing problem. :contentReference[oaicite:0]{index=0}

---

# Observation 2

Research consistently distinguishes between the genealogical data model
and its visual representation.

The visualization is produced through one or more intermediate
computational representations rather than being drawn directly from the
underlying genealogical data. :contentReference[oaicite:1]{index=1}

---

# Observation 3

Existing genealogy systems employ a variety of visualization models.

Examples include:

- layered graphs;
- H-tree layouts;
- force-directed layouts;
- Sugiyama-based layouts;
- radial layouts;
- clustered layouts;
- recursive subdivision layouts.

No single visualization technique dominates the field. Instead,
different approaches emphasize different objectives such as readability,
space efficiency, scalability, or interactive exploration. :contentReference[oaicite:2]{index=2}

---

# Observation 4

Most published work focuses on **interactive visualization** rather than
publication-quality static layouts.

Typical objectives include:

- navigation;
- exploration;
- filtering;
- zooming;
- interaction.

Publication-quality chart generation is addressed far less frequently in
the available literature. :contentReference[oaicite:3]{index=3}

---

# Observation 5

Several systems explicitly introduce **family objects** as intermediate
entities connecting parents and children rather than modelling genealogy
solely through person-to-person relationships. :contentReference[oaicite:4]{index=4}

This observation aligns with the Family Book data model, where families
already exist as first-class entities.

---

# Preliminary Analysis

The current literature suggests that genealogy publication is not solved
by selecting a single graph-layout algorithm.

Instead, existing systems combine multiple computational techniques to
address different aspects of the problem.

Typical concerns include:

- graph construction;
- family grouping;
- generation ordering;
- coordinate assignment;
- routing;
- interaction;
- scalability.

This supports the hypothesis established in FB-R001 that publication is
best understood as a sequence of computational transformations rather
than a single layout operation.

---

# Emerging Hypothesis

The Family Tree Layout Engine should not be designed around a single
layout algorithm.

Instead, it should be investigated as a computational pipeline composed
of multiple transformation stages, each responsible for solving one
well-defined problem.

Determining those stages becomes the primary objective of the remaining
research.

