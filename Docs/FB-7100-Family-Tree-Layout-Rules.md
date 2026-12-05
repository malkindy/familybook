# FB-7100 — Family Tree Layout Rules

**Status:** Draft

**Version:** 0.1

---

# 1. Purpose

This document defines the visual, structural, and page-layout rules governing the placement of family-tree material within a Family Book publication.

The rules defined here establish what the Family Book layout process must achieve.

Detailed algorithms and implementation mechanisms shall be derived from these rules separately.

---

# 2. Design Objective

The Family Book may contain large genealogical structures consisting of thousands of persons and families.

The primary objective of the family-tree layout is therefore readability.

The publication shall favour clear, understandable, page-sized family-tree charts rather than attempting to represent the complete genealogy as one visually continuous graph distributed across many pages.

---

# 3. Page-Oriented Layout Principle

Family-tree layout shall be page-oriented.

The layout process shall use the chartable area calculated for each publication page as the physical constraint within which genealogical material is arranged.

Where practical, a coherent portion of the genealogy shall be arranged as a self-contained chart on a single page.

A chart placed on one page is referred to in this document as a **Chart Chunk**.

---

# 4. Chart Chunk

A Chart Chunk is a connected and visually coherent portion of the publication genealogy selected for placement within the chartable area of one publication page.

A Chart Chunk may contain:

- person occurrences;
- family occurrences;
- one or more generations;
- relationship connections;
- references to preceding Chart Chunks; and
- references to subsequent Chart Chunks.

The precise internal representation of a Chart Chunk is an implementation concern and is not defined by this document.

---

# 5. Chart Chunking Rule

Before final person and family placement, the layout process shall evaluate the genealogical material against the available chartable area.

The layout process shall attempt to determine how much connected genealogical material can be placed clearly within a single page.

Where practical, family structures that can fit coherently within one page shall remain together.

When additional genealogical material cannot reasonably fit within the available chartable area, the layout process shall select an appropriate continuation point and create a subsequent Chart Chunk.

Chart chunking shall favour readability and coherent family grouping over maximizing the amount of material placed on a page.

---

# 6. Page-Local Relationship Routing

Relationship lines shall normally exist only within the Chart Chunk in which they are displayed.

Relationship lines shall not normally be routed physically across publication page boundaries.

When a genealogical relationship continues into another Chart Chunk, the relationship shall terminate on the current page using an explicit continuation reference.

The target Chart Chunk shall provide a corresponding continuation reference where required.

This rule allows relationship routing to remain primarily local to an individual publication page.

---

# 7. Continuation References

A continuation reference represents a genealogical connection between Chart Chunks without requiring a relationship line to cross a physical page boundary.

A continuation reference shall allow the reader to identify the page or Chart Chunk on which the genealogy continues.

The exact visual form of continuation references shall be defined later.

Examples may include:

- continuation to another page;
- continuation from a previous page;
- continuation to another branch chart; or
- continuation to another family occurrence.

---

# 8. Layout Planning

The layout process shall include a planning stage before final physical placement and routing.

The planning stage may examine information including:

- generation structure;
- family structure;
- person and family occurrence counts;
- descendant structure;
- estimated physical space requirements;
- available chartable width and height;
- possible continuation points; and
- relationships between prospective Chart Chunks.

The purpose of this planning stage is to determine an appropriate division of the genealogy into page-sized Chart Chunks before detailed placement and routing are performed.

---

# 9. Separation of Layout Responsibilities

The family-tree layout process shall conceptually distinguish between:

1. **Structural analysis**  
   Determines the genealogical material and relationships that require presentation.

2. **Chart planning and chunking**  
   Determines which genealogical material should appear together on each page.

3. **Placement**  
   Determines the physical positions of person and family elements within a Chart Chunk.

4. **Routing**  
   Determines the physical paths of relationship connections between positioned elements within a Chart Chunk.

5. **Continuation**  
   Represents relationships between Chart Chunks without requiring physical relationship lines to cross page boundaries.

6. **Rendering**  
   Produces the final visual representation from the calculated layout.

---

# 10. Rules To Be Defined

The following areas require further design and shall be added to this document as decisions are made:

- spouse placement;
- child ordering;
- sibling placement;
- generation direction;
- generation spacing;
- person-box spacing;
- family-unit structure;
- descendant placement;
- multiple-spouse families;
- large-family handling;
- Chart Chunk continuation-point selection;
- page utilization rules;
- collision handling;
- relationship-line semantics;
- relationship routing;
- continuation-marker presentation;
- deterministic layout behaviour; and
- exceptional genealogical structures.

# 11. Basic Family Unit

## 11.1 Definition

The **Family Unit** is the basic atomic structural unit used by the family-tree layout.

A Family Unit consists of:

- a husband;
- a wife;
- their marriage relationship;
- their children; and
- the relationship connections required to represent the children of that marriage.

Larger family-tree structures shall be constructed through the connection of Family Units.

---

## 11.2 Marriage Relationship

The husband and wife shall be connected by a marriage relationship link.

The marriage relationship link establishes the visual relationship between the two spouses.

The connection from the parents to their children shall originate from the centre of the marriage relationship link.

Conceptually:

    Husband ───────── Wife
             │

The vertical connection shown above originates from the marriage relationship itself and not from either spouse individually.

---

## 11.3 Parent-to-Children Connection

Where a Family Unit contains children, a vertical relationship link shall extend from the centre of the marriage relationship link toward the children.

For a Family Unit containing more than one child, this vertical relationship link shall join a horizontal **children link**.

Each child shall connect to the children link through an individual vertical relationship link.

Conceptually:

    Husband ───────── Wife
             │
             │
       ──────┼──────
       │     │     │
      C1    C2    C3

All children connected to this structure are children of the same parental marriage relationship.

---

## 11.4 Single Child

Where the Family Unit contains exactly one child, a horizontal children link shall not be required.

The child shall be connected directly by the vertical relationship link descending from the centre of the parents' marriage relationship link.

Conceptually:

    Husband ───────── Wife
             │
             │
            C1

This avoids introducing unnecessary horizontal relationship geometry for a single-child Family Unit.

---

## 11.5 Multiple Children

Where a Family Unit contains multiple children, the children shall normally be arranged within a common child row.

The parent-to-children vertical relationship link shall join a horizontal children link serving that row.

Each child in the row shall connect independently to the horizontal children link through an individual vertical relationship link.

Conceptually:

    Husband ───────── Wife
             │
             │
       ──────┼──────────
       │     │         │
      C1    C2        C3

No child shall serve as the connection point for another sibling.

The ordering of children within the row shall be governed by the child-ordering rules defined separately in this document.

---

## 11.6 Multiple Child Rows

A Family Unit shall not be required to exceed the available horizontal chart width merely to keep all children within a single row.

When the children of a Family Unit cannot fit within the available horizontal width, the layout process may create one or more additional child rows below the preceding row.

The children relationship link shall continue beyond the child connection points of the current row.

At the appropriate end of the row, the relationship link shall turn vertically toward the next child row and then establish another horizontal children link serving that row.

Conceptually:

    Husband ───────── Wife
             │
             │
       ──────┼───────────────┐
       │     │        │      │
      C1    C2       C3      │
                              │
                              │
       ──────┬────────┬───────┘
       │     │        │
      C4    C5       C6

The vertical link between child rows is an extension of the **parental children relationship structure**.

It is not a relationship originating from any child.

No child shall:

- act as a routing junction for another sibling;
- provide the connection from one child row to another;
- appear to be the parent of another sibling; or
- have a relationship line pass through its person box merely to reach another child row.

All children in all child rows remain directly associated with the same parental marriage relationship.

The relationship structure may therefore be understood conceptually as one continuous parent-to-children connection that has been folded into multiple rows solely to satisfy available page width.

---

## 11.7 Additional Child Rows

The multiple-row mechanism defined in Section 11.6 may be repeated when more than two child rows are required.

Each subsequent row shall be established by extending the same parental children relationship structure from the preceding row.

The creation of additional rows shall not alter the genealogical meaning of the relationships.

For example, children appearing in the third row remain siblings of children appearing in the first and second rows and remain children of the same parental marriage relationship.

The number of child rows permitted within a Family Unit shall ultimately be constrained by the available chartable height and the applicable layout and spacing rules.

---

## 11.8 Family Unit Integrity

The layout process shall attempt to preserve a Family Unit as a coherent visual structure.

Before continuing part of a Family Unit onto another Chart Chunk, the layout process shall determine whether the Family Unit can reasonably be accommodated within the available chartable area through permitted child-row formation.

