# FB-7300 — Relationship Routing

**Status:** Implementation Ready
**Branch:** `fb-7300-relationship-routing`
**Baseline:** `main` at the completed Family placement and Person Box implementation
**Subsystem:** Family Tree Layout
**Primary concern:** Orthogonal relationship routing

---

# 1. Purpose

## 1.1 Objective

FB-7300 implements relationship-line routing for Family Book
family-tree charts.

The routing subsystem consumes the already calculated physical
placement of:

- Person Boxes;
- Family Units;
- Family rows;
- Chart Chunks;
- Branches;
- the complete Publication.

It calculates the physical paths required to represent
genealogical relationships without changing those placements.

The first implementation uses deterministic orthogonal routing.

A general-purpose obstacle-avoiding orthogonal routing algorithm
is explicitly deferred unless real publication layouts demonstrate
that deterministic routing is insufficient.

---

# 2. Fundamental Architectural Rule

> Routing consumes placement. Routing does not decide placement.

The following properties are therefore authoritative inputs to
routing:

- Person Box coordinates;
- Family Unit coordinates;
- Family row coordinates;
- Chart Chunk coordinates;
- FamilyStream order;
- child order;
- page / Chart Area geometry;
- Theme routing properties.

Relationship routing must not:

- move Person Boxes;
- reorder children;
- reorder Families;
- reallocate Family rows;
- repack Chart Chunks;
- change Branch order;
- change Publication Family order.

If routing exposes a genuine placement defect, that defect shall
be treated explicitly as a geometry issue rather than silently
corrected inside the router.

---

# 3. Starting Implementation Baseline

FB-7300 begins from a completed and verified physical-placement
pipeline.

The current real `historical development project` Publication contains:

- 902 Families;
- 2 genealogical Branches;
- 897 Families in Branch 1;
- 5 Families in Branch 2;
- 395 Chart Chunks;
- 902 unique physical Family placements;
- 902 rendered Family Units;
- 0 missing Families;
- 0 duplicate Families.

The complete HTML publication has already been rendered through
Prince for visual inspection.

The following placement refinements are also already implemented:

- RTL Family placement;
- RTL child placement;
- top-to-bottom physical Family rows;
- single-Family rows centred horizontally;
- multi-row child Families reserve a 5 mm routing corridor on
  the left;
- maximum child-row capacity remains 5 under the current Theme.

---

# 4. Existing Layout Pipeline

The routing subsystem begins after physical placement.

Current pipeline:

```text
Database
    ↓
Publication Builder
    ↓
Publication Graph
    ↓
Branch Analysis
    ↓
Root Family Selection
    ↓
Generation Traversal
    ↓
FamilyStream
    ↓
Family Geometry Analysis
    ↓
Family Row Allocation
    ↓
Chart Chunk Planning
    ↓
Family Unit Placement
    ↓
Family Row Placement# 5. Existing Implementation Objects

FB-7300 must integrate with the existing objects rather than
introducing parallel placement models.

## 5.1 Publication Model

File:

```text
src/familybook/layout/publication/model.py
```

Relevant objects:

```text
Publication
Person
Family
```

Important relationship information already available includes:

```text
Family
    father
    mother
    children

Person
    parent_family
    spouse_families
