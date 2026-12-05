PUBLICATION RULES
Page size
Margins
Fonts
Box dimensions
Minimum spacing
Visual conventions
        ↓
GENEALOGICAL RULES
Parent/spouse relationships
Child ordering
Male/female treatment
Continuation rules
Which relationships must remain together
        ↓
LAYOUT RULES
Portrait or landscape
Top-down or left-right
Number of rows
Permitted chart patterns
Routing corridors
        ↓
FIT & VALIDATION
Does everything fit?
Any crossings?
Any ambiguity?
Any text overflow?
        ↓
YES → Accept chart

NO  → Try another approved layout
        ↓
Still NO → Split/continue chart

Publication Profile
────────────────────────
Page size
Bleed
ICC output profile
PDF/X standard
Image resolution policy
Font embedding policy
Printer marks

the produced file should use PDF/X-4 + professional preflight as our reference standard for Risk 4, while leaving printer-specific requirements configurable.

Then we should start with the frozen chart and publication rules, keeping them compact enough to remain useful during coding.

I suggest only three classifications:

FIXED — the generator must never violate it.
CONFIGURABLE — selected as part of the book/theme configuration.
AUTOMATIC — the layout engine decides it for each chart/page.

## Section 1 — Person Box Rules

| Rule | Type | Requirement |
|---|---|---|
| Box presence | FIXED | Every displayed individual must have a visible person box. A box must never disappear merely to make a family fit. |
| Box consistency | FIXED | Person boxes on the same chart must use consistent dimensions and styling. |
| Minimum dimensions | FIXED | The design defines minimum permitted box width and height. Automatic layout cannot go below them. |
| Long names | FIXED | Long names wrap within the box; they must not overflow or cause arbitrary box shrinking. |
| Person identity | FIXED | Every occurrence represents one database individual and displays the same stable publication ID. |
| Repeated individuals | FIXED | The same person may appear in multiple charts or positions without creating another individual record or publication ID. |
| Core contents | FIXED | A person box supports name, publication ID, birth information, and death information when available. |
| Font | CONFIGURABLE | The book/theme determines the Arabic font and associated typography. |
| Colors | CONFIGURABLE | The theme determines box, text, border, and related colors. |
| Dimensions | CONFIGURABLE | Box dimensions are established by the publication design, subject to the fixed minimums. |
| Placement | AUTOMATIC | The layout engine determines box position while respecting all fixed rules. |

### Principle

Person boxes are fundamental visual elements of the family chart. The layout engine must adapt the chart around the boxes rather than remove or excessively shrink boxes to force a family onto a page.

Box dimensions must remain consistent within a chart. Different chart layouts may use different approved dimensions when required by page size, orientation, or family complexity.

## Section 2 — Relationship and Connecting-Line Rules

| Rule | Type | Requirement |
|---|---|---|
| Relationship accuracy | FIXED | Connecting lines must represent the genealogical relationships stored in the database without ambiguity. |
| Box avoidance | FIXED | Relationship lines and spines must never cross through an individual box. |
| False relationship avoidance | FIXED | Line routing must not visually suggest a parent-child or spouse relationship that does not exist. |
| Child spine | FIXED | Children belonging to the same family are connected through a common family spine. |
| Direct spine origin | FIXED | Where practical, the child spine should originate directly from the central family connection toward the child row rather than first travelling unnecessarily left or right. |
| Male/female distinction | FIXED | The connection convention for male and female children must be visually distinguishable according to the approved chart notation. |
| Line intersections | FIXED | Unnecessary crossings between relationship lines must be avoided. |
| Box connection points | FIXED | Relationship lines connect to defined connection points on person boxes rather than arbitrary positions. |
| Line style | CONFIGURABLE | Line weight, stroke style, and related visual properties are controlled by the publication theme. |
| Relationship notation | CONFIGURABLE | The approved visual convention for distinguishing relationship types may be selected as part of the chart design. |
| Routing | AUTOMATIC | The layout engine determines the exact path of connecting lines while respecting all fixed relationship and routing rules. |
| Spacing | AUTOMATIC | The layout engine determines the spacing required around spines and connectors to maintain clarity. |

### Principle

Relationship lines are semantic elements, not decoration. Their geometry must never create a misleading genealogical interpretation.

The layout engine may alter routing and spacing to obtain an elegant and efficient chart, but genealogical meaning and the approved connection conventions must remain invariant.
## Section 3 — Page and Chart Layout Rules

