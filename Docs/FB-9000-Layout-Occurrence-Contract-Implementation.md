# FB-9000 — Layout Occurrence Contract Implementation

**Status:** Draft

**Branch:** `fb-9000-layout-occurrence-contract`

**Purpose:** Controlled implementation of the Layout-to-Publisher
published Person occurrence contract required by the Publisher Subsystem.

---

# 1. Objective

The purpose of this implementation is to extend the Layout Subsystem
output so that Publisher can identify every published Person occurrence
without parsing Layout HTML and without understanding Layout geometry.

The enhancement shall provide:

- a stable Person identity;
- a unique published occurrence destination;
- matching destination identity in the generated HTML; and
- structured occurrence information in the Layout result.

The enhancement shall not change Layout geometry, family ordering,
routing, chart allocation, RTL behaviour, or pagination responsibility.

---

# 2. Architectural Rule

The implementation shall preserve the following ownership:

    Layout
        identifies published Person occurrences
        and provides stable destinations.

    Publisher
        uses those destinations for Index,
        navigation, and publication references.

    Renderer
        resolves those destinations to physical
        publication pages during rendering.

Layout shall not calculate final publication page numbers.

---

# 3. Published Person Occurrence

A published Person occurrence is defined as:

    one Person
        participating in
    one emitted Family Unit
        in
    one Family role.

The internal published occurrence identity is:

    (person_id, family_id, role)

Example:

    person_id = P-001385
    family_id = F-000784
    role      = FATHER

This identity is different from structural traversal occurrences used
internally by the Layout engine.

---

# 4. Uniqueness Rule

The current Layout architecture emits each Family once in the final
Family Stream.

Within an emitted Family Unit:

- the father is placed once;
- the mother is placed once; and
- each child is placed once.

Therefore:

    (person_id, family_id, role)

uniquely identifies one final published Person Box occurrence.

The following shall not participate in occurrence identity:

- generation number;
- coordinates;
- row position;
- chunk position;
- HTML rendering order;
- renderer page number.

---

# 5. Destination Identity

Layout shall derive a deterministic destination identifier from the
published occurrence identity.

Conceptually:

    person-P-001385-family-F-000784-father

The exact encoding shall remain owned by Layout.

Publisher shall treat the destination identifier as opaque.

The destination must be:

- unique within the Layout result;
- deterministic;
- independent of geometry;
- independent of physical pagination;
- independent of incidental rendering order; and
- valid for use as an HTML element identifier.

---

# 6. Publisher-Facing Occurrence Contract

Layout shall expose structured published occurrence information.

The minimal Publisher-facing contract is:

    PublishedPersonOccurrence

        person_id
        destination_id

Conceptually:

    person_id:
        P-001385

    destination_id:
        person-P-001385-family-F-000784-father

Publisher does not require:

- family_id;
- role;
- generation;
- coordinates;
- chunk identity;
- row identity;
- Layout geometry.

Layout may retain richer internal information if required for
construction.

---

# 7. HTML Contract

The Layout HTML currently exposes semantic Person identity using:

    data-person-id="P-001385"

This shall remain unchanged.

The enhancement shall add a unique occurrence destination.

Conceptually:

    <div
        id="person-P-001385-family-F-000784-father"
        data-person-id="P-001385"
        class="person-box ..."
    >

The two attributes have different purposes:

    data-person-id

        identifies the underlying Person.

    id

        identifies the specific published occurrence.

For every structured PublishedPersonOccurrence returned by Layout,
`destination_id` shall identify exactly one matching Person Box in the
generated HTML.

---

# 8. Current Pipeline

The current relevant Layout pipeline is:

    GenerationTraversal
        ↓
    GenerationIndex
        ↓
    FamilyStreamBuilder
        ↓
    FamilyStream
        ↓
    FamilyGeometryAnalyzer
        ↓
    PublicationPlacer
        ↓
    FamilyUnitPlacement
        ↓
    PersonBoxPlacement
        ↓
    HTML Presenter / Renderer
        ↓
    HtmlPublication

Structural Person occurrences already exist earlier in the pipeline,
but structural occurrence identity is no longer available by the time
PersonBoxPlacement is rendered.

FamilyUnitPlacer is the point where Layout knows:

- Person;
- emitted Family;
- Family role; and
- physical Person Box placement.

Therefore published occurrence identity shall be established in or near
this stage.

---

# 9. Implementation Constraints

The implementation shall NOT modify:

- GenerationTraversal;
- GenerationIndex traversal behaviour;
- Family Stream ordering;
- FamilyStreamBuilder emission rules;
- Family geometry calculation;
- Family Unit geometry;
- Person Box coordinates;
- spouse placement;
- child ordering;
- RTL placement;
- chart chunk allocation;
- chart packing;
- relationship routing;
- publication pagination.

This work is an output-contract enhancement only.

---

# 10. Planned Implementation Sequence

Implementation shall proceed in the following controlled sequence.

## Step 1 — Baseline Verification

Before modifying Layout code:

1. confirm the working tree is clean;
2. identify the existing verification programs relevant to:
   - FamilyUnitPlacer;
   - PersonBoxPlacement;
   - Layout HTML generation;
   - complete Layout publication generation;
3. run the selected baseline verification;
4. record representative baseline output.

No implementation shall begin until the baseline is known.

---

## Step 2 — Inspect PersonBoxPlacement

