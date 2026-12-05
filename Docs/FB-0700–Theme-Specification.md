# 0700 – Theme Specification

## Purpose

This document defines the configurable visual properties of the family book.

A Theme determines the visual appearance and physical presentation constraints of the publication.

A Theme shall not modify the genealogy, determine genealogical relationships, or replace the automatic chart-generation logic.

---

# Chapter 1 – Theme Architecture and Scope

## TH-001 Theme Purpose

A Theme defines the visual design system used throughout the family book.

The Theme provides consistent publication rules for:

- Page geometry.
- Person boxes.
- Typography.
- Colors.
- Relationship lines.
- Spacing.
- Other visual presentation properties.

---

## TH-002 Separation of Responsibilities

The Theme shall define visual properties and permitted layout constraints.

The Theme shall not determine:

- Which individuals belong to a chart.
- Genealogical relationships.
- Child ordering.
- Whether an individual must be repeated.
- Actual person-box coordinates.
- Actual connector routes.
- Number of child rows.
- Number of pages required by a chart.

These decisions belong to the genealogy and chart-generation systems.

---

## TH-003 Theme Structure

A Theme shall contain configuration for the following major areas:

1. Page Geometry
2. Person Boxes
3. Typography
4. Relationship Lines
5. Spacing
6. Colors
7. Publication Elements

Additional theme areas may be introduced where required by future publication features.

---

## TH-004 Units

Physical publication dimensions shall be defined using physical units.

Examples include:

- Millimetres.
- Points where appropriate for typography and line weights.

Theme definitions shall not depend on screen-oriented units such as pixels for physical publication geometry.

---

## TH-005 Theme Identity

Every Theme shall have:

- Theme ID.
- Theme Name.
- Theme Version.

The Theme Version shall allow changes to a theme definition to be identified and reproduced.

---

## TH-006 Theme Consistency

The active Theme shall be applied consistently throughout a generated publication.

Equivalent publication objects shall use equivalent theme rules unless an explicitly defined variant applies.

The chart generator shall not arbitrarily alter visual styling to make a difficult chart fit.

---

## TH-007 Theme Constraints

A Theme may define minimum, maximum, or preferred values used by the automatic layout engine.

For example:

- Preferred person-box width.
- Minimum person-box width.
- Preferred horizontal spacing.
- Minimum horizontal spacing.
- Preferred generation spacing.
- Minimum generation spacing.

The chart generator may vary configurable dimensions only within the limits explicitly permitted by the Theme.

---

## TH-008 Fixed and Flexible Properties

Theme properties may be classified as:

### Fixed

A value that shall remain unchanged during automatic layout.

Example:

> Border thickness = 0.5 pt

### Flexible

A value that the layout engine may adjust within an approved range.

Example:

> Horizontal spacing = preferred 8 mm, minimum 5 mm

The Theme Specification shall explicitly identify which properties are fixed and which are flexible.

---

## TH-009 Theme Independence

A Theme shall describe the required publication appearance independently of the rendering technology.

Theme definitions shall not contain renderer-specific instructions such as:

- CSS selectors.
- HTML elements.
- SVG paths.
- Prince-specific commands.

The renderer implementation shall translate Theme properties into the representation required by the selected renderer.

---

## TH-010 Genealogy Independence

Changing a Theme shall never modify:

- Persons.
- Families.
- Family-child relationships.
- Publication IDs.
- GEDCOM traceability information.

A genealogy may therefore be regenerated using a different Theme without altering its authoritative data.

---

## TH-011 Reproducibility

A Theme and its version shall contain sufficient information to reproduce the intended visual design of a publication.

Generating the same publication using the same genealogy, Theme version, and publication configuration should produce an equivalent visual result.

---

## Design Principle

A Theme defines the visual language and permitted physical constraints of the family book.

The Theme tells the layout engine **what visual rules it must respect**.

The layout engine determines **where publication objects are placed**.

The renderer determines **how those objects are expressed in the final output**.

# Chapter 2 – Page Geometry

## TH-012 Physical Page Size

The Theme shall define the physical page size used by the publication.

Page dimensions shall be expressed in millimetres.

Examples may include:

- A4
- A3
- Custom publication dimensions

The page size is a publication design property and shall not be changed automatically by the chart-generation engine.

---

## TH-013 Page Orientation

The Theme shall define the permitted page orientations.

Permitted values may include:

- Portrait only
- Landscape only
- Portrait and landscape

Where both orientations are permitted, the chart-generation engine shall automatically select the orientation that produces the best valid layout for each family chart.

Orientation selection is therefore a layout decision within the limits established by the Theme.

---

## TH-014 Mixed Orientation

A publication may contain both portrait and landscape chart pages when the active Theme permits both orientations.

The use of different orientations shall not change:

- Physical page size.
- Theme identity.
- Typography.
- Person-box styling.
- Relationship-line styling.
- Other publication design rules.

Mixed orientation exists to allow the chart-generation engine to use the available page area efficiently.

---

## TH-015 Page Margins

The Theme shall define the minimum margins between publication content and the physical page boundaries.

Margins may be defined independently for:

- Top
- Bottom
- Inner
- Outer

The use of inner and outer margins shall allow the publication to accommodate book binding.

The chart-generation engine shall not place chart content outside the permitted content area.

---

## TH-016 Binding Allowance

The Theme may define additional space required for the binding edge of the publication.

The binding allowance may differ between left-hand and right-hand pages.

The publication system shall account for this allowance when calculating the available chart area.

---

## TH-017 Bleed

The Theme shall define the required bleed where publication elements extend to the physical edge of the finished page.

Bleed shall be expressed in millimetres.

Chart content that is not intended to extend to the page edge shall remain within the defined safe/content area.

The final bleed requirement may be adjusted according to the requirements of the selected printing press.

---

## TH-018 Safe Area

The Theme may define a safe area inside the printable page boundaries.

Critical publication content shall remain within the safe area.

Critical content includes:

- Person boxes.
- Person names.
- Publication IDs.
- Birth and death dates.
- Relationship information.
- Chart identifiers.
- Page numbers.

Decorative elements may extend beyond the safe area where permitted by the publication design.

---

## TH-019 Available Chart Area

The available chart area shall be calculated from:

Physical Page
    minus Margins
    minus Binding Allowance
    minus Reserved Publication Areas

The resulting area defines the maximum space available to the chart-generation engine on that page.

Bleed shall not be treated as additional usable chart area.

---

## TH-020 Reserved Page Areas

The Theme may reserve areas of the page for publication elements such as:

- Headers.
- Footers.
- Page numbers.
- Chart identifiers.
- Running titles.

Reserved areas shall not be available for automatic chart placement.

---

## TH-021 Facing Pages

Where the publication is designed as a bound book, the Theme may distinguish between:

- Left-hand pages.
- Right-hand pages.

This distinction may affect:

- Inner and outer margins.
- Headers and footers.
- Page-number position.
- Other page-edge publication elements.

The genealogy and chart structure shall remain unaffected.

---

## TH-022 Page Geometry Invariance

Automatic layout shall not:

- Change the physical page size.
- Reduce required margins below their configured minimum.
- Use bleed as chart-placement space.
- Ignore binding allowances.
- Place critical content outside the safe area.

If a chart cannot fit within the permitted geometry, the layout engine shall select another permitted layout or allocate additional pages.

---

## TH-023 Print Production Parameters

The Theme may define default print-production parameters such as:

- Bleed.
- Safe area.
- Physical page dimensions.

Press-specific requirements, including the final ICC output profile and additional preflight requirements, shall remain part of the Press Output Specification.

---

## Design Principle

The Theme defines the physical canvas available to the publication.

The chart-generation engine shall adapt the chart to that canvas rather than altering the physical publication constraints to accommodate the chart.
# Chapter 3 – Person Box Specification