Creation of additional child rows is therefore a normal Family Unit layout mechanism and does not by itself constitute continuation onto another page.

Where the complete Family Unit cannot reasonably fit within the available chartable area even after permitted row formation, the Chart Chunk continuation rules shall determine how the structure is divided.

---

## 11.9 Genealogical Meaning and Routing Geometry

Physical routing geometry shall not change the genealogical meaning of a Family Unit.

Horizontal and vertical segments used to arrange children across multiple rows are visual routing mechanisms only.

The genealogical relationship remains:

    Marriage
       │
       └── Children

regardless of the number of physical rows required to display those children.

The layout and routing algorithms shall therefore preserve a distinction between:

- the **logical relationship structure** of the Family Unit; and
- the **physical path** used to render that relationship structure on the page.

## 11.10 Relationship Line Crossing

Relationship lines shall not cross one another.

A crossing is permitted only where the intersection represents an intentional and genealogically meaningful **junction** between relationship-line segments belonging to the same logical relationship structure.

An ordinary geometric intersection between unrelated relationship lines is not permitted.

The layout and routing processes shall therefore arrange person boxes, family units, child rows, and relationship paths so that unrelated relationship lines remain visually separate.

Where a proposed placement would require unrelated relationship lines to cross, the layout process shall modify the placement, routing, row arrangement, or Chart Chunk division as necessary to eliminate the crossing.

A visual intersection shall never be used merely as a routing convenience.

The distinction shall be:

- **Junction** — permitted; line segments intentionally meet and represent one logical relationship structure.
- **Crossing** — prohibited; unrelated relationship lines geometrically intersect without a genealogical connection.

For example:

    Permitted junction:

           │
       ────┼────
       │   │   │


    Prohibited crossing:

           │
           │
       ────┼────
           │
           │

    where the horizontal and vertical lines represent
    unrelated relationships.

The routing algorithm shall preserve this rule throughout a Chart Chunk.

## 11.11 Uniform Person Box Size

Person boxes should normally have uniform physical dimensions throughout the entire publication.

The person-box dimensions established for the publication shall therefore be treated as the standard dimensions used by all Chart Chunks and publication pages.

Within any single publication page, all person boxes shall have identical physical dimensions.

Individual person boxes shall not be independently resized to resolve local placement, spacing, or routing difficulties.

The normal objective shall therefore be:

    Publication
        Page 1  → W × H
        Page 2  → W × H
        Page 3  → W × H
        ...
        Page N  → W × H

where all person boxes throughout the publication use the same width and height.

Where a particular page cannot be satisfactorily laid out using the standard publication-wide person-box dimensions, controlled relaxation of the publication-wide uniformity rule may be permitted.

Any such relaxation shall continue to preserve uniform person-box dimensions within the affected page.

The specific conditions under which publication-wide uniformity may be relaxed, and the method by which alternative dimensions are selected, shall not be defined until the layout scenarios requiring such relaxation are understood.

Person-box size shall not be used to imply genealogical importance, generation, gender, family role, or any other semantic distinction.

## 11.12 Child Ordering

Children within a Family Unit shall be displayed according to the order in which they occur in the authoritative Family structure.

The layout process shall preserve this child order.

The layout process shall not attempt to derive or modify child order using:

- birth dates;
- estimated ages;
- publication identifiers;
- names;
- sex; or
- any other inferred ordering criterion.

This rule is necessary because sufficient information to determine chronological birth order may not exist for every Person in the Publication graph.

The Family's existing child sequence shall therefore be treated as the authoritative presentation order.

### RTL Placement Direction

Within the Arabic RTL publication, the first child in the authoritative Family child sequence shall occupy the rightmost child position.

Subsequent children shall be placed progressively toward the left.

For example, given the authoritative sequence:

    C1, C2, C3, C4

the physical placement shall follow the RTL reading direction:

    Right                               Left
      ←-----------------------------------

      C1       C2       C3       C4

The logical child sequence remains:

    C1 → C2 → C3 → C4

The layout process therefore does not reverse or otherwise modify the authoritative child sequence. It maps that sequence onto the physical RTL presentation direction.

### Multiple Child Rows

Where the children of a Family Unit occupy more than one child row, the authoritative child sequence shall continue across the rows without reordering.