Inspect:

    src/familybook/layout/geometry/person_box_placement.py

Determine the minimum internal state required to carry published
occurrence information forward.

No geometry fields shall be changed.

---

## Step 3 — Inspect FamilyUnitPlacer

Inspect:

    src/familybook/layout/geometry/family_unit_placer.py

Identify exactly where husband, wife, and child PersonBoxPlacement
instances are created.

Confirm how the following are available at each construction point:

    person_id
    family_id
    role

Do not change placement calculations during this step.

---

## Step 4 — Define Destination Construction

Define one Layout-owned method or helper for deterministic destination
construction.

Input:

    person_id
    family_id
    role

Output:

    destination_id

The implementation shall not duplicate destination construction logic
across husband, wife, and child placement paths.

The encoding shall be deterministic and suitable for HTML identifiers.

---

## Step 5 — Carry Occurrence Information

Extend the minimum Layout placement/runtime model required to carry:

    family identity
    role
    destination identity

from FamilyUnitPlacer to the HTML presentation stage.

Existing geometry values must remain unchanged.

---

## Step 6 — Define PublishedPersonOccurrence

Introduce the minimal Publisher-facing runtime occurrence result:

    PublishedPersonOccurrence

with:

    person_id
    destination_id

This object shall contain no pagination or geometry information.

---

## Step 7 — Extend Layout Result Contract

Extend the current Layout result, such as `HtmlPublication`, to provide:

    html
    existing metadata
    person_occurrences

Existing result fields and behaviours shall remain backward-compatible
where practical.

No persistent storage shall be introduced.

---

## Step 8 — Emit Matching HTML Destination

Update the Layout HTML presentation so each published Person Box emits:

    id="<destination_id>"

while preserving:

    data-person-id="<person_id>"

No CSS, dimensions, coordinates, placement, or visual behaviour shall be
changed as part of this work.

---

## Step 9 — Occurrence Contract Verification

Add focused verification proving all of the following:

1. every published Person Box has one destination identifier;
2. every destination identifier is unique;
3. every PublishedPersonOccurrence points to exactly one HTML element;
4. the HTML element referenced by the occurrence has the matching
   `data-person-id`;
5. repeated Persons produce multiple distinct destinations;
6. no Layout occurrence contains a page number;
7. destination identifiers do not depend upon coordinates;
8. destination identifiers do not depend upon incidental render order.

---

## Step 10 — Regression Verification

Re-run existing Layout verification.

Confirm that the following remain unchanged:

- Family Stream order;
- Family count;
- Person Box coordinates;
- Family Unit dimensions;
- child order;
- RTL placement;
- chart chunk allocation;
- routing;
- generated Layout structure.

Any geometry or ordering regression shall block completion of this work.

---

## Step 11 — Layout Result Inspection

Generate a representative real Layout result and inspect:

    HTML
    person_occurrences

Confirm a relationship equivalent to:

    PublishedPersonOccurrence(
        person_id="P-001385",
        destination_id="..."
    )

corresponds to exactly one HTML element:

    id="..."
    data-person-id="P-001385"

Also confirm that one Person appearing multiple times results in one
structured occurrence per published appearance.

---

## Step 12 — Completion Criteria

The Layout occurrence contract is complete only when:

- structured occurrence information is returned;
- matching HTML destinations are generated;
- destinations are unique;
- repeated Persons are represented correctly;
- no pagination responsibility has entered Layout;
- all focused verification passes;
- all relevant existing Layout verification passes;
- the working tree contains only expected changes.

---

# 11. Expected Files

The implementation is expected to involve only a small number of Layout
files.

Likely files include:

    src/familybook/layout/geometry/person_box_placement.py

    src/familybook/layout/geometry/family_unit_placer.py

    Layout HTML presentation file(s)

    HtmlPublication / Layout result model

    new PublishedPersonOccurrence model

    focused verification program

The exact file list shall be determined from inspection.

Files shall not be modified merely because they appear in this expected
list.

---

# 12. Implementation Method

Implementation shall proceed one file at a time.

For each file:

1. inspect the current implementation;
2. identify the exact required change;
3. explain why the change is necessary;
4. modify only that responsibility;
5. inspect or verify the result;
6. proceed only after the change is understood.

Large cross-file edits shall be avoided.

---

# 13. Branch Strategy

This work shall be performed only on:

    fb-9000-layout-occurrence-contract

The parent branch:

    fb-8000-publication

shall remain the Publisher development baseline.

The occurrence-contract branch shall not be merged until:

- implementation is complete;
- focused verification passes;
- Layout regression verification passes; and
- the change is reviewed against FB-9000 Publisher architecture.

---

# 14. Non-Goals

This implementation shall not:

- begin Publisher implementation;
- generate the Individual Index;
- generate page numbers;
- implement Prince integration;
- implement target-counter CSS;
- change Theme behaviour;
- change the database schema;
- persist occurrence information;
- redesign the Layout runtime Publication Graph;
- redesign the Family Stream;
- improve unrelated Layout code.

Any such work belongs to a later controlled implementation activity.

---

# 15. Completion Principle

The implementation shall preserve the architectural rule:

    Layout identifies the occurrence.

    Publisher uses the occurrence.

    Renderer determines the physical page.

The Publisher shall be able to construct publication navigation and the
Individual Index without understanding Layout geometry and without
parsing Layout HTML to discover Person semantics.