```

The router must use the Publication relationships as relationship
authority.

---

## 5.2 Person Box Physical Placement

File:

```text
src/familybook/layout/geometry/person_box_placement.py
```

Object:

```text
PersonBoxPlacement
```

This supplies the physical Person Box geometry used to calculate
routing anchors.

Typical information includes:

```text
person
x
y
width
height
```

Routing shall derive connection points from this geometry.

---

## 5.3 Family Unit Physical Placement

Files:

```text
src/familybook/layout/geometry/family_unit_placement.py
src/familybook/layout/geometry/family_unit_placer.py
```

Object:

```text
FamilyUnitPlacement
```

This is the primary starting object for Family-internal routing.

It already contains physical placements for:

```text
husband
wife
children
```

together with the Family Unit:

```text
x
y
width
height
```

FB-7300-M02 through M05 will principally operate against this
object.

---

## 5.4 Family Row Placement

Files:

```text
src/familybook/layout/geometry/family_row_placement.py
src/familybook/layout/geometry/family_row_placer.py
```

Object:

```text
FamilyRowPlacement
```

This provides ordered physical Family placements within one
horizontal Family row.

Important existing rule:

- multiple-Family rows are RTL/right-aligned;
- single-Family rows are horizontally centred.

Routing must not alter either rule.

---

## 5.5 Chart Chunk Placement

Files:

```text
src/familybook/layout/geometry/chart_chunk_placement.py
src/familybook/layout/geometry/chart_chunk_placer.py
```

Object:

```text
ChartChunkPlacement
```

This groups physical Family-row placements belonging to one
Chart Chunk.

Chart Chunk routing integration occurs after Family routing has
been proven independently.

---

## 5.6 Branch Placement

Files:

```text
src/familybook/layout/geometry/branch_placement.py
src/familybook/layout/geometry/branch_placer.py
```

Object:

```text
BranchPlacement
```

A `BranchPlacement` contains the complete ordered sequence of
placed Chart Chunks belonging to one Branch.

Routing must preserve this order exactly.

---

## 5.7 Publication Placement

Files:

```text
src/familybook/layout/geometry/publication_placement.py
src/familybook/layout/geometry/publication_placer.py
```

Object:

```text
PublicationPlacement
```

This is the current terminal geometry object.

For the real Publication it contains:

```text
2 BranchPlacements
395 ChartChunkPlacements
902 unique Family placements
```

Publication-level routing will consume this object.

---

# 6. Existing Geometry Inputs Relevant to Routing

## 6.1 Person Box Geometry

Current Theme baseline:

```text
Person Box Width  = 40 mm
Person Box Height = 25 mm
```

---

## 6.2 Existing Layout Gaps

Current Theme baseline includes:

```text
CHART.SIBLING_GAP
CHART.SPOUSE_GAP
CHART.GENERATION_GAP
CHART.CHILD_ROW_GAP
CHART.FAMILY_GAP
```

These values have already influenced placement and therefore
form part of the routing environment.

---

## 6.3 Child-Row Routing Corridor

A new Theme property is already implemented:

```text
CHART.CHILD_ROW_ROUTING_CORRIDOR
```

Current value:

```text
5 mm
```

Purpose:

> Reserve a clear vertical corridor on the left side of
> multi-row child layouts for continuation of the
> parent-child relationship route.

For Families requiring multiple child rows:

```text
Family required width
=
widest child row width
+
child-row routing corridor
```

The physical child rows occupy the right side of the Family Unit,
leaving the full corridor free on the left.

Current verified example:

```text
F-000003

children              = 10
child row capacity    = 5
child rows            = 2
child row width       = 232 mm
routing corridor      = 5 mm
Family required width = 237 mm
```

---

# 7. Routing Topology

## 7.1 Routing Style

FB-7300 uses orthogonal routing.

Relationship paths therefore consist only of:

```text
horizontal segments
vertical segments
```

Diagonal routing is not used.

---

## 7.2 Initial Routing Strategy

The initial router is deterministic and rule based.

It does not search for arbitrary paths.

This is possible because Family Book placement deliberately
creates predictable routing geometry.

The router therefore calculates known paths from known placement
anchors.

---

# 8. Spouse Routing

The first relationship route shall be the spouse relationship.

Conceptually:

```text
Husband ───────── Wife
```

The router shall derive endpoints from the physical spouse
Person Boxes.

The exact connection anchors shall be deterministic and based
only on `PersonBoxPlacement`.

No Family geometry shall be changed.

---

# 9. Single-Row Parent/Child Routing

For Families whose children occupy one physical child row, the
relationship structure shall be orthogonal.

Conceptually:

```text
        Husband ───── Wife
               │
               │
       ────────┼────────
       │       │       │
     Child1  Child2  Child3