Each child row shall follow the same RTL placement direction, with the first child assigned to that row occupying its rightmost child position and subsequent children progressing toward the left.

The precise point at which the child sequence moves to another row, and the physical routing of the children relationship link between those rows, shall be determined by the applicable Family Unit fitting and routing rules.

## 11.13 Spouse Positioning

Within a Family Unit, the husband shall be positioned on the right side and the wife on the left side.

The marriage relationship link shall connect the husband and wife horizontally.

Conceptually:

    Right                              Left

    Husband ───────────────────────── Wife
                    │
                    │
                 Children

The parent-to-children relationship connection shall originate from the centre of the marriage relationship link as defined by the Family Unit rules.

The physical ordering of the spouses within every Family Unit shall therefore be:

    Husband → Wife
    Right   → Left

This rule applies independently to every Family occurrence in the Publication graph.

Where the same Person participates in more than one Family, each Family remains a normal Family Unit and shall be governed by the same Family Unit rules.

The existence of more than one Family involving the same Person does not create a different type of Family Unit.

The placement and connection of multiple Family Units that share a Person shall be governed by the applicable higher-level layout rules.

## 11.14 Marriage Relationship Link Geometry

Each marriage represented by a Family Unit shall have exactly one marriage relationship link.

The marriage relationship link shall always be a single horizontal link connecting the husband on the right to the wife on the left.

Conceptually:

    Right                              Left

    Husband ───────────────────────── Wife

The husband and wife belonging to the same Family Unit shall therefore be positioned at the same vertical level.

A marriage relationship link shall not be:

- diagonal;
- vertical;
- curved;
- stepped;
- folded; or
- divided into multiple marriage-link segments.

Each Family occurrence shall have its own marriage relationship link.

Where children belong to the Family Unit, the parent-to-children relationship connection shall originate from the centre of the horizontal marriage relationship link as defined by the Family Unit rules.

The placement algorithm shall position the spouses so that this marriage-link geometry can always be preserved.

Routing convenience shall not be used as a reason to alter the required horizontal geometry of a marriage relationship link.

## 11.15 Descendant Layout Direction

The primary descendant layout direction shall be from top to bottom.

Parent Family Units shall therefore appear above the descendant Family Units that arise from their children.

The layout process shall operate on the Family occurrences already produced and organized by the structural generation analysis.

It shall not reconstruct genealogical generation relationships independently during physical placement.

The layout process shall operate on the Family occurrences already produced and organized by the structural generation analysis.

It shall not reconstruct genealogical generation relationships independently during physical placement.

The Generation Index shall provide the structural and provenance information from which the layout process derives the Family occurrences requiring presentation.

The ordering of Family occurrences within the Generation Index, or the order in which Family occurrences were discovered during structural traversal, shall not by itself determine their presentation order.

Before Chart Chunk allocation, the layout process shall establish a relationship-aware Family sequence.

This sequence shall preserve authoritative child ordering while also recognizing Family occurrences that are structurally related through the same Person.

Where a Person participates in more than one Family occurrence, those related Family Units should remain presentation-near where permitted by the applicable layout and Chart Chunk fitting rules, regardless of when the individual Family occurrences were discovered during structural traversal.

Conceptually:

    Earlier generation
          ↓
      Family Unit
          ↓
       Children
          ↓
    Descendant Family Units
          ↓
     Later generation

A child who later participates as a spouse in another Family Unit connects the parental Family Unit to that descendant Family Unit.

The physical layout shall preserve this top-to-bottom descendant flow while applying the page-fitting, Family Unit, and routing rules defined by this document.

Genealogical generation and physical row shall remain distinct concepts.

A single genealogical generation may occupy more than one physical row where required by Family Unit layout, child-row formation, or page-fitting constraints.

The use of additional physical rows shall not alter the generation assigned to a Person or Family occurrence by the structural analysis.

## 11.16 Descendant Family Unit Continuation

A Family Unit shall remain a self-contained visual representation of one Family occurrence.

Where a child of one Family Unit participates as a spouse in one or more descendant Family occurrences, the parental Family Unit shall terminate visually at that child's Person box.

The descendant Family occurrence or occurrences shall not be formed around the Person box already displayed within the parental Family Unit.

Instead, each descendant Family occurrence shall be represented as a separate Family Unit within a subsequent Chart Chunk.

