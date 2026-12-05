# FB-7030 — Generation Traversal Rules

**Status:** Draft

**Version:** 0.1

---

# 1. Purpose

## 1.1 Objective

This document defines the genealogical traversal rules used by the
Family Book Layout Engine when constructing the generational structure
of a Family Tree.

The rules defined here govern how the Layout Engine proceeds from a
Root Family through successive generations of the Publication graph.

The document is intentionally maintained separately from the traversal
implementation so that traversal behaviour may be reviewed, extended,
and modified without deriving the governing rules from source code.

---

## 1.2 Scope

This document defines:

- the starting point of generation traversal;
- the meaning of a generation;
- the order in which generations are traversed;
- the treatment of spouses;
- the treatment of children;
- the treatment of multiple spouse Families;
- the conditions for advancing to the next generation;
- deterministic traversal requirements.

This document does not define:

- Person Box geometry;
- coordinates;
- Family Chart dimensions;
- relationship-line routing;
- page fitting;
- pagination;
- chart splitting;
- rendering.

These responsibilities belong to later stages of the Layout Engine.

---

# 2. Preconditions

Generation traversal begins only after the following structural
operations have been completed:

1. the Publication graph has been constructed;
2. independent genealogical Branches have been identified;
3. generation depth has been calculated;
4. a Root Family has been selected for the Branch.

Generation traversal operates exclusively on the existing Publication
graph.

It shall not reconstruct genealogical relationships from the database.

---

# 3. Root Family

Every traversal begins from one Root Family.

The Root Family establishes Generation 1 of the traversal.

The spouses belonging to the Root Family are members of Generation 1.

The Root Family itself belongs to Generation 1.

Example:

    Person A ── Person B
             │
         Root Family

becomes:

    Generation 1
        Person A
        Person B
        Root Family

---

# 4. Definition of a Generation

A generation represents one genealogical parent-child level within the
Branch relative to the selected Root Family.

A parent-child transition advances the traversal by exactly one
generation.

A spouse relationship does not advance the generation.

Therefore:

- spouses belong to the same generation;
- children belong to the generation immediately following their
  parents.

---

# 5. Fundamental Traversal Rule

Generation traversal shall proceed generation by generation.

The Layout Engine shall completely process the current generation
before beginning structural processing of the next generation.

The traversal therefore follows a breadth-first generational strategy.

The engine shall not completely descend through one child's
descendants before processing the remaining children of the current
generation.

---

# 6. Family Processing Rule

When processing a Family belonging to Generation N:

1. the spouses of the Family belong to Generation N;
2. the Family belongs to Generation N;
3. the children of the Family belong to Generation N + 1.

The children discovered while processing Generation N are collected
for subsequent processing.

They shall not cause Generation N + 1 traversal to begin immediately.

---

# 7. Sibling Processing Rule

Where a Family contains multiple children, all children belong to the
same following generation.

Each child's Family relationships shall be processed before traversal
advances beyond that generation.

For example:

    Parent A ── Parent B
              │
          ┌───┴───┐
        Child C  Child D
           │        │
        Family C  Family D
           │        │
         Child E  Child F

the traversal shall proceed as:

    Generation 1
        Parent A
        Parent B

    Generation 2
        Child C
        Child D

        process Family C
        process Family D

    Generation 3
        Child E
        Child F

The traversal shall not proceed:

    Child C
        -> Child E
            -> further descendants

before returning to process Child D.

---

# 8. Spouse Rule

A spouse belongs to the same generation as the Person through whom the
Family is encountered.

Marriage does not represent a generational transition.

Therefore, if a Person in Generation N participates in a spouse Family,
the other spouse of that Family is also associated with Generation N.

---

# 9. Multiple-Family Rule

A Person may participate in more than one spouse Family.

Generation traversal shall follow all spouse Families represented in
the Publication graph.

Each such Family belongs to the same generation as the Person.