## TH-024 Purpose

A Person Box is the standard visual representation of one printed occurrence of an individual within a family chart.

Person Boxes shall provide a consistent visual identity throughout the publication while allowing controlled customization through the active Theme.

---

## TH-025 Mandatory Presence

**Classification: SYSTEM-FIXED**

Every displayed individual shall be represented by a visible Person Box.

The chart-generation engine shall not:

- Remove a Person Box to save space.
- Replace a Person Box with text alone.
- Collapse a Person Box because a chart is crowded.
- Hide information required by the publication specification merely to make a chart fit.

Where insufficient space exists, the layout engine shall select another valid arrangement, orientation, or additional page.

---

## TH-026 Person Box Content

**Classification: SYSTEM-FIXED**

A Person Box shall support the display of:

- Person name.
- Publication ID.
- Birth date, when available.
- Death date, when available.

The absence of an optional date shall not require an empty placeholder to be displayed.

Additional content shall not be introduced into Person Boxes unless explicitly added to the publication requirements.

---

## TH-027 Preferred Dimensions

**Classification: USER-CONFIGURABLE**

The Theme shall define the preferred physical dimensions of a Person Box.

Properties shall include:

- Preferred width.
- Preferred height.

Dimensions shall be expressed in millimetres.

Example:

    Preferred width: 45 mm
    Preferred height: 22 mm

The actual default values shall be determined when the publication design is finalized.

---

## TH-028 Minimum Dimensions

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme may define:

- Minimum width.
- Minimum height.

The automatic layout engine may reduce a Person Box from its preferred dimensions only when the Theme explicitly permits flexible dimensions.

A Person Box shall never be reduced below the configured minimum dimensions.

The system shall enforce these minimums regardless of available page space.

---

## TH-029 Box Dimension Consistency

**Classification: SYSTEM-FIXED**

Person Boxes belonging to the same family chart shall use consistent dimensions unless an explicitly defined Person Box variant applies.

The layout engine shall not independently resize individual boxes merely because one person has a longer or shorter name.

A long name therefore shall not produce a wider box than neighbouring individuals solely to accommodate that name.

---

## TH-030 Long Names

**Classification: SYSTEM-FIXED**

Person names that exceed the available line width shall wrap within the Person Box.

A long name shall not:

- Extend outside the box.
- Cause the box to overlap another publication object.
- Automatically reduce the box below its permitted minimum dimensions.
- Be truncated without an explicitly defined publication rule.

Arabic shaping and RTL behaviour shall remain correct after wrapping.

---

## TH-031 Box Padding

**Classification: USER-CONFIGURABLE**

The Theme shall define internal padding between the Person Box boundary and its textual content.

Padding may include:

- Horizontal padding.
- Vertical padding.

Padding shall be expressed using physical units.

The configured padding shall be considered when determining the usable text area of the Person Box.

---

## TH-032 Border

**Classification: USER-CONFIGURABLE**

The Theme may define Person Box border properties including:

- Border presence.
- Border thickness.
- Border style.
- Border color.
- Corner treatment.

Border thickness shall use an appropriate physical print unit such as points.

---

## TH-033 Background

**Classification: USER-CONFIGURABLE**

The Theme may define:

- Person Box background color.
- No background fill.
- Approved Person Box variants where required by the publication design.

Background styling shall not reduce text readability.

---

## TH-034 Content Alignment

**Classification: USER-CONFIGURABLE**

The Theme shall define the approved alignment of textual content within Person Boxes.

The configuration may distinguish between:

- Person name.
- Birth and death information.
- Publication ID.

Arabic content shall respect RTL presentation requirements regardless of visual alignment.

---

## TH-035 Internal Content Hierarchy

**Classification: USER-CONFIGURABLE**

The Theme may define the visual hierarchy of information within the Person Box.

For example:

    Person Name
    Birth – Death
    Publication ID

The Theme may control typography and spacing between these elements.

The Theme shall not remove mandatory Person Box information defined by the publication requirements.

---

## TH-036 Connection Points

**Classification: SYSTEM-FIXED**

Person Boxes shall expose defined logical connection points for relationship-line routing.

Connection points may include positions such as:

- Top center.
- Bottom center.
- Left center.
- Right center.

The exact connection point used for a relationship shall be determined by the chart-generation engine according to the approved routing rules.

Relationship lines shall connect to defined connection points rather than arbitrary positions on the box boundary.

---

## TH-037 Person Box Position

**Classification: AUTOMATIC**

The Theme shall not define the absolute position of individual Person Boxes.

The chart-generation engine shall determine:

- Horizontal position.
- Vertical position.
- Row placement.
- Page placement.

These decisions shall respect the dimensions, spacing, page geometry, and other constraints established by the Theme.

---

## TH-038 Repeated Individuals

**Classification: SYSTEM-FIXED**

Repeated printed occurrences of the same Person shall use the same standard Person Box design and Publication ID.

The visual design shall not imply that a repeated occurrence represents a different individual.

Any future visual indication that an individual appears elsewhere in the publication shall be explicitly defined as a publication feature rather than inferred by the layout engine.

---

## TH-039 Readability Protection

**Classification: SYSTEM-FIXED**

The automatic layout engine shall not solve space constraints by making Person Box content unreadable.

In particular, it shall not arbitrarily:

- Reduce font sizes.
- Remove required information.
- Reduce padding below permitted limits.
- Reduce box dimensions below permitted limits.
- Compress text horizontally.
- Crop textual content.

Where the chart cannot fit while satisfying the Theme constraints, additional layout space or pages shall be used.

---

## TH-040 Configuration Validation

The application shall validate Person Box configuration before accepting a Theme.

Invalid configurations shall include conditions such as:

- Minimum width greater than preferred width.
- Minimum height greater than preferred height.
- Negative padding.
- Border dimensions incompatible with the available box area.
- Configuration that leaves insufficient usable space for mandatory Person Box content.

The configuration interface should prevent invalid combinations where practical.

---

## Person Box Property Classification

| Property / Behaviour | Classification |
|---|---|
| Person Box must exist | SYSTEM-FIXED |
| Required content | SYSTEM-FIXED |
| Preferred width | USER-CONFIGURABLE |
| Preferred height | USER-CONFIGURABLE |
| Minimum width | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Minimum height | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Individual box position | AUTOMATIC |
| Long-name wrapping | SYSTEM-FIXED |
| Padding | USER-CONFIGURABLE |
| Border | USER-CONFIGURABLE |
| Background | USER-CONFIGURABLE |
| Content alignment | USER-CONFIGURABLE |
| Individual arbitrary resizing | PROHIBITED |
| Font shrinking to force fit | PROHIBITED |
| Box removal to force fit | PROHIBITED |

---

## Design Principle

The Person Box is a stable visual building block of the family chart.

The Theme may determine how the box looks and define the physical limits within which it may operate.

The chart-generation engine determines where the box is placed.

Neither the Theme nor the layout engine may sacrifice Person Box integrity merely to make a family chart occupy less space.

# Chapter 4 – Typography

## TH-041 Purpose

Typography defines how textual information is presented throughout the family book.

The typography system shall support Arabic-first publication while also correctly handling Latin text, numbers, dates, and mixed-direction content.

Typography shall prioritize readability, consistency, and professional print quality.

---

## TH-042 Arabic Support

**Classification: SYSTEM-FIXED**

The publication system shall support correct Arabic typography.

This includes:

- Arabic character shaping.
- Right-to-left text direction.
- Bidirectional text handling.
- Arabic punctuation.
- Arabic combined with Latin characters.
- Arabic combined with numbers.
- Correct line wrapping.
- Searchable and selectable Arabic text in the final PDF.

Arabic text shall not be converted to raster images merely to achieve correct visual rendering.

---