The Person may therefore appear in more than one Person box within the publication where that Person participates in more than one Family Unit.

Such repetition represents separate visual occurrences of the same Person and does not represent separate Person identities.

Conceptually:

    Chart Chunk / Page N

        Father ───────── Mother
                │
             ───┼───
             │     │
            C1    C2

        C1 continues to
        descendant Family Unit(s)


    Chart Chunk / Page N+1

        C1 ───────── Spouse
              │
              │
           ───┼───
           │     │
          C3    C4

The Person box representing C1 on Page N belongs to the parental Family Unit.

The Person box representing C1 on Page N+1 belongs to the descendant Family Unit.

The genealogical identity of C1 remains the same.

### Descendant Family Chart Chunk

A descendant Family Unit shall begin within a subsequent Chart Chunk rather than being physically embedded beneath the parental Family Unit.

The descendant Family Unit shall be governed by the normal Family Unit rules, including:

- spouse positioning;
- horizontal marriage relationship geometry;
- parent-to-children connections;
- child ordering;
- child-row formation;
- Theme-defined spacing; and
- relationship routing.

### Multiple Descendant Families

Where the same child participates in more than one descendant Family occurrence, each descendant Family occurrence shall be represented as a separate Family Unit.

For example:

    Parent Family
         │
         └── C1

    subsequent Chart Chunk:

        C1 ───── Spouse A        C1 ───── Spouse B
           Family A                 Family B

Each occurrence of C1 represents the same Person participating in a different Family Unit.

Related Family Units belonging to the same Person shall be recognized as structurally related and should remain presentation-near where permitted by the applicable sequencing and Chart Chunk planning rules.

The order in which related Families were discovered during structural traversal shall not by itself determine their physical separation within the publication.

### Continuation Between Chart Chunks

The relationship between the parental Family Unit and a descendant Family Unit shall be represented through the applicable Chart Chunk continuation mechanism.

A physical relationship line shall not extend from the parental Family Unit across the publication page boundary into the descendant Family Unit.

The continuation mechanism shall preserve sufficient information for the reader to identify where the descendant Family structure continues.

The exact visual form of the continuation reference shall be defined separately.


## 11.17 Descendant Family Allocation Order

Where multiple children of a Family Unit participate in descendant Family occurrences, descendant Family Units shall be considered for subsequent Chart Chunk placement according to the authoritative order of the children in the parent Family.

All descendant Family occurrences associated with a child shall be identified before allocation proceeds to the next child.

Where a child participates in more than one descendant Family occurrence, those Family Units form a structurally related group for sequencing purposes.

Related Family Units associated with the same child should remain presentation-near where permitted by the applicable Chart Chunk fitting rules.

The fact that one related Family occurrence was discovered later during structural traversal shall not by itself cause that Family Unit to be separated from the other Family Units associated with the same child.

Only after the descendant Family occurrences associated with the current child have been considered shall allocation proceed to the next child in the authoritative child sequence.

The layout process shall not reorder children merely to improve page utilization.

### RTL Descendant Family Placement Direction

Within an Arabic RTL publication, descendant Family Units accepted for placement within the same applicable placement region shall be positioned according to their established allocation order from right to left.

The first descendant Family Unit in the applicable allocation sequence shall occupy the rightmost available Family Unit position.

Subsequent descendant Family Units shall be placed progressively toward the left.

For example, given the descendant Family Unit allocation sequence:

```
F1, F2, F3, F4
```

the physical placement shall follow the RTL reading direction:

```
Right                               Left
  ←-----------------------------------

  F1       F2       F3       F4
```

The logical descendant Family Unit sequence remains:

```
F1 → F2 → F3 → F4
```

The Layout Engine shall therefore not reverse or otherwise modify the established descendant Family Unit allocation sequence. It shall map that sequence onto the physical RTL presentation direction.

Where the applicable placement arrangement continues onto another physical row or into another Chart Chunk, the established descendant Family Unit allocation sequence shall continue without reordering, subject to the applicable fitting, forward-looking planning, and Chart Chunk continuation rules.

### Available-Space Rule

A descendant Family Unit shall be placed within the current Chart Chunk only where sufficient chartable space remains to accommodate it under the applicable layout rules.

Where sufficient space remains, the next descendant Family Unit shall be allocated the next available placement region.