Children belonging to those Families are collected for Generation
N + 1.

The traversal subsystem shall not reconstruct, duplicate, merge, or
reinterpret these relationships.

The Publication graph is authoritative for Person and Family
relationships.
---

# Upward Boundary Rule

Forward generation traversal proceeds from the selected Root Family
toward successive descendant generations.

During that traversal, a Person may be encountered whose parent Family
belongs to the same Publication Branch but has not been reached by the
forward traversal.

Such a parent Family represents an **Upward Boundary**.

An Upward Boundary occurs when:

- the Person has already been reached by forward generation traversal;
- the Person has a parent Family in the Publication graph;
- that parent Family has not been reached by the forward traversal.

The traversal shall recognize this condition but shall not automatically
follow the parent Family upward.

Following the parent Family would change the direction of traversal from
descendant traversal to ancestral traversal and could introduce
genealogical structures belonging to generations that have already been
processed.

Therefore, an Upward Boundary marks the attachment point between the
current forward descendant structure and an additional ancestral
structure within the same Publication Branch.

Conceptually:

    Forward Descendant Structure

        Root Family
             |
             v
        Generation 2
             |
             v
            ...
             |
             v
        Person A -------- Spouse B
                              ^
                              |
                        Upward Boundary
                              |
                        Parent Family
                         /          \
                    Parent X      Parent Y
                         |
                        ...

The Publication graph remains authoritative for the complete
relationship structure.

The existence of an Upward Boundary does not indicate missing or
invalid genealogical information. It indicates that part of the
connected Publication Branch lies outside the direction of the current
forward traversal.

Generation traversal shall therefore distinguish between:

1. the forward descendant structure reachable from the Root Family; and
2. additional ancestral structures attached through Upward Boundaries.

The treatment of those additional ancestral structures belongs to later
Family Chart construction rules.

Such rules may determine whether an ancestral structure:

- becomes a separate Family Chart;
- is incorporated into another chart;
- is represented through a chart reference;
- or is handled using another publication policy.

Generation traversal shall not make that decision.
---

# Complete Generation Assignment Rule

Generation assignment shall describe genealogical position relative to
the selected Root Family.

A generation number is therefore determined by genealogical
relationships and not by the order in which a Person or Family is
discovered during traversal.

Forward traversal establishes generation assignments from the Root
Family toward descendants.

Where forward traversal exposes an Upward Boundary, the ancestral
structure attached through that boundary shall subsequently be examined
so that its Persons and Families may be assigned to their correct
genealogical generations.

If a reached Person belongs to Generation N, that Person's parent
Family belongs to Generation N - 1.

The parents belonging to that Family also belong to Generation N - 1.

The same rule applies recursively:

    Person at Generation N
             |
             | parent relationship
             v
    Parent Family at Generation N - 1
             |
             +-- Parent at Generation N - 1
             |
             +-- Parent at Generation N - 1
                        |
                        | parent relationship
                        v
                  Generation N - 2

Discovery order shall not alter these assignments.

For example, an ancestral Family discovered while forward traversal is
processing Generation 15 may correctly belong to Generation 14.

The purpose of boundary expansion is therefore not to append additional
generations after the forward traversal. It is to complete the existing
generational interpretation of the Publication Branch.

---
# Boundary Family Expansion Rule

When boundary expansion reaches a parent Family, the Family shall be
treated as a complete genealogical Family and not merely as a path to
its parents.

If the boundary Person belongs to Generation N, then:

- the parent Family belongs to Generation N - 1;
- the parents of that Family belong to Generation N - 1;
- all children of that Family belong to Generation N.

Therefore, boundary expansion shall examine all children of the parent
Family, not only the child through whom the Upward Boundary was
discovered.

For each such child:

- the child shall be assigned to Generation N;
- all spouse Families of the child belong to Generation N;
- spouses belonging to those Families belong to Generation N;
- children of those Families belong to Generation N + 1.

