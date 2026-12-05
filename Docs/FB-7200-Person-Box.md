# FB-7200 — Person Box Specification

**Status:** Draft
**Version:** 0.1
**Subsystem:** Family Tree Layout
**Component:** Person Box

---

# 1. Purpose

## 1.1 Objective

This document defines the presentation requirements and content rules for the Family Book Person Box.

A Person Box is the visual representation of an individual within a family tree chart.

The Person Box provides a compact and consistent presentation of the information required to identify a person within the printed family tree.

---

## 1.2 Scope

Version 1 of the Person Box contains three principal presentation elements:

1. Publication Number.
2. Person Name.
3. Life Information.

This specification defines:

- Person Box geometry.
- Internal spacing.
- Publication Number presentation.
- Person Name presentation.
- Life Information presentation.
- Historical date formatting rules.
- Behaviour when information is unavailable.
- Behaviour for supported GEDCOM date qualifiers.

This specification does not define:

- Family tree placement.
- Generation positioning.
- Person Box coordinates.
- Spouse placement.
- Parent-child routing.
- Relationship line routing.
- Chart pagination.
- Continuation behaviour.

Those responsibilities belong to other components of the Family Tree Layout subsystem.

---

# 2. Design Principles

The Person Box shall:

- Remain compact enough for dense family tree layouts.
- Preserve clear visual identification of the person.
- Support Arabic person names.
- Support Gregorian and Hijri historical dates.
- Preserve meaningful uncertainty expressed by GEDCOM date qualifiers.
- Remain readable in printed output.
- Maintain a consistent external geometry regardless of the amount of displayed information.

The Person Box shall not change its external dimensions according to the length of a person's name or life information.

---

# 3. Person Box Geometry

## 3.1 Dimensions

The Version 1 Person Box shall use the following nominal dimensions:

| Property | Value |
|---|---:|
| Width | 40 mm |
| Height | 25 mm |
| Internal Padding | 2 mm |

The Person Box shall use `border-box` geometry so that the defined width and height represent the complete external dimensions of the box.

---

## 3.2 Overflow

Content shall remain within the Person Box boundary.

The Person Box shall not expand automatically when content exceeds the available internal area.

Exceptional source content that cannot be presented within the established Person Box constraints shall be handled outside the normal automatic Person Box layout rules.

---

# 4. Typeface

The Version 1 reference Person Box shall use:

**Scheherazade New**

Scheherazade New was selected following Person Box typography and name-wrapping experiments using actual Family Book person names.

The Theme subsystem shall remain responsible for providing the configured Person Box fonts.

---

# 5. Publication Number

## 5.1 Purpose

The Publication Number provides the stable printed identifier for the person.

Example:

`P-000443`

---

## 5.2 Presentation

The Version 1 reference presentation shall use:

| Property | Value |
|---|---|
| Font | Scheherazade New |
| Size | 7 pt |
| Weight | Regular |
| Position | Top right |
| Direction | LTR |

The Publication Number shall be isolated as left-to-right content when presented inside an Arabic right-to-left Person Box.

---

## 5.3 Positioning

The Publication Number shall be positioned independently of the normal vertical Person Box content flow.

The reference position shall be:

- 2 mm from the top edge.
- 2 mm from the right edge.

The Publication Number shall therefore not consume vertical space required by the Person Name or Life Information.

---

# 6. Person Name

## 6.1 Source

The Person Box shall display the person's name from the stored Person information.

For the current Version 1 implementation, the Person Box uses `name_original`.

For the current Version 1 implementation, the researched Person Box presentation uses the person's Arabic name.

---

## 6.2 Presentation

The Version 1 reference presentation shall use:

| Property | Value |
|---|---|
| Font | Scheherazade New |
| Size | 10 pt |
| Weight | Bold |
| Alignment | Center |
| Line Spacing | 1.15 |

The name shall occupy the principal visual area of the Person Box.

---

## 6.3 Wrapping

Person names may wrap when necessary to fit within the available width.

Name wrapping shall preserve readability and shall not cause the Person Box to expand.

The Version 1 geometry and typography were evaluated against actual Family Book names.

The research demonstrated that the selected 40 mm width and 10 pt Scheherazade New Bold presentation accommodate the overwhelming majority of actual names within the intended Person Box layout.

Exceptional names that cannot be presented satisfactorily within the established constraints may require manual publication-name adjustment.

---

# 7. Life Information

## 7.1 Purpose

Life Information provides a compact presentation of available birth and death information.

The normal presentation pattern is:

`birth — death`

Example:

`1900 — 1995`

---

## 7.2 Presentation

The Version 1 reference presentation shall use:

| Property | Value |
|---|---|
| Font | Scheherazade New |
| Size | 8 pt |
| Weight | Regular |
| Alignment | Center |
| Position | Bottom |

Life Information shall be visually subordinate to the Person Name.

---

# 8. Exact Date Formatting

## 8.1 Gregorian Dates

A complete Gregorian date shall use:

`DD-MM-YYYY`

Example:

`20-09-1953`

A Gregorian year-only value shall use:

`YYYY`

Example:

`1900`

---

## 8.2 Hijri Dates

A Hijri date shall carry the Hijri marker:

`هـ`

Example:

`14-02-1337 هـ`

A Hijri year-only value shall use:

`YYYY هـ`

Example:

`1298 هـ`

---

# 9. Date Qualifiers