Where sufficient space does not remain, that descendant Family Unit shall not be forced into the current page.

Instead, it shall become the first descendant Family Unit considered for placement within a new Chart Chunk on a subsequent page.

The same rule shall then continue for the remaining descendant Family Units.

Conceptually:

    Child order:

        C1 → C2 → C3 → C4

    Placement planning:

        Current page:
            allocate C1 Family
            allocate C2 Family

        insufficient space for C3 Family

        New page:
            allocate C3 Family
            allocate C4 Family

The transition to a new page shall preserve the authoritative child order.

### Allocation Before Routing

Space allocation for descendant Family Units shall occur before final relationship routing.

The routing process shall operate on the Family Units already accepted for placement within the current Chart Chunk.

This prevents relationship routing from being used to justify reordering or compressing descendant Family Units beyond the available chartable area.

### Multiple-Family Order

Where a Person participates in more than one descendant Family occurrence, those Family Units shall be considered in the order supplied by the existing Publication structure.

The Layout Engine shall preserve that supplied Family order.

The Layout Engine shall not attempt to derive or modify the order of those Family Units using:

- marriage dates;
- birth dates;
- estimated chronology;
- publication identifiers;
- Person names;
- spouse characteristics; or
- any other inferred ordering criterion.

The supplied Family order shall therefore be treated as the presentation order for multiple Family occurrences associated with the same Person.

This rule does not imply that the supplied order represents chronological marriage order.

Where multiple Family Units are associated with the same Person, the applicable relationship-aware sequencing and Chart Chunk planning rules shall continue to keep those Family Units presentation-near where practical.

## 11.18 Forward-Looking Chart Chunk Planning

Chart Chunk planning shall be forward-looking.

Before committing a descendant Family Unit to physical placement within the current Chart Chunk, the layout process shall examine the upcoming organized descendant structure sufficiently to determine whether the Family Unit and its required continuation can be accommodated coherently within the remaining chartable area.

A Family Unit shall not be physically placed solely because that Family Unit, considered in isolation, fits within the remaining chartable space.

The layout process shall first determine the spatial requirements of the Family Unit and the next required Family structure or descendant continuation.

Physical placement shall occur only after this forward-looking space assessment has been completed.

Conceptually:

    organized Family sequence
              │
              ↓
      inspect next Family Unit
              │
              ↓
       inspect what follows
              │
              ↓
      determine required space
              │
              ↓
        can fit coherently?
           /          \
         yes           no
          │             │
          ↓             ↓
       allocate      defer to
        space        new Chart Chunk
          │
          ↓
        place

Where sufficient chartable space exists for the Family Unit and the required continuation identified by the forward-looking assessment, the Family Unit may be allocated space within the current Chart Chunk.

Where sufficient chartable space does not exist, the Family Unit shall not be partially or provisionally placed within the current Chart Chunk.

Instead, that Family Unit shall become the first applicable Family Unit considered for placement within a new Chart Chunk on a subsequent page.

The layout process shall therefore follow the general sequence:

    inspect → assess → allocate → place → route

and shall not follow:

    place → discover insufficient space → repair

The purpose of forward-looking planning is to prevent fragmented layouts in which Person boxes or Family Units are committed near the end of a page before the Layout Engine discovers that the immediately required Family structure cannot be accommodated coherently.

Forward-looking assessment shall preserve:

- authoritative Family and child ordering;
- Family Unit integrity;
- Theme-defined spacing;
- relationship-routing requirements;
- the prohibition of unrelated relationship-line crossings; and
- Chart Chunk boundaries.

The amount of look-ahead required shall depend upon the organized Family structure being considered.

The Layout Engine shall look ahead sufficiently to make a valid placement decision before committing physical placement.

The specific algorithm and depth of look-ahead shall be determined during layout-algorithm design.

This rule defines the required placement behaviour without prescribing a particular look-ahead implementation.

## 11.19 Leaf Children and Continuing Descendants

A child who does not participate in any descendant Family occurrence shall be treated as a terminal leaf within the current descendant structure.

The child's relationship connection shall terminate at that child's Person occurrence.

A child who participates in one or more descendant Family occurrences shall be treated as a continuing descendant.

The layout process shall continue from that child into the applicable descendant Family Unit or Family Units using the descendant Family Unit rules defined in this document.