## TH-043 Primary Arabic Font

**Classification: USER-CONFIGURABLE**

The Theme shall define the primary Arabic typeface used by the publication.

The selected font shall:

- Support the required Arabic characters.
- Support correct Arabic shaping.
- Be suitable for print publication.
- Permit embedding in the final PDF.
- Have licensing terms compatible with the intended publication.

---

## TH-044 Latin Font

**Classification: USER-CONFIGURABLE**

The Theme may define a separate font for Latin text and numbers.

Where no separate Latin font is specified, the primary publication font may be used if it provides suitable Latin and numeric glyphs.

The selected Arabic and Latin fonts should form a visually compatible combination.

---

## TH-045 Person Name Typography

**Classification: USER-CONFIGURABLE**

The Theme shall define typography for person names.

Configurable properties may include:

- Font family.
- Font size.
- Font weight.
- Line height.
- Text alignment.

Person names shall normally receive the strongest visual emphasis within a Person Box.

---

## TH-046 Birth and Death Typography

**Classification: USER-CONFIGURABLE**

The Theme shall define typography for birth and death information.

Configurable properties may include:

- Font family.
- Font size.
- Font weight.
- Line height.
- Text alignment.

Birth and death information should remain visually subordinate to the person's name while remaining clearly readable.

---

## TH-047 Publication ID Typography

**Classification: USER-CONFIGURABLE**

The Theme shall define typography for Publication IDs.

The Publication ID shall remain clearly legible while normally receiving less visual emphasis than the person's name.

Latin letters, numbers, and separators used within Publication IDs shall retain their correct logical order when displayed inside RTL content.

---

## TH-048 Minimum Font Sizes

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme may define minimum permitted font sizes for:

- Person names.
- Birth and death information.
- Publication IDs.
- Index entries.
- Other publication text.

The automatic layout engine shall not reduce text below these minimum sizes to make a chart fit.

---

## TH-049 Automatic Font Reduction

**Classification: PROHIBITED BY DEFAULT**

The chart-generation engine shall not arbitrarily reduce font size on individual Person Boxes because their content is longer than neighbouring boxes.

Long content shall first be handled through approved mechanisms such as:

- Line wrapping.
- Permitted box dimensions.
- Approved layout alternatives.

If automatic font-size variation is ever introduced, it shall require an explicit Theme rule with defined minimum limits.

---

## TH-050 Line Height

**Classification: USER-CONFIGURABLE**

The Theme shall define suitable line-height values for each textual class.

Line height shall provide sufficient separation for Arabic marks and prevent adjacent lines from visually colliding.

---

## TH-051 Text Wrapping

**Classification: SYSTEM-FIXED**

Text shall wrap within its permitted content area when necessary.

Wrapping shall preserve:

- Correct Arabic shaping.
- Correct RTL direction.
- Complete words where practical.
- Readability.
- Person Box boundaries.

Text shall not overflow into adjacent Person Boxes or relationship-line areas.

---

## TH-052 Mixed-Direction Text

**Classification: SYSTEM-FIXED**

The typography system shall correctly handle content containing both RTL and LTR elements.

Examples include:

    سيف بن حمود بن احمد
    P-001274
    1948

and combinations of these elements within the same Person Box.

Publication IDs and numerical values shall retain their intended character order.

---

## TH-053 Historical Date Presentation

**Classification: USER-CONFIGURABLE**

The Theme may define the visual presentation of historical dates.

The publication configuration may determine whether dates are displayed as:

- Original source date.
- Gregorian representation.
- Hijri representation.
- Gregorian and Hijri representations together.

Typography may distinguish between the two calendar representations where both are displayed.

The Theme shall not alter the authoritative historical date stored in the genealogy.

---

## TH-054 Missing Dates

**Classification: SYSTEM-FIXED**

The absence of a birth or death date shall not require artificial text or placeholder values.

The Theme may define how spacing is handled when one or both dates are unavailable.

Missing information shall not be represented as invented information.

---

## TH-055 Text Color

**Classification: USER-CONFIGURABLE**

The Theme shall define text colors for the supported textual classes.

Text colors shall maintain sufficient visual contrast against the configured background.

Print-production color conversion shall remain the responsibility of the rendering and press-output stages.

---

## TH-056 Font Embedding

**Classification: SYSTEM-FIXED**

All fonts required by the publication shall be capable of being embedded in the final PDF.

The production pipeline shall embed all fonts used in the press-ready output.

A Theme requiring a font that cannot legally or technically be embedded shall not be considered valid for press-ready production.

---

## TH-057 Font Substitution

**Classification: SYSTEM-FIXED**

Silent font substitution shall not be permitted in final production output.

If a required Theme font is unavailable, publication generation shall report the condition rather than silently replacing the font with another typeface.

---

## TH-058 Typography Consistency

**Classification: SYSTEM-FIXED**

Equivalent textual elements shall use consistent typography throughout the publication.

The layout engine shall not independently change typography for individual charts merely to solve layout problems.

---

## TH-059 Typography and Layout Measurement

**Classification: SYSTEM-FIXED**

The chart-generation process shall calculate text fit using the actual typography defined by the effective Theme.

Text dimensions shall not be estimated using unrelated substitute fonts or arbitrary character counts where accurate font metrics are available.

This ensures that layout validation corresponds to the typography that will actually be rendered.

---

## TH-060 Typography Validation

The application shall validate typography configuration before production rendering.

Validation shall include, where applicable:

- Required font availability.
- Arabic character coverage.
- Font embedding capability.
- Valid font sizes.
- Minimum font-size constraints.
- Valid line-height values.
- Compatibility with mandatory Person Box content.

Invalid typography configuration shall be reported before final publication generation.

---

## Typography Property Classification

| Property / Behaviour | Classification |
|---|---|
| Correct Arabic shaping | SYSTEM-FIXED |
| RTL support | SYSTEM-FIXED |
| Mixed RTL/LTR handling | SYSTEM-FIXED |
| Primary Arabic font | USER-CONFIGURABLE |
| Latin font | USER-CONFIGURABLE |
| Name font size | USER-CONFIGURABLE |
| Date font size | USER-CONFIGURABLE |
| Publication ID font size | USER-CONFIGURABLE |
| Minimum font sizes | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Line height | USER-CONFIGURABLE |
| Text alignment | USER-CONFIGURABLE |
| Historical date presentation | USER-CONFIGURABLE |
| Text color | USER-CONFIGURABLE |
| Long-name wrapping | SYSTEM-FIXED |
| Arbitrary per-person font shrinking | PROHIBITED |
| Silent font substitution | PROHIBITED |
| Font embedding in final PDF | SYSTEM-FIXED |
| Person-box position | AUTOMATIC |

---

## Design Principle

Typography is part of the publication design and shall not be used as an emergency mechanism for solving layout problems.

The Theme determines the approved typographic system.

The layout engine works within that system.

The renderer shall faithfully reproduce it in the final publication.

# Chapter 5 – Relationship Lines and Connectors

## TH-061 Purpose

Relationship lines visually communicate the genealogical relationships between Person Boxes.

The Theme shall define the visual characteristics and permitted spacing of relationship lines.

The chart-generation engine shall determine their actual geometry and routing.

---

## TH-062 Relationship Line Types

**Classification: SYSTEM-FIXED**

The publication system shall support the relationship-line structures required to represent:

- Parent pairs.
- Parent-to-child relationships.
- Sibling groups.
- Multiple family units involving the same Person.

The Theme shall not change the genealogical meaning of a relationship line.

---

## TH-063 Parent Relationship Line

**Classification: SYSTEM-FIXED GEOMETRY / USER-CONFIGURABLE APPEARANCE**

Where both parents are represented, their Person Boxes shall be visually associated by the approved parent relationship structure.

The chart-generation engine determines:

- Which Person Boxes are connected.
- The connection points used.
- The length and position of the connection.

The Theme may determine:

- Line thickness.
- Line style.
- Line color.
- Approved corner treatment.

---

## TH-064 Child Spine

**Classification: SYSTEM-FIXED GEOMETRY / USER-CONFIGURABLE APPEARANCE**

A family with children shall use a common child spine to represent the relationship between the parental unit and its children.

The spine shall originate from the logical center of the parental relationship structure where both parents are present.

Where only one parent is present, the spine shall originate from the appropriate connection point of that parent's Person Box.

The child spine shall descend toward the child generation using the shortest clear route permitted by the layout.

---

## TH-065 Direct Spine Preference

**Classification: AUTOMATIC WITH SYSTEM RULE**

Where sufficient clear space exists, the central child spine should descend directly toward the child generation.

The chart-generation engine should avoid unnecessary horizontal movement of the central spine.

Additional routing shall be introduced only where required to:

- Avoid Person Boxes.
- Avoid ambiguous relationship lines.
- Accommodate complex family structures.
- Preserve minimum spacing requirements.

---

## TH-066 Sibling Distribution Line

**Classification: SYSTEM-FIXED GEOMETRY / USER-CONFIGURABLE APPEARANCE**

Where a family contains multiple children, the child spine may connect to a horizontal sibling distribution line.

Individual child connectors shall originate from this distribution structure.

The chart-generation engine shall calculate its required width and position from the locations of the children.

---

## TH-067 Individual Child Connectors

**Classification: SYSTEM-FIXED**

Each child shall have an unambiguous visual connection to the Family to which that child belongs.

A child connector shall terminate at a defined connection point on the child's Person Box.

The routing shall not visually imply a relationship with an adjacent child or Family.

---

## TH-068 Connection Points

**Classification: SYSTEM-FIXED**

Relationship lines shall connect to defined logical connection points on Person Boxes.

The chart-generation engine shall select the appropriate connection point according to:

- Relationship type.
- Person position.
- Family structure.
- Routing requirements.

The Theme may influence the visual treatment of connection points but shall not redefine the genealogy.

---

## TH-069 Line Thickness

**Classification: USER-CONFIGURABLE**

The Theme shall define relationship-line thickness using a physical print unit such as points.

Line thickness shall remain sufficient for reliable printed reproduction.

The Theme may define different approved thicknesses for different relationship-line classes where required by the publication design.

---

## TH-070 Line Style

**Classification: USER-CONFIGURABLE**

The Theme may define approved line styles such as:

- Solid.
- Dashed.
- Other explicitly supported styles.

Different styles shall not be used to imply genealogical meanings that are not defined by the application.

---

## TH-071 Line Color

**Classification: USER-CONFIGURABLE**

The Theme shall define relationship-line colors.

Colors shall provide sufficient contrast against the page background and other publication elements.

Final print color handling remains the responsibility of the rendering and press-output stages.

---

## TH-072 Corner Treatment

**Classification: USER-CONFIGURABLE**

The Theme may define the visual treatment of connector corners.

Supported treatments may include:

- Square/orthogonal corners.
- Rounded corners.

The selected corner treatment shall not alter the logical route calculated by the chart-generation engine.

---

## TH-073 Orthogonal Routing

**Classification: SYSTEM-FIXED**

Relationship lines shall normally use orthogonal routing consisting of horizontal and vertical segments.

Diagonal relationship lines shall not be introduced unless explicitly supported by a future publication design.

Orthogonal routing provides consistent visual structure and simplifies interpretation of complex charts.

---

## TH-074 Minimum Line-to-Box Clearance

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme shall define the minimum permitted clearance between a relationship line and an unrelated Person Box.

The chart-generation engine shall enforce this clearance.

A relationship line shall never pass through an unrelated Person Box.

---

## TH-075 Minimum Parallel-Line Spacing

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme may define the minimum spacing between parallel relationship-line segments.

The layout engine shall maintain sufficient separation to prevent independent relationships from appearing as a single line.

---

## TH-076 Line Intersections

**Classification: AUTOMATIC**

The chart-generation engine shall avoid intersections between unrelated relationship lines wherever a valid alternative route exists.

Where an intersection cannot reasonably be avoided, the resulting geometry shall remain visually unambiguous.

The Theme shall not determine where intersections occur.

---

## TH-077 Relationship-Line Priority

**Classification: SYSTEM-FIXED**

Relationship-line routing shall prioritize:

1. Genealogical correctness.
2. Absence of ambiguity.
3. Avoidance of Person Boxes and text.
4. Minimum required clearances.
5. Reduction of intersections.
6. Shorter and simpler routes.

A shorter route shall not be selected if it reduces genealogical clarity.

---

## TH-078 Multiple Families

**Classification: AUTOMATIC**

Where one Person participates in multiple Families, each Family shall retain an independent relationship structure.

The chart-generation engine shall determine the geometry required to distinguish those Families clearly.

The Theme shall apply consistent visual rules to all such structures.

---

## TH-079 Sex-Based Visual Treatment

**Classification: OPTIONAL USER-CONFIGURABLE**

The Theme may define approved visual distinctions based on the sex of the Person where required by the publication design.

Such distinctions may affect approved visual elements associated with Person Boxes or relationship presentation.

Any sex-based distinction shall:

- Remain consistent throughout the publication.
- Supplement rather than replace the genealogy structure.
- Not be required in order to understand the relationship.

Where no distinction is configured, the same relationship-line styling shall be used.

---

## TH-080 Connector Scaling

**Classification: SYSTEM-FIXED**

Relationship-line thickness and visual characteristics shall not be automatically reduced merely because a chart is large.

The layout engine shall solve space constraints through layout and pagination rather than making relationship lines too thin for reliable print reproduction.

---

## TH-081 Connector Validation

Before a chart is approved for rendering, the system shall validate that:

- Every required relationship has a connector.
- No connector passes through a Person Box.
- Required line-to-box clearances are satisfied.
- Required parallel-line spacing is satisfied.
- Connector endpoints correspond to the intended Person Boxes.
- The resulting relationship structure is visually unambiguous.

---

## Relationship-Line Property Classification

| Property / Behaviour | Classification |
|---|---|
| Relationship meaning | SYSTEM-FIXED |
| Parent/child association | SYSTEM-FIXED |
| Actual connector route | AUTOMATIC |
| Central spine position | AUTOMATIC |
| Direct downward spine preference | AUTOMATIC / SYSTEM RULE |
| Connection points | SYSTEM-FIXED |
| Line thickness | USER-CONFIGURABLE |
| Line color | USER-CONFIGURABLE |
| Line style | USER-CONFIGURABLE |
| Corner treatment | USER-CONFIGURABLE |
| Minimum box clearance | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Parallel-line spacing | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Intersection avoidance | AUTOMATIC |
| Orthogonal routing | SYSTEM-FIXED |
| Sex-based visual distinction | OPTIONAL USER-CONFIGURABLE |
| Arbitrary thinning to make chart fit | PROHIBITED |

---

## Design Principle

Relationship lines encode genealogy through geometry.

The Chart Generator determines **where the lines go**.

The Theme determines **how the lines look**.

Visual styling shall never change, obscure, or invent the genealogical relationship represented by the connector.

# Chapter 6 – Spacing and Layout Constraints

## TH-082 Purpose

Spacing defines the physical separation between publication objects within a family chart.

The Theme shall define preferred and minimum spacing values.

The chart-generation engine may adjust spacing within the permitted ranges in order to produce an efficient and readable layout.

---

## TH-083 Preferred and Minimum Spacing

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

Where appropriate, a spacing property shall contain:

- Preferred value.
- Minimum permitted value.

For example:

    Preferred horizontal box spacing: 8 mm
    Minimum horizontal box spacing:   5 mm