The same forward generation rules defined for the principal descendant
traversal shall apply to these newly exposed descendant structures.

Conceptually:

                         Generation N - 1

                    Parent A ─── Parent B
                              │
                    ┌─────────┼─────────┐
                    │         │         │
                    ▼         ▼         ▼

                         Generation N

                  Child A   Child B   Child C
                     │         │         │
                  Family    Family    Family
                     │         │         │
                     ▼         ▼         ▼

                         Generation N + 1

                    descendants discovered
                    through those Families

---

## Reconnection with Existing Structure

Boundary expansion may reconnect with Persons or Families already
assigned during forward traversal or another boundary expansion.

Such reconnection is expected in a connected Publication graph.

When reconnection occurs:

1. the calculated generation shall be compared with the existing
   generation assignment;
2. matching assignments confirm structural consistency;
3. conflicting assignments shall be reported and shall not be silently
   overwritten;
4. already examined relationships need not be traversed again.

This allows separately discovered parts of the Publication graph to
converge into one complete Generation Index without duplicating
genealogical structures.
---

## Assignment Consistency

Boundary expansion may encounter a Person or Family that already has a
generation assignment.

Where this occurs, the calculated generation shall be compared with the
existing assignment.

If the assignments agree, traversal may continue normally.

If the assignments disagree, the existing assignment shall not be
silently overwritten.

The condition shall be reported as a generation-assignment conflict for
subsequent investigation.

This protects the deterministic structural interpretation of the
Publication graph and prevents traversal order from changing generation
assignment.

---

## Completion Requirement

Generation assignment is complete only when all Persons and Families
belonging to the Publication Branch have been structurally examined and
assigned where a consistent generation can be established.

Chart construction shall not begin from a partially resolved Generation
Index.

The completed Generation Index shall therefore provide the structural
generation information required by later chart-construction stages,
regardless of whether a relationship was discovered during forward
traversal or subsequent boundary expansion.
---

# 10. Publication Graph Authority

Generation traversal shall consume the Publication graph exactly as
provided by the Publication subsystem.

The traversal algorithm shall not introduce special genealogical logic
to compensate for:

- repeated Person appearances;
- multiple marriages;
- remarriages;
- spouse relationships.

Where such structures are already represented by the Publication
graph, traversal shall naturally encounter them through the existing
Person and Family relationships.

---

# 11. Generation Completion Rule

Generation N is considered structurally complete only after every
Person and every relevant Family belonging to Generation N has been
processed.

Only after Generation N is complete may the traversal advance to
Generation N + 1.

This rule is a fundamental invariant of generation traversal.

---

# 12. Deterministic Behaviour

Generation traversal shall be deterministic.

Given the same:

- Publication graph;
- Branch;
- Root Family;

the traversal shall always produce the same generational structure and
processing order.

Where the genealogical structure does not establish an intrinsic
ordering, stable Publication identifiers may be used to provide
deterministic ordering.
---

# Generation Assignment and Occurrence Model

Generation traversal shall not create a second genealogical graph.

The Publication graph remains the authoritative representation of:

- Persons;
- Families;
- parent-child relationships;
- spouse relationships;
- Family membership.

Generation traversal derives structural information from that graph
without duplicating or replacing the underlying genealogy.

A Publication Person represents one genealogical identity.

However, a Person may participate in more than one Family structure and
may therefore need to appear more than once in the generated Family
Book.

Such appearances are **Person Occurrences**.

A Person Occurrence represents the use of an existing Publication Person
within a particular Family and structural context.

It does not create another Person and does not duplicate genealogical
identity.

For example:

    Publication Person P1

             |
             +-------------------+
             |                   |
             v                   v

        Family F1            Family F2

        P1 occurrence        P1 occurrence
        Generation 12        Generation 14

Both occurrences refer to the same Publication Person P1.

The different generation positions describe the structural context of
the occurrences and do not imply that two different Persons exist.