Leaf children and continuing descendants shall remain in the same authoritative child order.

The existence or absence of descendant Family Units shall not be used to reorder siblings.

During Chart Chunk planning, continuing descendants shall require forward-looking consideration of the additional Family Units and descendant structure that follow them.

Leaf children shall not require additional descendant space beyond the space required for their own placement and relationship connection.

## 11.20 Family Tree Spacing

The physical spacing used when arranging Family Units shall be controlled by the active Theme.

The Layout Engine shall consume the following Theme properties:

- `CHART.SIBLING_GAP`
- `CHART.GENERATION_GAP`
- `CHART.SPOUSE_GAP`
- `CHART.CHILD_ROW_GAP`
- `CHART.FAMILY_GAP`

These properties define the preferred physical separation between the corresponding layout elements.

The Layout Engine shall not substitute unrelated spacing values for these properties.

The spacing values shall be applied consistently throughout a Chart Chunk unless another rule defined by this specification explicitly requires a controlled adjustment.

Spacing shall not alter genealogical ordering or relationship semantics.

Where the available chartable area cannot accommodate the required structure using the Theme-defined spacing, the layout process shall first apply the applicable page-fitting, child-row, forward-looking planning, and Chart Chunk continuation rules.

The Theme-defined spacing shall therefore be treated as part of the physical layout requirements considered during Chart Chunk planning.

## 11.21 Spouse Gap

`CHART.SPOUSE_GAP` defines the horizontal separation between the Person boxes of the husband and wife belonging to a Family Unit.

The spouse gap shall be measured between the facing edges of the two Person boxes.

Conceptually:

    Right                              Left

    Husband Box ←── Spouse Gap ──→ Wife Box
                ─────────────────
                  Marriage Link

The husband shall remain on the right and the wife on the left as defined by the spouse-positioning rules.

The spouse gap shall provide the horizontal space within which the marriage relationship link is rendered.

The centre of the resulting marriage relationship link shall remain the structural connection point from which the parent-to-children relationship descends.

The Layout Engine shall use `CHART.SPOUSE_GAP` consistently when constructing Family Units.

The spouse gap shall not be independently increased or decreased merely to improve the placement of an individual Family Unit.

Where the Theme-defined spouse gap contributes to a structure that cannot be accommodated within the available chartable area, the applicable fitting and Chart Chunk planning rules shall determine how the structure is placed.

## 11.22 Sibling Gap

`CHART.SIBLING_GAP` defines the horizontal separation between adjacent child Person boxes occupying the same child row of a Family Unit.

The sibling gap shall be measured between the facing edges of adjacent Person boxes.

Conceptually:

    Right                                      Left

      C1    ← Sibling Gap →    C2    ← Sibling Gap →    C3

The Layout Engine shall apply the sibling gap while preserving the authoritative child order and the RTL placement direction defined by the child-ordering rules.

The sibling gap shall apply between adjacent child Person boxes within the same physical child row.

No sibling gap is required beyond the outermost child Person boxes merely to complete the child row.

Where the available horizontal chartable width cannot accommodate all children using the Theme-defined sibling gap, the Layout Engine shall apply the multiple-child-row rules rather than independently compressing the spacing between particular siblings.

The use of additional child rows shall not change the value or meaning of `CHART.SIBLING_GAP`.

The sibling gap shall not affect the genealogical relationship between the children and their parents or between the siblings themselves.

The Layout Engine shall use `CHART.SIBLING_GAP` consistently throughout a Chart Chunk unless another rule defined by this specification explicitly permits a controlled adjustment.

## 11.23 Child Row Gap

`CHART.CHILD_ROW_GAP` defines the vertical separation between successive physical child rows belonging to the same Family Unit.

The child-row gap shall be measured between the facing edges of the Person boxes occupying adjacent child rows.

Conceptually:

    Child Row 1

    C1       C2       C3
             |
             |  Child Row Gap
             |
    C4       C5       C6

    Child Row 2

The Layout Engine shall apply the child-row gap whenever the children of a Family Unit require more than one physical child row.

`CHART.CHILD_ROW_GAP` is a physical layout spacing parameter only.

The creation of an additional child row does not represent a new genealogical generation.

Children appearing in different physical child rows remain members of the same Family Unit and retain their positions within the authoritative child sequence.