```

The route consists of:

1. parent/spouse junction;
2. vertical parent-child trunk;
3. horizontal child relationship line;
4. vertical child drops.

The first implementation should calculate these as explicit
orthogonal segments.

---

# 10. Multi-Row Parent/Child Routing

Multi-row child routing shall use the reserved left-side corridor.

Conceptually in RTL physical layout:

```text
Right                                             Left

        Husband ───── Wife
               │
       ────────┼────────────────────┐
       │       │       │            │
     Child1  Child2  Child3         │
                                    │
                                    │
       ─────────────────────────────┤
       │       │       │            │
     Child4  Child5  Child6         │
                                    │
                                    │
       ─────────────────────────────┤
       │       │
     Child7  Child8
```

Rules:

- every physical child row receives its own horizontal
  relationship line;
- the horizontal line extends left into the routing corridor;
- all row lines connect to one common vertical continuation
  line;
- the continuation line runs through the reserved 5 mm
  corridor;
- no Person Box may occupy the corridor;
- child order remains authoritative and unchanged.

---

# 11. Deterministic Routing Versus General Routing Algorithms

FB-7300 deliberately does not begin with a general-purpose
orthogonal pathfinding algorithm.

For Family-internal routing, topology is already constrained by
the placement rules.

Therefore M02-M05 use deterministic calculations.

Examples:

```text
spouse midpoint
    ↓
parent junction
    ↓
vertical trunk
    ↓
child-row line
    ↓
child drops
```

and:

```text
child-row line
    ↓
left routing corridor
    ↓
vertical continuation
    ↓
next child-row line
```

This is still orthogonal routing, but it does not require
route search.

---

# 12. Future General Orthogonal Routing

If later publication inspection demonstrates that relationship
paths must navigate arbitrary obstacles, then a dedicated
routing-algorithm investigation shall be started separately.

Possible future approaches may include:

- orthogonal visibility graphs;
- grid / maze routing;
- A* pathfinding;
- channel routing;
- specialised orthogonal graph-edge routing.

A future general router might optimise a cost function involving:

```text
path length
number of bends
line crossings
Person Box clearance
existing-route clearance
reserved-area violations
```

This is explicitly outside the initial FB-7300 implementation.

If required, it should become a separate research/design
deliverable rather than being introduced implicitly into the
Family router.

---

# 13. Theme Integration

Existing Theme properties already define relationship-line
presentation.

Relevant property families include:

```text
RELATIONSHIP_LINES.PARENT_CHILD.*
RELATIONSHIP_LINES.SPOUSE.*
```

including properties such as:

```text
WIDTH
STYLE
COLOR
```

FB-7300 shall consume these Theme properties when relationship
routes are rendered.

Routing geometry itself must remain independent of CSS.

---

# 14. HTML / CSS Presentation

Existing files:

```text
src/familybook/layout/presentation/html_publication.py

src/familybook/layout/presentation/
    html_publication_renderer.py
```

Current renderer already consumes:

```text
PublicationPlacement
```

and renders:

```text
Chart Chunks
Family Units
Person Boxes
Person Box content
```

FB-7300 shall extend this renderer to consume routed relationship
geometry.

The presentation pipeline becomes:

```text
PublicationPlacement
        +
PublicationRouting
        +
Theme presentation properties
        ↓
HTML Publication Renderer
        ↓
Theme-derived CSS
        ↓
Prince
```

The HTML renderer shall not calculate relationship paths.

It shall only render routing results supplied by the routing
subsystem.

---

# 15. Person Box Presentation

Existing files:

```text
src/familybook/layout/presentation/person_box_content.py

src/familybook/layout/presentation/
    person_box_content_formatter.py