The chart-generation engine should use the preferred value whenever practical.

The engine may reduce spacing toward the minimum value when required to improve chart fit.

The configured minimum shall never be violated.

---

## TH-084 Horizontal Person Box Spacing

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme shall define the horizontal spacing between adjacent Person Boxes.

The spacing shall be measured between the external boundaries of the boxes.

The Theme may define:

- Preferred horizontal spacing.
- Minimum horizontal spacing.

The chart-generation engine determines the actual spacing used within the permitted range.

---

## TH-085 Generation Spacing

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme shall define the vertical spacing between successive generations.

Generation spacing shall provide sufficient room for:

- Relationship lines.
- Child spines.
- Sibling distribution lines.
- Connector routing.
- Required line-to-box clearance.

The Theme may define:

- Preferred generation spacing.
- Minimum generation spacing.

---

## TH-086 Parent Pair Spacing

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme may define spacing specifically between the Person Boxes forming a parental pair.

This spacing may differ from the normal spacing between unrelated adjacent Person Boxes.

The configured spacing shall provide sufficient room for the approved parent relationship structure.

---

## TH-087 Family Group Separation

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme shall define the minimum visual separation between independent Family groups appearing within the same chart.

Family-group separation should normally be greater than ordinary Person Box spacing where required to prevent visual ambiguity.

The chart-generation engine may increase this spacing when necessary.

---

## TH-088 Relationship-Line Clearance

**Classification: USER-CONFIGURABLE WITH SYSTEM ENFORCEMENT**

The Theme shall define minimum clearance between relationship lines and unrelated publication objects.

Clearance requirements may apply to:

- Person Boxes.
- Text.
- Other relationship lines.
- Reserved page areas.

The chart-generation engine shall enforce these minimum clearances.

---

## TH-089 Page-Edge Clearance

**Classification: SYSTEM-FIXED FROM PAGE GEOMETRY**

Chart objects shall remain within the usable chart area defined by the Page Geometry rules.

Spacing optimization shall not use:

- Page margins.
- Binding allowance.
- Reserved header or footer areas.
- Bleed.

as additional chart space.

---

## TH-090 Spacing Compression

**Classification: AUTOMATIC**

The chart-generation engine may reduce flexible spacing values when required to improve chart fit.

Compression shall:

1. Begin from the preferred value.
2. Remain within the permitted range.
3. Never pass below the configured minimum.
4. Preserve all mandatory readability and routing requirements.

---

## TH-091 Spacing Expansion

**Classification: AUTOMATIC**

The chart-generation engine may increase spacing beyond preferred values when additional space improves:

- Relationship clarity.
- Family-group separation.
- Line routing.
- Visual balance.

Expansion shall not create unnecessary page usage when an equally clear and more compact valid layout exists.

---

## TH-092 Consistent Spacing

**Classification: AUTOMATIC WITH SYSTEM RULE**

Equivalent objects should use visually consistent spacing within the same chart.

The layout engine shall not produce arbitrary differences in spacing without a structural or layout reason.

Exact mathematical equality is not required where the genealogy structure requires different spacing.

---

## TH-093 Dense Families

**Classification: AUTOMATIC**

Where a Family contains more children than can fit in a single horizontal row while respecting all minimum constraints, the chart-generation engine shall select another permitted layout.

Possible solutions may include:

- Alternative child arrangement.
- Additional child rows.
- Landscape orientation where permitted.
- Multi-page continuation.

The engine shall not solve the condition by violating minimum Person Box or spacing constraints.

---

## TH-094 Multiple Child Rows

**Classification: AUTOMATIC**

Where the approved chart-generation rules permit multiple child rows, the chart-generation engine shall determine:

- Number of rows.
- Distribution of children between rows.
- Row spacing.
- Connector routing.

Child ordering and genealogical clarity shall be preserved.

The Theme may define minimum spacing constraints applicable to multiple-row layouts.

---

## TH-095 Whitespace

**Classification: AUTOMATIC**

Whitespace is permitted where it improves chart clarity.

The layout engine shall not attempt to eliminate all unused space.

Whitespace may be introduced to:

- Separate Family structures.
- Avoid ambiguous connectors.
- Balance a chart.
- Maintain readable generation boundaries.

Unnecessary whitespace should be minimized after mandatory layout requirements have been satisfied.

---

## TH-096 Constraint Priority

**Classification: SYSTEM-FIXED**

When available page space is insufficient, the layout engine shall resolve the condition in the following general order:

1. Use preferred dimensions and spacing where possible.
2. Optimize placement.
3. Reduce flexible spacing toward configured minimums.
4. Use permitted flexible Person Box dimensions where necessary.
5. Evaluate another permitted page orientation.
6. Use an approved alternative chart arrangement.
7. Allocate additional page space.

The engine shall not proceed beyond configured minimum constraints merely to avoid an additional page.

---

## TH-097 No Arbitrary Scaling

**Classification: PROHIBITED**

The completed chart shall not be uniformly scaled down as an image or graphical object merely to make it fit within the available page area.

Doing so could reduce:

- Font sizes.
- Line thickness.
- Person Box dimensions.
- Spacing.

below their approved publication limits.

Layout shall instead be recalculated using the Theme constraints.

---

## TH-098 Constraint Validation

Before a Theme is accepted, the application shall validate that its spacing configuration is internally consistent.

Examples of invalid configuration include:

- Minimum spacing greater than preferred spacing.
- Negative spacing.
- Generation spacing insufficient for mandatory connector geometry.
- Configurations that make required relationship clearances impossible.

Where practical, the Theme Configuration interface should prevent invalid values from being entered.

---

## Spacing Property Classification

| Property / Behaviour | Classification |
|---|---|
| Preferred horizontal box spacing | USER-CONFIGURABLE |
| Minimum horizontal box spacing | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Preferred generation spacing | USER-CONFIGURABLE |
| Minimum generation spacing | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Parent-pair spacing | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Family-group separation | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Relationship-line clearance | USER-CONFIGURABLE / SYSTEM-ENFORCED |
| Actual spacing used | AUTOMATIC |
| Spacing compression | AUTOMATIC |
| Spacing expansion | AUTOMATIC |
| Number of child rows | AUTOMATIC |
| Child distribution between rows | AUTOMATIC |
| Use of whitespace | AUTOMATIC |
| Use of margins as chart space | PROHIBITED |
| Scaling complete chart to force fit | PROHIBITED |
| Violation of configured minimums | PROHIBITED |

---

## Design Principle

Preferred spacing defines how the publication should ideally look.

Minimum spacing defines the boundary below which readability and structural clarity may not be sacrificed.

The chart-generation engine may optimize freely between these boundaries, but when those boundaries are exhausted, it shall obtain more layout space rather than degrade the publication.

# Chapter 7 – Colors and Visual Styling

## TH-099 Purpose

The Theme shall define the colors and general visual styling used throughout the family book.

Visual styling shall provide a consistent publication identity without changing or obscuring genealogical information.

---

## TH-100 Color Palette

**Classification: USER-CONFIGURABLE**

The Theme may define a publication color palette.

The palette may include colors for:

- Page backgrounds.
- Person Box backgrounds.
- Person Box borders.
- Person names.
- Birth and death information.
- Publication IDs.
- Relationship lines.
- Chart titles.
- Headers and footers.
- Index elements.
- Other approved publication elements.

---

## TH-101 Logical Colors

**Classification: USER-CONFIGURABLE**

Theme colors shall represent the intended visual appearance rather than press-specific output values.

The Theme shall not require the user to define colors according to a particular printing press, ICC profile, or printing process.

Press-specific color conversion shall occur during final production rendering.

---

## TH-102 Screen and Print Representation

**Classification: SYSTEM-FIXED**