| Rule | Type | Requirement |
|---|---|---|
| Page integrity | FIXED | A family chart must remain visually coherent and must not be arbitrarily split merely to force it into available page space. |
| Box constraints | FIXED | Page fitting must never violate the approved person-box dimensions, minimum spacing, or relationship-line rules. |
| Readability | FIXED | Layout decisions must preserve readable text, clear relationships, and sufficient visual separation between individuals. |
| Consistent page geometry | FIXED | Every generated page must use one of the publication's approved page sizes, margins, bleed, and safe-area definitions. |
| No arbitrary scaling | FIXED | A complete chart must not be uniformly reduced below approved readability and box-size limits simply to make it fit. |
| Visual balance | FIXED | Layout should avoid unnecessarily large empty areas or visibly congested regions when a better valid arrangement exists. |
| Orientation | AUTOMATIC | The layout engine may select portrait or landscape according to the structure of the family and expected space utilization. |
| Layout direction | AUTOMATIC | The engine may select the appropriate chart direction according to page orientation and family structure. Landscape pages will normally favor horizontal use of the available width when this produces a better layout. |
| Child arrangement | AUTOMATIC | The engine determines the number and arrangement of child rows required to satisfy spacing and connection constraints. |
| Family placement | AUTOMATIC | The engine determines how many family charts can appropriately occupy a page without compromising readability or visual balance. |
| Spacing | AUTOMATIC | Horizontal and vertical spacing may be adjusted within approved limits to achieve an efficient and balanced composition. |
| Layout selection | AUTOMATIC | Where several valid layouts exist, the engine should compare them and select the layout that provides the best combination of readability, compactness, and visual balance. |
| Page size | CONFIGURABLE | The publication configuration determines the permitted physical page size or sizes. |
| Allowed orientations | CONFIGURABLE | The publication configuration determines whether portrait, landscape, or both orientations may be used. |
| Margins and safe area | CONFIGURABLE | Publication design determines margins, safe areas, and related page-space constraints. |
| Density limits | CONFIGURABLE | Minimum spacing and other approved density limits are defined by the publication design and enforced by the layout engine. |

### Principle

The layout engine must fit the chart to the page by choosing an appropriate arrangement, not by sacrificing the visual and semantic rules of the family chart.

Page orientation, chart direction, spacing, child arrangement, and page utilization are therefore layout decisions that may vary automatically from one family to another.

The objective is not to maximize the amount of content on every page. The objective is to select the most elegant valid layout while using the available page space efficiently.

## Section 4 — Individual Identity and Repetition Rules

| Rule | Type | Requirement |
|---|---|---|
| Unique identity | FIXED | Each real individual is represented by one authoritative individual record in the database. |
| Publication ID | FIXED | Each individual is assigned one stable publication ID used throughout the family book. |
| GEDCOM ID | FIXED | The original GEDCOM identifier is retained for source traceability but is not the publication identity. |
| Repeated occurrence | FIXED | An individual may appear in multiple charts or multiple positions when genealogically required. |
| Same identity | FIXED | Every printed occurrence of the same individual must retain the same publication ID and refer to the same database individual. |
| Multiple marriages | FIXED | An individual may appear separately with each spouse or family relationship when this provides a clearer chart. |
| Reconnecting branches | FIXED | When genealogical branches reconnect, an individual may be printed again rather than forcing the chart into a single physical occurrence. |
| No database duplication | FIXED | Repeated printed occurrences must never create duplicate individual records in the database. |
| Consistent information | FIXED | Repeated occurrences must derive their genealogical information from the same authoritative individual record. |
| Occurrence tracking | FIXED | The publication model must distinguish an individual identity from each printed occurrence of that individual. |
| Occurrence placement | AUTOMATIC | The layout engine determines where repeated occurrences are required to produce a clear and valid chart. |

### Principle

Individual identity and printed occurrence are separate concepts.

An individual exists once in the database but may appear as many times as necessary in the family book. Every occurrence represents the same person and carries the same stable publication ID.

This allows multiple marriages, reconnecting branches, and repeated appearances across family charts to be represented clearly without duplicating genealogical identities.
## Section 5 — Publication Rendering and Print Rules