---
# Structural Reconnection Rule

Generation traversal may encounter a Publication Person or Family that
has already appeared elsewhere in the traversal structure.

Such reconnection is a normal property of a genealogical graph and
shall not automatically be treated as an error.

A repeated Person may create another Person Occurrence where required
to preserve the Family context in which that Person participates.

The repeated occurrence shall continue to reference the same
authoritative Publication Person.

---

## Family Reconnection

Traversal may also reach a Family that has already been structurally
expanded through another genealogical path.

Where this occurs, the Family may be represented again where necessary
to preserve local Family continuity.

However, an already-expanded Family structure shall not recursively
expand its descendants again merely because it has been reached through
another path.

Conceptually:

    First traversal path

        Family F1
            |
            v
        descendants
            |
            v
        Family F2
            |
            v
        descendants

    Later traversal path

        ...
         |
         v
      Family F2
         |
         +-- repeated structural occurrence
         |
         +-- descendants already expanded elsewhere

The later occurrence of F2 preserves the genealogical connection but
does not reproduce the complete descendant structure of F2 again.

---

## Expansion Identity

The Layout Engine shall distinguish between:

    Occurrence

and:

    Expansion

A Person or Family may have multiple occurrences.

Expansion determines whether the relationships beyond that occurrence
are recursively traversed.

Each authoritative Family structure shall have one principal expansion
within a traversal structure.

Subsequent reconnections to that Family may create additional
occurrences but shall terminate recursive expansion at that point.

This prevents genealogical reconnections from producing repeated
subtrees or indefinite traversal.

---

## Cross-Reference Capability

A repeated occurrence that terminates expansion shall preserve enough
information for later chart-construction and publication stages to
identify the principal occurrence or expansion of the same
Publication Family.

Later layout rules may use this information to provide:

- chart continuation;
- Family references;
- page references;
- Person index references;
- other navigation mechanisms.

The exact visual representation of such a reconnection belongs to
later chart-construction rules and is not determined by generation
traversal.

---

## Traversal Termination

Generation traversal shall always be finite.

Repeated occurrences are permitted where required by Family context,
but recursive expansion shall not repeatedly traverse an authoritative
Family structure that has already received its principal expansion.

This rule allows the Publication graph to contain marriages,
reconnections, repeated Persons, and other non-tree structures without
requiring the Layout Engine to convert the underlying genealogy into a
strict tree.
---

## Family Context and Generation

Generation assignment shall therefore not require every Publication
Person to have one universal generation number.

A Family occupies a generation within a particular traversal structure.

The Person Occurrences representing the spouses of that Family occupy
the same generation as the Family.

Children produced by that Family occur in the following generation.

Consequently, the same Publication Person may legitimately have
occurrences at different generation positions when that Person
participates in Family structures reached through different
genealogical paths.

This condition shall not by itself be treated as a generation-assignment
conflict.

A conflict exists only where the same structural occurrence is assigned
inconsistently.

---

## Generation Index

The Generation Index shall provide a lightweight structural
interpretation over the existing Publication graph.

It shall identify sufficient information to determine:

- the generation of each Family occurrence;
- the Publication Person represented by each Person Occurrence;
- the Family context in which each Person Occurrence appears;
- the generation occupied by that occurrence;
- deterministic structural processing order.

The Generation Index shall reference existing Publication Persons and
Families.

It shall not own, recreate, or modify them.

Conceptually:

    Publication Graph

        Person P1
        Person P2
        Person P3

        Family F1
        Family F2

             +

        Generation / Occurrence Index

        F1 -> Generation 12
            P1 occurrence -> Generation 12
            P2 occurrence -> Generation 12

        F2 -> Generation 14
            P3 occurrence -> Generation 14
            P1 occurrence -> Generation 14

The two occurrences of P1 continue to reference the same authoritative
Publication Person.

---

## Separation of Identity and Placement