The application may use an appropriate screen representation of Theme colors for:

- Configuration screens.
- Live preview.
- Development rendering.

The final press-ready output may represent those colors differently according to the selected print-production workflow.

The logical Theme color shall remain the authoritative design choice.

---

## TH-103 Text Contrast

**Classification: SYSTEM-FIXED**

Theme color combinations shall maintain sufficient contrast for readable publication text.

The application should identify configurations where:

- Text and background colors are insufficiently distinguishable.
- Relationship lines become difficult to see.
- Important publication information becomes visually obscured.

---

## TH-104 Person Box Styling

**Classification: USER-CONFIGURABLE**

The Theme may define visual styling for Person Boxes including:

- Background color.
- Border color.
- Border style.
- Border thickness.
- Corner treatment.

These properties shall apply consistently according to the Person Box rules defined in this specification.

---

## TH-105 Relationship Styling

**Classification: USER-CONFIGURABLE**

The Theme may define visual styling for relationship lines including:

- Line color.
- Line thickness.
- Line style.
- Corner treatment.

Styling shall not alter the genealogical meaning or routing of the relationship.

---

## TH-106 Sex-Based Styling

**Classification: OPTIONAL USER-CONFIGURABLE**

The Theme may define visual differences based on the Sex of a Person.

Possible distinctions may include approved variations in:

- Person Box background.
- Border.
- Other visual accents.

Sex-based visual styling is optional.

The genealogy shall remain understandable without relying solely on color or other sex-based visual styling.

Sex is mandatory genealogy information and shall not be inferred by the Theme.

---

## TH-107 Decorative Elements

**Classification: USER-CONFIGURABLE WHERE SUPPORTED**

A Theme may include decorative publication elements provided that they do not interfere with:

- Person Boxes.
- Relationship lines.
- Text.
- Page numbers.
- Chart identifiers.
- Other required publication information.

Decorative elements shall remain subordinate to the genealogy.

---

## TH-108 Backgrounds

**Classification: USER-CONFIGURABLE**

The Theme may define:

- White page background.
- Solid-color background.
- Approved decorative background where supported.

Background styling shall not compromise readability or print-production requirements.

---

## TH-109 Color as Information

**Classification: SYSTEM-FIXED**

Color shall not be the sole means of communicating essential genealogical information.

For example, a reader shall not be required to distinguish two relationships solely because one line is blue and another is red.

Genealogical meaning shall primarily be communicated through structure, positioning, labels, or other unambiguous mechanisms.

---

## TH-110 Grayscale Usability

**Classification: SYSTEM-FIXED**

The publication should remain understandable when reproduced in grayscale.

Loss of color shall not destroy the ability to:

- Identify individuals.
- Follow family relationships.
- Read required information.

This does not require the grayscale version to preserve the full visual appearance of the color publication.

---

## TH-111 Print Color Conversion

**Classification: AUTOMATIC / PRODUCTION**

Conversion of Theme colors into the color space required for final print production shall occur during the rendering and press-output process.

The Theme shall not itself perform:

- ICC conversion.
- Output-intent assignment.
- Printer-specific CMYK conversion.
- PDF/X color management.

These responsibilities belong to the production pipeline.

---

## TH-112 ICC Independence

**Classification: SYSTEM-FIXED**

The Theme shall not be permanently tied to a specific ICC output profile.

This allows the same Theme to be used with different printers, papers, and production conditions.

The appropriate output intent shall be selected according to the Press Output Specification.

---

## TH-113 Transparency

**Classification: USER-CONFIGURABLE WHERE SUPPORTED**

The Theme may permit transparency for approved decorative elements.

Transparency shall not be required for essential genealogy information.

Final transparency handling shall comply with the selected PDF/X profile and press-output requirements.

---

## TH-114 Visual Consistency

**Classification: SYSTEM-FIXED**

Equivalent publication objects shall use consistent visual styling throughout the family book.

The chart-generation engine shall not independently change colors or styling for individual charts merely to solve layout problems.

---

## TH-115 Styling Validation

Before production rendering, the application shall validate the effective Theme where practical.

Validation may include:

- Missing required colors.
- Invalid color definitions.
- Insufficient text/background contrast.
- Unsupported styling properties.
- Styling incompatible with mandatory publication elements.

---

## Color and Styling Property Classification

| Property / Behaviour | Classification |
|---|---|
| Publication color palette | USER-CONFIGURABLE |
| Person Box background | USER-CONFIGURABLE |
| Person Box border color | USER-CONFIGURABLE |
| Text colors | USER-CONFIGURABLE |
| Relationship-line color | USER-CONFIGURABLE |
| Decorative styling | USER-CONFIGURABLE |
| Sex-based styling | OPTIONAL USER-CONFIGURABLE |
| Actual connector geometry | AUTOMATIC |
| Screen preview conversion | AUTOMATIC |
| Print color conversion | AUTOMATIC / PRODUCTION |
| ICC output profile | PRESS-OUTPUT CONFIGURATION |
| Color as sole genealogy indicator | PROHIBITED |
| Theme permanently tied to ICC profile | PROHIBITED |

---

## Design Principle

The Theme defines the intended visual identity of the family book.

Color and styling may improve appearance and readability, but shall never become necessary for understanding the genealogy.

Sex is mandatory genealogy information, while sex-based visual differentiation remains an optional presentation choice.

Print-production color management shall remain separate from publication design.

# Chapter 8 – Publication Elements

## TH-116 Purpose

The Theme shall define the visual presentation of publication-level elements surrounding and supporting the family charts.

Publication elements may include:

- Chart titles.
- Chart identifiers.
- Page numbers.
- Headers.
- Footers.
- Running titles.
- Individual index.
- Front matter.
- Back matter.

These elements shall remain separate from genealogical data and chart-generation logic.

---

## TH-117 Chart Title

**Classification: USER-CONFIGURABLE**

The Theme may define the visual presentation of a Family Chart title.

Configurable properties may include:

- Font family.
- Font size.
- Font weight.
- Text alignment.
- Text color.
- Spacing before and after the title.
- Position within the reserved chart-title area.

The content of the title shall be determined by the publication configuration rather than by the Theme.

---

## TH-118 Chart Identifier

**Classification: USER-CONFIGURABLE PRESENTATION**

Where Publication Family IDs are enabled, the Theme shall define their visual presentation.

Configurable properties may include:

- Font family.
- Font size.
- Font weight.
- Alignment.
- Position.
- Text color.

Whether Publication Family IDs are included in the book shall be determined by the publication configuration.

The Theme controls their appearance only.

---

## TH-119 Page Numbers

**Classification: USER-CONFIGURABLE PRESENTATION / AUTOMATIC CONTENT**

Page numbers shall be generated automatically by the publication system.

The Theme may define:

- Font family.
- Font size.
- Font weight.
- Text color.
- Alignment.
- Position.
- Distance from the page edge.

The Theme shall not determine the actual page-number value.

---

## TH-120 Page Numbering Scheme

**Classification: PUBLICATION CONFIGURATION**

The publication configuration may define the page-numbering scheme.

Supported schemes may include:

- Arabic numerals.
- Roman numerals for approved front matter.
- Other explicitly supported publication schemes.

The Theme determines the visual appearance of page numbers but not the numbering sequence.

---

## TH-121 Headers

**Classification: USER-CONFIGURABLE**

The Theme may define page headers.

Header configuration may include:

- Presence or absence.
- Position.
- Typography.
- Alignment.
- Separator line.
- Spacing.
- Permitted content areas.

Actual header text shall be supplied by the publication configuration.

---

## TH-122 Footers

**Classification: USER-CONFIGURABLE**

The Theme may define page footers.

Footer configuration may include:

- Presence or absence.
- Position.
- Typography.
- Alignment.
- Separator line.
- Spacing.
- Permitted content areas.