| Rule | Type | Requirement |
|---|---|---|
| Automated production | FIXED | The complete publication must be generated automatically without requiring manual editing or finishing in desktop publishing software. |
| Publication representation | FIXED | The publication layer uses HTML/CSS/SVG or an equivalent renderer-independent representation suitable for professional paged output. |
| Vector charts | FIXED | Family charts, relationship lines, boxes, and suitable graphical elements must remain vector content in the final PDF. |
| Arabic typography | FIXED | The rendering pipeline must provide correct Arabic shaping, RTL direction, bidirectional text handling, wrapping, and punctuation. |
| Text preservation | FIXED | Arabic and other textual content must remain real searchable/selectable text in the final PDF wherever technically appropriate. |
| Font embedding | FIXED | All fonts used by the publication must be embedded in the final press PDF. |
| Physical geometry | FIXED | The generated PDF must preserve the exact configured physical page dimensions and required page geometry. |
| Press output | FIXED | Final production output must support PDF/X-4 suitable for professional print exchange. |
| Output intent | FIXED | PDF/X output must contain the required ICC OutputIntent. |
| Printer profile | CONFIGURABLE | The ICC/output profile is selected according to the requirements of the printing press, printing process, and paper. |
| Bleed | CONFIGURABLE | Bleed dimensions are defined by the publication/printing configuration and applied where required. |
| Image quality | FIXED | Raster images, when used, must satisfy the configured minimum effective print resolution. |
| Color theme | CONFIGURABLE | Publication colors are controlled by the selected book theme, subject to the active print/color profile. |
| Fonts | CONFIGURABLE | The publication theme determines the approved fonts and typography settings. |
| Renderer | CONFIGURABLE | A professional renderer is selected through the publication system rather than being embedded into genealogy or layout logic. |
| Renderer independence | FIXED | Genealogy, chart layout, and publication-generation logic must not depend directly on the implementation details of a specific rendering product. |
| Reference renderer | CONFIGURABLE | Prince is the initially validated reference renderer but must remain replaceable by another renderer satisfying the same interface and output requirements. |
| Preflight | FIXED | Final production output must be capable of validation against PDF/X-4 and any additional requirements supplied by the selected printing press. |

### Principle

The application is responsible for genealogy, chart construction, layout, book structure, design configuration, and publication content.

A professional rendering engine is responsible for converting the generated publication representation into the final press-ready PDF.

The production workflow must remain automatic:

GEDCOM → Database → Publication Model → HTML/CSS/SVG → Professional Renderer → PDF/X-4 → Press

No manual desktop-publishing stage is required between generation and printing.

The renderer is a replaceable infrastructure component. Prince 16.2 has been validated on Ubuntu 24.04 as the reference implementation, including Arabic/RTL rendering, SVG/vector preservation, embedded fonts, and PDF/X-4 generation.

The ICC profile used during feasibility testing is not a production default. The final output profile and any additional preflight requirements must be determined by the selected printing press and production conditions.

## Section 6 — Book Structure and Index Rules

| Rule | Type | Requirement |
|---|---|---|
| Book composition | FIXED | The family book consists primarily of generated family charts followed by an individual index. |
| Chart identity | FIXED | Every family chart must have a stable chart identifier that can be referenced from the index. |
| Page numbering | FIXED | Final page numbers are assigned during publication generation and must remain consistent with the index. |
| Individual index | FIXED | Every individual included in the published genealogy must be represented in the individual index. |
| Index reference | FIXED | Each index entry must identify where the individual can be found in the family charts. |
| Multiple occurrences | FIXED | When an individual appears in more than one relevant chart or location, the index may contain multiple references for that individual. |
| Publication ID | FIXED | The individual's stable publication ID must be available to distinguish individuals with identical or similar names. |
| Name sorting | CONFIGURABLE | The publication configuration determines the approved Arabic name-sorting convention used by the index. |
| Index contents | CONFIGURABLE | The publication design determines which additional identifying information, such as birth/death dates or publication ID, appears beside the name. |
| Front matter | CONFIGURABLE | Cover, title page, introduction, acknowledgements, explanatory pages, and similar front matter may be included according to the publication configuration. |
| Back matter | CONFIGURABLE | Additional material may be included after the charts where required, with the individual index forming part of the defined book structure. |
| Chart ordering | CONFIGURABLE | The publication configuration determines the genealogical or organizational rule used to order family charts in the book. |
| Index generation | AUTOMATIC | The individual index and its chart/page references are generated automatically from the final publication structure. |
| Page references | AUTOMATIC | Page references are resolved after pagination so that the generated index corresponds to the actual final PDF pages. |

### Principle

The family book is a navigable genealogical publication, not merely a sequence of diagrams.

Each individual must be easy to locate through the index, including individuals who appear in multiple family charts because of marriages, reconnecting branches, or other genealogical relationships.

The index must therefore be generated from the final publication model rather than maintained manually.

The exact front matter, chart ordering, index presentation, and optional back matter are publication-design decisions and do not alter the underlying genealogical model.