The child-row gap shall provide sufficient vertical separation for the continuation of the parental children relationship structure between successive rows without causing Person boxes or unrelated relationship lines to intersect.

The Layout Engine shall use `CHART.CHILD_ROW_GAP` consistently between successive child rows of the same Family Unit.

The child-row gap shall not be independently reduced for a particular pair of rows merely to force additional children into the remaining chartable height.

Where another child row cannot be accommodated using the Theme-defined child-row gap, the applicable Family Unit fitting, forward-looking planning, and Chart Chunk continuation rules shall determine whether the structure continues on another page.

## 11.24 Generation Gap

`CHART.GENERATION_GAP` defines the vertical separation between successive genealogical generation levels represented within a Chart Chunk.

The generation gap shall provide the vertical space required to separate the Family structures belonging to successive generations and to accommodate the relationship connections between them.

The Layout Engine shall apply the generation gap while preserving the top-to-bottom descendant layout direction.

`CHART.GENERATION_GAP` shall represent separation between genealogical generation levels and shall not be interpreted as spacing between arbitrary physical rows.

Where a genealogical generation requires multiple physical rows, including multiple child rows within a Family Unit, those rows remain part of the same genealogical generation and shall not introduce an additional generation gap merely because another physical row has been created.

Spacing between successive child rows of the same Family Unit shall instead be governed by `CHART.CHILD_ROW_GAP`.

Where a child participates in one or more descendant Family Units, those descendant Family Units shall be presented within a subsequent Chart Chunk in accordance with the descendant Family continuation rules.

The Person's appearance as a spouse within a descendant Family Unit constitutes a separate visual occurrence of the same Person and does not alter the Person's genealogical identity.

Because Chart Chunks are independently planned page-local structures, generation spacing shall be evaluated within the Chart Chunk being laid out and shall not be interpreted as physical spacing across a publication page boundary.

The Layout Engine shall use `CHART.GENERATION_GAP` consistently when arranging successive genealogical generations within a Chart Chunk.

The generation gap shall not be independently reduced between particular generations merely to force additional descendant structure into the remaining chartable height.

Where the next genealogical generation and its required Family structure cannot be accommodated using the Theme-defined generation gap, the applicable forward-looking planning and Chart Chunk continuation rules shall determine whether that structure is deferred to another page.

The generation gap shall be measured between the facing physical boundaries of the Person-box rows belonging to the successive genealogical generation levels.

## 11.25 Family Gap

`CHART.FAMILY_GAP` defines the minimum physical separation between distinct Family Units placed alongside one another within the same Chart Chunk.

The family gap applies to the minimum boundary-to-boundary separation between distinct neighbouring Family Units regardless of whether those Family Units are arranged horizontally beside one another or vertically in successive physical allocation rows.

The family gap shall prevent the visual structures belonging to neighbouring Family Units from appearing to form one Family Unit and shall provide sufficient separation for their independent relationship routing.

The family gap shall be measured between the nearest physical boundaries of the neighbouring Family Units.

For this purpose, the physical boundary of a Family Unit includes the Person boxes and relationship geometry allocated to that Family Unit.

`CHART.FAMILY_GAP` shall not replace the more specific spacing rules defined for elements within a Family Unit.

In particular:

- separation between husband and wife shall be governed by `CHART.SPOUSE_GAP`;
- separation between adjacent siblings in the same child row shall be governed by `CHART.SIBLING_GAP`;
- separation between successive child rows shall be governed by `CHART.CHILD_ROW_GAP`; and
- separation between successive genealogical generation levels shall be governed by `CHART.GENERATION_GAP`.

`CHART.FAMILY_GAP` shall apply where two distinct Family Units would otherwise occupy neighbouring physical regions of the chart.

The Layout Engine shall preserve at least the Theme-defined family gap when allocating space to neighbouring Family Units.

The family gap shall also provide sufficient separation to preserve the rule that unrelated relationship lines shall not cross.

Where neighbouring Family Units cannot be accommodated within the available chartable area while preserving the Theme-defined family gap and the other applicable layout rules, the Layout Engine shall not independently compress the gap merely to force both Family Units into the available space.

Instead, the applicable placement, forward-looking planning, and Chart Chunk continuation rules shall determine whether a Family Unit is placed in another physical region or deferred to a subsequent Chart Chunk.