Page numbers may form part of the footer where defined by the Theme.

---

## TH-123 Facing-Page Variants

**Classification: USER-CONFIGURABLE**

For bound publications, the Theme may define different presentation rules for:

- Left-hand pages.
- Right-hand pages.

This may affect:

- Header alignment.
- Footer alignment.
- Page-number position.
- Running-title position.

Facing-page styling shall remain consistent with the page geometry defined by the Theme.

---

## TH-124 Running Titles

**Classification: OPTIONAL USER-CONFIGURABLE**

The Theme may support running titles.

Examples may include:

- Book title.
- Current chart title.
- Current family identifier.
- Section title.

The publication system determines the actual content.

The Theme determines its presentation.

---

## TH-125 Individual Index

**Classification: SYSTEM-GENERATED CONTENT / USER-CONFIGURABLE PRESENTATION**

The Individual Index shall be generated automatically from the publication.

Each index entry shall support:

- Person name.
- Publication ID.
- Page reference or references.

The Theme may define:

- Index typography.
- Column layout.
- Entry spacing.
- Heading style.
- Page-reference style.
- Alignment.
- RTL presentation.

---

## TH-126 Index Page References

**Classification: AUTOMATIC**

Page references in the Individual Index shall be derived from the final publication pagination.

A Person appearing on multiple pages may have multiple page references.

Page references shall not be manually maintained in the genealogy database.

---

## TH-127 Index Ordering

**Classification: PUBLICATION CONFIGURATION**

The publication configuration shall define the approved ordering method for the Individual Index.

The Theme shall not determine the logical ordering of individuals.

The Theme controls only the visual presentation of the resulting index.

---

## TH-128 Front Matter

**Classification: OPTIONAL PUBLICATION CONTENT / USER-CONFIGURABLE PRESENTATION**

The publication may contain front matter.

Possible front-matter elements may include:

- Title page.
- Copyright or publication-information page.
- Dedication.
- Preface.
- Introduction.
- Table of contents.
- Other approved introductory material.

The Theme shall define the visual styles available to these elements.

The Theme shall not define their actual textual content.

---

## TH-129 Back Matter

**Classification: OPTIONAL PUBLICATION CONTENT / USER-CONFIGURABLE PRESENTATION**

The publication may contain back matter.

Possible back-matter elements may include:

- Individual Index.
- Publication notes.
- Other approved concluding material.

The Theme shall define their visual presentation.

---

## TH-130 Reserved Areas

**Classification: SYSTEM-ENFORCED**

Publication elements occupying page space shall correspond to reserved areas defined by the page geometry.

The chart-generation engine shall not place chart content within space reserved for:

- Headers.
- Footers.
- Page numbers.
- Chart titles.
- Other publication elements requiring dedicated page area.

---

## TH-131 Conditional Elements

**Classification: PUBLICATION CONFIGURATION**

Publication elements may be enabled or disabled where permitted.

For example:

    Show chart title       Yes
    Show family ID         Yes
    Show running header    No
    Show page number       Yes

Enabling or disabling an optional publication element shall cause the available page area to be recalculated where necessary.

---

## TH-132 Content and Presentation Separation

**Classification: SYSTEM-FIXED**

The Theme shall not contain project-specific textual content.

For example, the Theme may define:

> Chart title style = 16 pt bold

but shall not contain:

> Chart title = The Al-Kindy Family

Project-specific content belongs to the Project or publication configuration.

---

## TH-133 RTL Publication Elements

**Classification: SYSTEM-FIXED**

Publication elements containing Arabic text shall support correct RTL presentation.

This includes:

- Chart titles.
- Headers.
- Footers.
- Running titles.
- Index entries.
- Front matter.
- Back matter.

Mixed Arabic, Latin, numerical, and Publication ID content shall preserve correct bidirectional behaviour.

---

## TH-134 Publication Element Consistency

**Classification: SYSTEM-FIXED**

Equivalent publication elements shall use consistent styling throughout the family book.

The rendering system shall not independently alter their appearance from page to page unless a Theme-defined page variant applies.

---

## TH-135 Publication Element Validation

Before production rendering, the application shall validate that enabled publication elements can be accommodated within the configured page geometry.

Validation shall identify conditions such as:

- Header exceeding its reserved area.
- Footer overlapping chart content.
- Page number outside the permitted area.
- Chart title exceeding its available area.
- Invalid or missing typography.
- Publication elements conflicting with page margins or binding allowance.

---

## Publication Element Classification

| Property / Behaviour | Classification |
|---|---|
| Chart-title appearance | USER-CONFIGURABLE |
| Chart-title content | PUBLICATION CONFIGURATION |
| Family ID appearance | USER-CONFIGURABLE |
| Show/hide Family ID | PUBLICATION CONFIGURATION |
| Page-number value | AUTOMATIC |
| Page-number appearance | USER-CONFIGURABLE |
| Header appearance | USER-CONFIGURABLE |
| Header content | PUBLICATION CONFIGURATION |
| Footer appearance | USER-CONFIGURABLE |
| Running-title appearance | USER-CONFIGURABLE |
| Index contents | AUTOMATIC |
| Index appearance | USER-CONFIGURABLE |
| Index ordering | PUBLICATION CONFIGURATION |
| Front/back matter content | PUBLICATION CONTENT |
| Front/back matter styling | USER-CONFIGURABLE |
| Reserved-area enforcement | SYSTEM-FIXED |
| RTL support | SYSTEM-FIXED |

---

## Design Principle

The Theme defines how publication elements look.

The Project and publication configuration determine what content is included.

The publication system generates dynamic information such as page numbers and index references automatically.

Publication presentation shall remain independent of the genealogy itself.

# Chapter 9 – Theme Configuration and Management

## TH-136 Purpose

The application shall provide a controlled mechanism for selecting, configuring, validating, and reusing Themes.

Normal application use shall not require the user to manually edit Theme configuration files.

The Theme configuration system shall preserve the separation between:

- System-fixed rules.
- User-configurable Theme properties.
- Publication configuration.
- Automatically determined layout values.

---

## TH-137 Built-In Themes

**Classification: SYSTEM-PROVIDED**

The application may provide one or more built-in Themes.

Each built-in Theme shall provide a complete and valid set of default visual properties.

A built-in Theme shall be usable without requiring additional configuration.

Examples may include:

- Classic.
- Modern.
- Arabic-oriented publication designs.
- Other approved publication styles.

Actual built-in Theme names and designs shall be determined during implementation.

---

## TH-138 Theme Selection

**Classification: USER-CONFIGURABLE**

Each Project shall have one active Theme.

The user shall be able to select the active Theme from the Themes available to the application.

Changing the active Theme shall not modify the genealogy.

---

## TH-139 Theme Configuration Interface

**Classification: APPLICATION FUNCTION**

The application should provide a graphical Theme Configuration interface.

The interface shall expose only properties that are designated as user-configurable by this specification.

Examples include:

- Page geometry.
- Person Box dimensions.
- Typography.
- Colors.
- Relationship-line appearance.
- Spacing.
- Publication-element styling.

System-fixed rules shall not be exposed as ordinary user-editable settings.

---

## TH-140 Configuration Grouping

**Classification: SYSTEM-FIXED**

Theme properties should be organized into logical configuration groups.

These groups may include:

1. Page
2. Person Boxes
3. Typography
4. Relationship Lines
5. Spacing
6. Colors and Styling
7. Publication Elements

The configuration interface may use tabs, sections, panels, or another appropriate interface structure.

---

## TH-141 Base Theme

**Classification: SYSTEM-FIXED**

A customized Theme may be based on an existing Theme.

The existing Theme becomes the Base Theme.

For example:

    Base Theme
        Classic Arabic
              │
              ▼
        User Customization
              │
              ▼
        Effective Theme