The Person Box shall preserve meaningful uncertainty represented by supported GEDCOM date qualifiers.

---

## 9.1 EXACT

An exact date shall be displayed directly.

Examples:

`20-09-1953`

`1298 هـ`

---

## 9.2 ABT

`ABT` shall be presented using:

`حوالي`

Example:

`حوالي 1300 هـ`

---

## 9.3 BEF

`BEF` shall be presented using:

`قبل`

Example:

`قبل 1300 هـ`

---

## 9.4 AFT

`AFT` shall be presented using:

`بعد`

Example:

`بعد 1300 هـ`

---

## 9.5 BET

A `BET` range shall explicitly communicate the range.

For a Hijri range:

`بين 1333 و1334 هـ`

A range shall not be silently reduced to its starting or ending year.

---

# 10. Birth and Death Composition

## 10.1 Birth and Death Available

When both birth and death information are available, the normal compact representation shall be:

`birth — death`

Example:

`1900 — 1995`

---

## 10.2 Birth Only

When only birth information is available:

`birth —`

Example:

`20-09-1953 —`

The trailing dash indicates that no death information is available.

---

## 10.3 Death Only

When only death information is available:

`— death`

Example:

`— 20-12-2025`

---

## 10.4 No Life Information

When neither birth nor death information is available, the Life Information element shall not be displayed.

The absence of Life Information shall not require a different Person Box geometry.

The Person Name shall continue to occupy the available principal content area.

---

# 11. Hijri Composition

## 11.1 Both Dates Hijri

When both birth and death are Hijri, the Hijri marker should not be unnecessarily repeated within a compact life line.

Example:

`1298 — 14-02-1337 هـ`

rather than:

`1298 هـ — 14-02-1337 هـ`

---

## 11.2 Mixed Calendars

When birth and death use different calendars, calendar identity shall remain unambiguous.

Example:

`1870 — 29-02-1376 هـ`

The Gregorian value requires no additional marker.

The Hijri value retains `هـ`.

---

# 12. Complex Life Information

Certain historical date expressions are not sufficiently clear when forced into the normal compact:

`birth — death`

presentation.

A `BET` range is one such case.

Where compact presentation would create ambiguity, Life Information shall use explicit labels.

Example:

`ميلاد: بين 1333 و1334`
`وفاة: 1395 هـ`

The explicit presentation may occupy two lines.

The Person Box geometry shall remain unchanged.

Research using the Version 1 Person Box confirmed that this two-line presentation remains readable within the 40 mm × 25 mm Person Box.

---

# 13. Bidirectional Text

The Person Box is primarily an Arabic right-to-left presentation environment.

Numeric date expressions and Publication Numbers shall be isolated where necessary to preserve their intended left-to-right ordering.

For example:

`P-000443`

and:

`20-09-1953`

shall retain their logical numeric order when embedded within Arabic content.

Rendering implementations shall therefore apply appropriate bidirectional-text isolation.

---

# 14. Internal Composition

The Person Box shall contain three conceptual presentation areas:

1. Publication Number — top-right overlay.
2. Person Name — principal central content area.
3. Life Information — lower content area.

The Publication Number shall not participate in the vertical flow of the Person Name and Life Information.

The Person Name shall use the available flexible central area.

Life Information shall occupy only the vertical space required when it is present.

---

# 15. Theme Integration

Person Box visual properties shall be supplied through the Theme subsystem where corresponding Theme properties exist.

The Person Box implementation shall consume Theme configuration rather than embedding user-configurable presentation choices into genealogical data.

The current Theme model provides independent presentation variants for:

- Default.
- Male.
- Female.

Each variant provides Person Box presentation properties for:

- Fill.
- Border.
- Name.
- Birth visibility.
- Death visibility.
- Life Information.
- Publication Number.

The `birth.visible` and `death.visible` properties control whether the respective information participates in Life Information.

Shared Life Information presentation properties control:

- Font.
- Font size.
- Font weight.
- Color.
- Alignment.
- Position.

---

# 16. Reference Composition

The Version 1 reference Person Box is therefore:

| Element | Reference Presentation |
|---|---|
| Box | 40 mm × 25 mm |
| Padding | 2 mm |
| Publication Number | 7 pt Regular, top-right |
| Name | 10 pt Bold, centered |
| Life Information | 8 pt Regular, centered at bottom |
| Typeface | Scheherazade New |

This composition has been visually evaluated using real Family Book person records representing:

- No dates.
- Birth only.
- Death only.
- Gregorian year-only dates.
- Complete Gregorian dates.
- Gregorian-to-Hijri life information.
- Hijri-to-Hijri life information.
- Hijri `BET` range information.

The reference composition remained readable without changing Person Box geometry.

---

# 17. Research Artifacts

The design decisions in this specification were supported by experimental artifacts maintained under:

`research/fb-7200-person-box/`

Relevant research includes:

- Person name wrapping measurement.
- Name-height measurement validation.
- Scheherazade New Person Box specimens.
- Real historical date specimens.
- Life-information formatting experiments.
- Prince XML rendering experiments.

These artifacts provide engineering evidence for the Version 1 Person Box decisions but are not themselves production components.

---

# 18. Version 1 Decision

The Version 1 Person Box shall use a fixed 40 mm × 25 mm geometry and shall support Publication Number, Person Name, and Life Information within that geometry.

The researched reference presentation is considered suitable for proceeding to Person Box implementation and integration with the Family Tree Layout and Theme subsystems.