The Layout Engine shall distinguish between:

    Person Identity
        one authoritative Publication Person

and:

    Person Occurrence
        one structural or printed appearance
        of that Person within a Family context

This distinction allows Family structures to remain complete and
readable without forcing a Person into one global generational position.

Chart construction may therefore display the same Publication Person
more than once where required by the genealogical structure.

Repeated occurrence shall not be interpreted as duplicated genealogy.

---

## Publication Index Navigation

Later publication stages may associate each Person Occurrence with
additional production information such as:

- Family Chart;
- physical page;
- position within the chart;
- other publication navigation information.

After pagination has been completed, the Individual Index may aggregate
these occurrences by Publication Person.

The resulting index may therefore identify every Family and page on
which a Person appears.

Conceptually:

    Person P1

        appears in:
            Family F1 -> Page 37
            Family F2 -> Page 52
            Family F3 -> Page 53

Page information does not belong to generation traversal because page
assignment occurs later in the Layout Engine.

Generation traversal shall preserve the structural occurrence
information required for that later navigation to be constructed.
---

# 13. Separation from Layout

Generation traversal determines genealogical structure only.

It does not determine how much of that structure fits within a Family
Chart or on a physical page.

Subsequent Layout Engine stages combine the resulting generational
structure with Theme constraints including, where applicable:

- page dimensions;
- available content area;
- Person Box dimensions;
- generation spacing;
- Family spacing;
- chart spacing;
- other layout policies.

Those constraints determine the eventual spatial organization of the
Family Chart.

They shall not alter the genealogical meaning of the generation
traversal.

A generation is a genealogical level and shall not be interpreted as a
physical page.

A physical page may contain multiple consecutive generations where the
available page area, Family structures, Person Box dimensions, spacing
rules, and Theme constraints permit such an arrangement.

Likewise, a large generation may require a more complex multi-page
arrangement.

Decisions concerning how generations are grouped onto pages belong to
later chart-construction and pagination stages and shall not influence
generation assignment.

---

# 14. Initial Traversal Sequence

The initial traversal sequence is therefore:

    Root Family
         |
         v
    Generation 1
         |
         | process all Persons and Families
         | collect children
         v
    Generation 2
         |
         | process all Persons and Families
         | collect children
         v
    Generation 3
         |
        ...
         |
         v
    Generation N

Traversal terminates when the current generation produces no children
requiring a subsequent generation.

---

# 15. Rule Evolution

The traversal rules defined by this document represent the initial
production rules of the Family Book Layout Engine.

Additional rules may be introduced as more complex genealogical
structures are encountered during implementation and verification.

New rules shall be documented here before, or together with, their
production implementation.

Changes to traversal behaviour shall remain explicit and traceable.

---

# 16. Current Rule Summary

The initial rules are:

1. Traversal begins with the Root Family.
2. Root Family spouses belong to Generation 1.
3. Parent-child transitions advance exactly one generation.
4. Spouses remain in the same generation.
5. All spouse Families of a Person are followed.
6. All children of the current generation are collected for the next
   generation.
7. The current generation is completely processed before the next
   generation begins.
8. The Publication graph is authoritative for genealogical
   relationships.
9. Traversal does not perform geometric layout.
10. Traversal is deterministic.

11. Expansion of an Upward Boundary shall include the complete parent
    Family, its children, their spouse Families, and any newly exposed
    descendant structures, while preserving existing consistent
    generation assignments.

12. A repeated Publication Person may create multiple Person
    Occurrences where required to preserve Family context.

13. A Family reached through more than one genealogical path may have
    multiple structural occurrences.

14. Each authoritative Family structure shall receive only one
    principal recursive expansion within a traversal structure.

15. A subsequent occurrence of an already-expanded Family shall
    preserve the reconnection but shall not recursively reproduce its
    already-expanded descendants.

16. Generation traversal shall terminate even when the Publication
    graph contains genealogical reconnections.