The Base Theme shall remain unchanged when a user customizes a Project.

---

## TH-142 Project Overrides

**Classification: USER-CONFIGURABLE**

A Project may override permitted properties of its selected Base Theme.

Only properties explicitly classified as user-configurable may be overridden.

For example:

    Base Theme:
        Person Box Width = 45 mm
        Name Font Size   = 12 pt
        Horizontal Gap   = 8 mm

    Project Overrides:
        Person Box Width = 48 mm

    Effective Theme:
        Person Box Width = 48 mm
        Name Font Size   = 12 pt
        Horizontal Gap   = 8 mm

Properties without Project overrides shall inherit their values from the Base Theme.

---

## TH-143 Effective Theme

**Classification: AUTOMATIC**

Before chart generation, the application shall resolve the selected Base Theme and all permitted Project overrides into one Effective Theme.

The Effective Theme shall contain all values required by:

- Chart generation.
- Publication generation.
- Rendering.

The chart-generation engine shall operate against the Effective Theme rather than directly against incomplete configuration fragments.

---

## TH-144 Save as Theme

**Classification: USER-CONFIGURABLE**

The application may allow a customized configuration to be saved as a reusable Theme.

The user shall be able to provide an appropriate Theme name.

The newly created Theme shall receive its own Theme identity and version.

Saving a new Theme shall not modify the Theme from which it was derived.

---

## TH-145 Theme Editing

**Classification: APPLICATION FUNCTION**

Built-in Themes should be protected from direct destructive modification.

Where customization of a built-in Theme is required, the application should create:

- Project overrides, or
- A new custom Theme.

This ensures that application updates do not unexpectedly destroy user customization.

---

## TH-146 Theme Version

**Classification: SYSTEM-MANAGED**

Every reusable Theme shall have a version.

The Theme version shall identify the exact design rules used to generate a publication.

Changes that alter the visual or physical publication behaviour of a reusable Theme shall result in an identifiable Theme version change.

---

## TH-147 Reproducibility

**Classification: SYSTEM-FIXED**

The application shall retain sufficient Theme information to reproduce a previously generated publication.

Reproducibility shall not depend solely on the current version of a built-in Theme.

If a built-in Theme changes in a future application release, an existing Project shall retain sufficient information to reproduce the Theme version previously used by that Project.

---

## TH-148 Theme Storage

**Classification: IMPLEMENTATION DECISION**

The logical Theme model shall not require a particular storage mechanism.

A Theme may be physically represented using:

- Structured configuration files.
- Database records.
- A combination of configuration files and database overrides.
- Another implementation that satisfies this specification.

The storage implementation shall remain transparent to the normal user.

---

## TH-149 Structured Theme Definition

**Classification: IMPLEMENTATION REQUIREMENT**

Where Theme definitions are stored externally, they shall use a structured machine-readable representation.

The representation shall support:

- Theme identity.
- Theme version.
- Property grouping.
- Physical units.
- Validation.
- Inheritance where implemented.

The user shall not be required to edit the structured representation manually during normal application operation.

---

## TH-150 Live Preview

**Classification: APPLICATION FUNCTION**

The Theme Configuration interface should provide a visual preview of the Effective Theme.

The preview should include representative publication elements such as:

- Person Boxes.
- Arabic names.
- Publication IDs.
- Birth and death dates.
- Relationship lines.
- Page geometry.
- Selected colors and typography.

Changes to configurable Theme properties should be reflected in the preview without requiring generation of the complete family book.

---

## TH-151 Preview Accuracy

**Classification: SYSTEM-FIXED**

The preview should represent the Effective Theme as accurately as practical.

The preview shall not be considered the authoritative press-ready output.

Final production rendering remains the responsibility of the rendering pipeline.

---

## TH-152 Theme Validation

**Classification: SYSTEM-FIXED**

A Theme shall be validated before it becomes an Effective Theme for production generation.

Validation shall include the applicable requirements defined throughout this specification.

Examples include:

- Valid page dimensions.
- Valid margins.
- Valid Person Box dimensions.
- Preferred values not below minimum values.
- Valid spacing.
- Available fonts.
- Required Arabic character support.
- Font embedding capability.
- Valid colors.
- Valid relationship-line configuration.
- Sufficient space for mandatory Person Box content.

---

## TH-153 Invalid Configuration

**Classification: SYSTEM-FIXED**

A Theme containing invalid configuration shall not be used for production generation.

The application shall identify the invalid property and provide sufficient information for the configuration to be corrected.

The system shall not silently replace invalid user configuration with unrelated values.

---

## TH-154 Reset Override

**Classification: USER-CONFIGURABLE**

The user shall be able to remove a Project override and restore the corresponding Base Theme value.

For example:

    Base value:       45 mm
    Project override: 48 mm

    Reset

    Effective value:  45 mm

Resetting an override shall not modify the Base Theme.

---

## TH-155 System-Fixed Rules

**Classification: SYSTEM-FIXED**

Mandatory system rules defined by this specification shall not become editable merely because a Theme Configuration interface exists.

Examples include:

- Person Boxes shall not disappear to make a chart fit.
- Minimum dimensions shall not be violated.
- Mandatory text shall not be removed to save space.
- Relationship lines shall not pass through Person Boxes.
- Genealogical relationships shall not be altered by styling.
- Arbitrary chart scaling shall not be used to force a chart onto a page.

These are application invariants rather than Theme preferences.

---

## TH-156 Automatic Properties

**Classification: AUTOMATIC**

Values calculated for an individual chart shall not be presented as persistent Theme settings.

Examples include:

- Actual Person Box coordinates.
- Actual relationship-line routes.
- Number of child rows.
- Selected page orientation.
- Number of pages.
- Page breaks.
- Printed occurrences.

These values shall be calculated by the chart-generation engine from the genealogy and Effective Theme.

---

## TH-157 Publication Configuration Separation

**Classification: SYSTEM-FIXED**

The Theme Configuration interface shall remain logically separate from Publication Configuration.

For example:

| Decision | Responsibility |
|---|---|
| Show Family ID | Publication Configuration |
| Family ID font | Theme |
| Include Individual Index | Publication Configuration |
| Index typography | Theme |
| Include page numbers | Publication Configuration |
| Page-number style | Theme |
| Include front matter | Publication Configuration |
| Front-matter typography | Theme |

This separation shall be maintained in both the application architecture and user interface.

---

## TH-158 Configuration Portability

**Classification: SYSTEM-FIXED**

Reusable Themes should be portable independently of genealogy data.

Exporting or sharing a Theme shall not require exporting:

- Person records.
- Family records.
- GEDCOM data.
- Publication IDs.
- Project-specific textual content.

---

## Theme Configuration Classification

| Function / Property | Classification |
|---|---|
| Select Theme | USER-CONFIGURABLE |
| Edit permitted Theme properties | USER-CONFIGURABLE |
| Project overrides | USER-CONFIGURABLE |
| Reset override | USER-CONFIGURABLE |
| Save customized Theme | USER-CONFIGURABLE |
| Resolve Effective Theme | AUTOMATIC |
| Validate Theme | AUTOMATIC |
| Actual chart coordinates | AUTOMATIC |
| Actual page orientation | AUTOMATIC |
| System invariants | NOT USER-EDITABLE |
| Theme storage mechanism | IMPLEMENTATION DECISION |
| Publication content choices | PUBLICATION CONFIGURATION |

---

## Design Principle

The user shall configure the publication through a controlled application interface rather than by manipulating renderer code or internal configuration files.

A Base Theme provides reusable defaults.

Project overrides provide controlled customization.

The resulting Effective Theme provides one complete and validated design definition to the chart-generation and rendering systems.

System invariants remain protected, and automatic layout decisions remain the responsibility of the chart-generation engine.