```

These components shall remain responsible for Person Box textual
content.

Routing shall not modify:

- Publication number formatting;
- Person name formatting;
- life information formatting;
- Person Box geometry.

---

# 16. FB-7300 Milestones

## M01 — Routing Geometry Model

Define immutable routing primitives.

Expected concepts include:

```text
RoutingPoint
OrthogonalSegment
RelationshipPath
FamilyRouting
```

Responsibilities:

- represent routing geometry;
- distinguish horizontal and vertical segments;
- identify relationship type;
- retain Family identity;
- remain independent of HTML/CSS.

No placement or rendering logic shall exist in these objects.

---

## M02 — Spouse Relationship Routing

Implement deterministic spouse routing.

Input:

```text
FamilyUnitPlacement
```

Output:

```text
spouse RelationshipPath
```

Acceptance:

- correct Family;
- correct spouse anchors;
- orthogonal geometry;
- no Person Box movement;
- real-family verification.

---

## M03 — Single-Row Parent/Child Routing

Implement:

- parent junction;
- parent-child vertical trunk;
- horizontal child relationship line;
- child drops.

Input:

```text
FamilyUnitPlacement
```

for a Family requiring exactly one child row.

Acceptance:

- every child connected;
- authoritative child order preserved;
- no Person Box intersections;
- deterministic output.

---

## M04 — Multi-Row Parent/Child Routing

Implement routing using:

```text
CHART.CHILD_ROW_ROUTING_CORRIDOR
```

Requirements:

- horizontal line for every child row;
- extension into left corridor;
- common vertical continuation line;
- routing to second and third rows;
- no Person Box occupancy of corridor.

Acceptance shall include real multi-row Families.

---

## M05 — Complete Family Routing

Combine spouse and parent-child routing into one immutable
Family routing result.

Conceptually:

```text
FamilyUnitPlacement
        ↓
FamilyRouter
        ↓
FamilyRouting
    ├── spouse route
    └── parent-child routes
```

Every routed Family must retain the exact original physical
Family placement.

---

## M06 — Theme-Driven Relationship Presentation

Integrate Theme presentation properties.

Relationship routes shall use Theme-defined:

```text
color
width
style
```

This milestone shall also begin replacing remaining hard-coded
chart CSS with resolved Theme values where the property already
exists.

The goal is for the chart to begin representing the real Theme
rather than remaining a debug-only visualisation.

Routing calculations shall remain independent of CSS.

---

## M07 — Chart Chunk / Branch / Publication Routing

Integrate routing upward through existing placement structures.

Conceptually:

```text
FamilyRouting
    ↓
ChartChunkRouting
    ↓
BranchRouting
    ↓
PublicationRouting
```

The complete real Publication must produce routing results for
all 902 placed Families.

Acceptance:

```text
Placed Families  = 902
Routed Families  = 902
Unique Routes    = 902

Missing          = 0
Duplicates       = 0
```

Existing:

```text
2 Branches
395 Chart Chunks
```

must remain unchanged unless a separately identified geometry
defect requires correction.

---

## M08 — Complete HTML / Prince Validation

Extend the permanent HTML renderer to draw routed relationship
lines.

Generate the complete real HTML Publication and Prince PDF.

Inspect representative cases including:

- spouse-only / no-child Families;
- one-child Families;
- five-child single rows;
- two child rows;
- three child rows;
- dense Chart Chunks;
- sparse Chart Chunks;
- centred single-Family rows;
- Branch 1;
- Branch 2.

The complete Publication must remain:

```text
902 placed Families
902 routed Families
902 rendered Families
0 missing
0 duplicate
395 Chart Chunks
```

---

# 17. Branch Scope

## 17.1 In Scope

FB-7300 includes:

- orthogonal routing primitives;
- deterministic Family routing;
- spouse relationship lines;
- parent-child trunks;
- horizontal child-row lines;
- vertical child drops;
- multi-row continuation routing;
- use of the 5 mm left routing corridor;
- Family routing integration;
- Chart Chunk routing integration;
- Branch routing integration;
- Publication routing integration;
- Theme-driven relationship-line presentation;
- HTML presentation of relationship routes;
- Prince visual verification.

---

## 17.2 Out of Scope

FB-7300 does not include:

- FamilyStream redesign;
- Branch discovery redesign;
- generation traversal redesign;
- Family-row allocation redesign;
- general Chart Chunk packing redesign;
- Person Box dimension redesign;
- Person Box content redesign;
- oversized-Family continuation;
- cross-page Family continuation;
- general obstacle-avoiding pathfinding;
- general line-crossing optimisation;
- Publisher implementation;
- cover generation;
- table of contents;
- index generation;
- publication sequencing;
- final page-number assignment;
- headers / footers;
- front matter;
- final print-book assembly.

---

# 18. Page Geometry Boundary

Routing operates inside already-defined Chart geometry.

Anything that consumes physical Chart Area must be accounted for
before routing.

Page geometry, including:

- page size;
- orientation;
- margins;
- Chart Area;
- reserved header/footer regions;
- reserved page-number regions;

belongs to page/layout geometry rather than Publisher
pagination.

The Publisher may later fill those reserved regions but shall not
redefine the physical chart geometry.

---

# 19. Publisher Boundary

The Publisher shall later receive already-laid-out chart pages.

Layout owns:

```text
physical chart pagination
Chart Area
Family placement
relationship routing
chart-page geometry
```

Publisher owns:

```text
publication sequencing
front matter
TOC
index
page identity
actual page-number values
headers / footers
book assembly
Prince invocation
final PDF artifact
```

Fundamental rule:

> Layout owns physical chart pagination.
> Publisher owns publication sequencing and page identity.

---

# 20. Implementation Starting Point

The first FB-7300 implementation work shall begin at:

```text
FamilyUnitPlacement
```

not at Publication level.

Initial dependency chain:

```text
src/familybook/layout/publication/model.py
        Family
        Person

                 +

