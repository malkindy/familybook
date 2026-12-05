Discovered Family-Chart Design Rules
A. Publication constraints — hard rules

These establish the book's visual character and should not be sacrificed merely to make a chart fit.

Rule	Current status
Fixed physical page size	Page size is defined for the publication and does not change because a family is large.
Controlled page orientation	Portrait/landscape must be an approved layout choice, not an arbitrary workaround.
Fixed printable area	Margins and other reserved page areas must be respected.
Person boxes always present	A person box cannot disappear simply to save space.
Controlled box dimensions	Boxes use standard dimensions, or a defined small set of approved dimensions.
Minimum typography	Text must never be reduced below the approved size just to make a chart fit.
Fixed box padding	Internal spacing remains consistent.
Consistent visual language	Box shapes, borders, line weights, typography, etc. follow the selected book theme.
No arbitrary squeezing	Boxes, spacing and text cannot progressively shrink until something happens to fit.
B. Text constraints

Names themselves participate in layout.

A name should wrap inside its standard box according to defined rules. We will eventually specify maximum lines, name components, line breaking, and treatment of exceptionally long names.

If a name cannot satisfy those rules, the engine must invoke an explicit exception rule rather than silently changing font size or box geometry.

Our test against all 3,228 individuals was encouraging: the provisional box/name treatment produced no overflow, although the final dimensions remain undecided.

C. Genealogical connection constraints

These are more important than aesthetics because violating them could imply a false relationship.

No box crossing. A relationship line must never pass through an unrelated person's box.

Unambiguous termination. A child connection must terminate only at the intended child's box.

Reserved routing corridors. Space for relationship lines is part of layout calculation. Boxes cannot be positioned first and lines simply drawn afterward.

Clear sibling spine. Children belonging to the same family should have an unmistakable common sibling/child spine.

Preferred T-junction. The parental trunk should preferably meet the sibling spine directly and perpendicularly:

           Parents
              │
              │
     ─────────┴─────────
      │       │       │
     Child   Child   Child

rather than travelling sideways along the sibling spine before joining it.

No misleading proximity. A spine must not pass in a position that visually suggests an unrelated box belongs to that relationship.

D. Genealogical visual semantics

We discovered that relationship geometry can encode genealogical meaning.

In particular, male and female descendants may have different continuation/spine conventions if that helps the reader understand how the genealogy proceeds.

We demonstrated that this is technically possible, but solid versus dashed is not decided. The final convention still needs designing.

The larger rule is:

Different line treatments may be used only when they have a consistent, defined genealogical meaning throughout the book.

E. Layout constraints

The engine should not have unlimited freedom. It should select from approved chart layouts.

Possible dimensions of those layouts include:

Portrait / Landscape

and independently:

Top → Bottom / Left → Right

The layout should exploit the natural geometry of the page. Our tests already showed that landscape can produce a more elegant sibling arrangement for a wide family.

F. Fit rules

This is probably the most important algorithmic principle we discovered.

The engine tries to satisfy the content using an approved layout without breaking the publication rules.

Conceptually:

Family data
    │
    ▼
Try preferred approved layout
    │
    ├── Valid + good fit ───────→ ACCEPT
    │
    ▼
Try another approved layout
    │
    ├── Valid + good fit ───────→ ACCEPT
    │
    ▼
Cannot fit
    │
    ▼
SPLIT / CONTINUE CHART

A large family therefore causes a layout change or chart continuation, not progressively smaller boxes and text.

G. Chart continuation

Large genealogies should not be forced into enormous diagrams.

The genealogy may be automatically decomposed into multiple charts, with explicit references connecting them.

That also gives the individual index an important navigational role.

The exact continuation notation remains OPEN.

H. Hard constraints versus elegance preferences

This is perhaps the most interesting thing we discovered at the end.

The layout engine needs two classes of rules.

Hard constraints cannot be violated:

No box crossing.
No text below minimum size.
No content outside printable area.
No ambiguous genealogical connection.
No missing required person box.

Then there are quality preferences:

Prefer a centered T-junction.
Prefer fewer child rows.
Prefer balanced use of page space.
Prefer shorter and simpler connection paths.
Prefer visually balanced family groups.
Avoid excessive empty space.

So two layouts can both be valid, while one receives a better layout score and is therefore selected.

That is exactly what happened when you preferred the landscape example: both portrait and landscape passed our technical validation, but landscape was visually superior.

I think we should preserve these now as provisional discovered rules. We don't need to decide their numerical values—box width, font size, spacing, etc.—yet.

More importantly, this gives us a clear architectural concept:

The layout engine does not design the book. The specifications define the book's design language; the layout engine finds the best valid arrangement that obeys it.

That distinction is worth carrying forward into the specifications.