src/familybook/layout/geometry/
        person_box_placement.py
        family_unit_placement.py

                 ↓

NEW ROUTING PRIMITIVES

                 ↓

NEW FAMILY ROUTER
```

The first route implemented shall be the spouse relationship.

Only after local Family routing is verified shall routing be
integrated upward through:

```text
FamilyRowPlacement
ChartChunkPlacement
BranchPlacement
PublicationPlacement
```

---

# 21. Proposed New Routing Modules

The initial structure should remain small.

Recommended starting package:

```text
src/familybook/layout/routing/
```

Initial modules may include:

```text
routing_point.py
orthogonal_segment.py
relationship_path.py
family_routing.py
family_router.py
```

Additional modules shall only be introduced when an actual
responsibility requires them.

Do not create Publication-, Branch-, or Chart Chunk routers before
Family routing has been proven.

---

# 22. Verification Strategy

Every routing stage shall have two levels of verification.

## 22.1 Geometry Verification

Assertions shall verify:

- correct coordinates;
- orthogonal segments;
- correct anchors;
- correct route counts;
- correct Family IDs;
- no changed Person placements.

## 22.2 Visual Verification

HTML/Prince output shall verify:

- visual clarity;
- appropriate connection topology;
- no Person Box intersections;
- correct use of routing corridor;
- Theme line appearance.

Neither numerical verification nor visual inspection alone is
sufficient.

---

# 23. Final FB-7300 Acceptance Boundary

The branch is complete when:

```text
Publication Families        = 902
Placed Families             = 902
Routed Families             = 902
Rendered Families           = 902

Missing routing results     = 0
Duplicate routing results   = 0

Family placement changes    = 0
FamilyStream order changes  = 0
Chart Chunk count changes   = 0
```

and representative real routed charts have been visually
validated through Prince.

---

# 24. Deferred Routing-Algorithm Decision

At the end of FB-7300, the complete routed publication shall be
reviewed specifically to answer:

> Are there relationship-routing cases that cannot be handled
> satisfactorily by deterministic Family routing?

If no:

- retain deterministic orthogonal routing.

If yes:

- start a dedicated orthogonal-routing research/design effort;
- identify the actual obstacle-routing cases;
- compare routing algorithms;
- define objective routing cost criteria;
- select an algorithm only after real Family Book cases have
  demonstrated the requirement.

A general routing algorithm shall not be introduced merely
because such algorithms exist.
    ↓
Chart Chunk Placement
    ↓
Branch Placement
    ↓
Publication Placement
    ↓
RELATIONSHIP ROUTING   ← FB-7300 begins here
    ↓
HTML Presentation
    ↓
Prince
