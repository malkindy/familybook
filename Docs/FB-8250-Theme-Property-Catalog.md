# FB-8250 — Theme Property Catalog

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This specification defines the complete presentation catalog for the Family Book Theme subsystem.

The catalog identifies every configurable presentation decision required to render a Family Book publication.

The Theme Property Catalog serves as the foundation for:

- Theme Object design
- Theme Definition Files
- Theme Loader
- Theme Manager
- Theme Editor
- Theme database implementation

This specification intentionally precedes implementation and is independent of programming language and database design.

---

# 2. Design Principles

## 2.1 Presentation Driven

The catalog is derived from presentation requirements rather than implementation.

---

## 2.2 Publication Driven

Every presentation decision shall correspond to information published by the Family Book publication model.

---

## 2.3 Single Ownership

Every presentation decision belongs to exactly one Theme component.

---

## 2.4 Component Cohesion

Presentation decisions are grouped according to the visual component they affect.

---

# 3. Theme Components

The Theme Property Catalog follows the Theme Object.

```
Theme

├── Assets
│
├── Page
│
├── Chart
│
├── Person Box
│
├── Relationship Lines
│
├── Publication
│
└── Index
```

---

# 4. Assets

## 4.1 Purpose

Assets define reusable presentation resources.

Assets do not describe presentation behaviour.

Presentation components reference Assets where appropriate.

---

## 4.2 Fonts

### Purpose

Font Assets define reusable font families available to the Theme.

Font Assets identify font families rather than individual font files.

Resolution of font families into embeddable font files is the responsibility of the rendering subsystem.

### Version 1 Font Assets

Version 1 defines the following Font Assets.

- Primary Font
- Secondary Font
- Monospace Font
---

## 4.3 Symbols

### Purpose

Symbol Assets define reusable symbols that may be referenced by one or more presentation components.

Symbol Assets represent logical symbols rather than specific Unicode characters or graphic files.

The rendering subsystem is responsible for resolving Symbol Assets to the corresponding representation.

### Version 1 Symbol Assets

Version 1 defines the following Symbol Assets.

- Birth Symbol
- Death Symbol

## 4.4 Images

### Purpose

Image Assets define reusable graphical resources that may be referenced by one or more presentation components.

Image Assets represent logical images rather than physical image files.

The Theme identifies images by their logical purpose.

The rendering subsystem is responsible for resolving Image Assets to the corresponding image files.

### Version 1 Image Assets

Version 1 defines the following Image Assets.

- Background Image
- Watermark
- Publisher Logo
- Family Crest

---

# 5. Page

## 5.1 Purpose

The Page component defines the physical structure of a publication page.

The Page describes the page as a reusable page template upon which publication content is placed.

The Page component defines the geometry of the page and its logical regions.

The Page component does not define the content rendered within those regions.

---

## 5.2 Physical Dimensions

### Purpose

The Physical Dimensions section defines the physical size and orientation of the publication page.

The Theme describes the page using explicit dimensions rather than predefined paper standards.

### Presentation Decisions

- Width
- Height
- Orientation

### Design Notes

Paper standards such as A4, A5 or Letter are not Theme properties.

They are predefined combinations of width and height.

---

## 5.3 Margins

### Purpose

The Margins section defines the printable area of the publication page.

Margins are expressed using book-oriented terminology.

### Presentation Decisions

- Top Margin
- Bottom Margin
- Inside Margin
- Outside Margin

### Design Notes

The rendering subsystem translates these logical margins into left and right margins according to page parity and publication direction.

---

## 5.4 Regions

### Purpose

The Regions section defines the logical layout regions of the publication page.

These regions establish the areas available to the Layout Engine when positioning publication content.

The Page component defines only the geometry of these regions.

The Publication component defines the content rendered within them.

### Header Region

Presentation Decisions

- Height
- Padding

### Content Region

Presentation Decisions

- Padding

### Footer Region

Presentation Decisions

- Height
- Padding

### Design Notes

The Layout Engine shall reserve space for the Header and Footer regions before calculating the available Content region.

Publication content is subsequently placed into the reserved regions by the rendering subsystem.

---

## 5.5 Background

### Purpose

The Background section defines the appearance of the publication page.

### Presentation Decisions

- Background Color
- Background Image

### Design Notes

Background Images reference Image Assets.

The rendering subsystem is responsible for composing background colors and images.

---

## 5.6 Border

### Purpose

The Border section defines the optional decorative border surrounding the publication page.

### Presentation Decisions

- Visible
- Width
- Style
- Color
- Corner Radius

### Design Notes

The page border is decorative only.

It does not affect page dimensions, page margins or layout calculations.
---

# 6. Chart

## 6.1 Purpose

The Chart component defines the visual presentation of an individual family chart.

A Chart represents the visual container within which a family tree is rendered.

The Chart component controls appearance only.

It does not determine chart layout, routing or positioning.

Those responsibilities belong to the Layout Engine.

---

## 6.2 Background

### Purpose

The Background section defines the appearance of the chart itself.

The Chart background is independent of the Page background.

### Presentation Decisions

- Background Color
- Background Image

### Design Notes

Chart Background Images reference Image Assets.

The rendering subsystem is responsible for composing the chart background before rendering chart contents.

---

## 6.3 Spacing

### Purpose

The Spacing section defines the space surrounding and within the chart and the spacing used by the Layout Engine when arranging Family Units within the family tree.

Spacing includes external margins, internal padding and family-tree layout spacing.

### Margin

Presentation Decisions

- Top Margin
- Bottom Margin
- Left Margin
- Right Margin

### Padding

Presentation Decisions

- Top Padding
- Bottom Padding
- Left Padding
- Right Padding

### Layout Spacing

Presentation Decisions

- Sibling Gap
- Generation Gap
- Spouse Gap
- Child Row Gap
- Family Gap

### Design Notes

Chart margins define the external separation between the chart and surrounding page elements.

Chart padding defines the internal separation between the chart boundary and the family tree rendered by the Layout Engine.

The Layout Engine shall render the family tree only within the available content area after padding has been applied.

Sibling Gap defines the horizontal separation between adjacent child Person Boxes within the same child row.

Generation Gap defines the vertical separation between successive genealogical generation levels.

Spouse Gap defines the horizontal separation between the Person Boxes participating in a marriage relationship.

Child Row Gap defines the vertical separation between successive child rows belonging to the same Family Unit.

Family Gap defines the horizontal separation between neighboring Family Units allocated within the same chart area.

---

### 6.4 Border

### Purpose

The Border section defines the optional decorative border surrounding an individual family chart.

The chart border visually separates the chart from the surrounding page while providing a clear boundary for the chart presentation.

### Presentation Decisions

- Visible
- Width
- Style
- Color
- Corner Radius

### Design Notes

The chart border is decorative and does not participate in layout calculations.

The Layout Engine shall position the family tree within the chart content area after chart padding has been applied.

The rendering subsystem is responsible for drawing the border after rendering the chart background and before rendering the family tree.
---

## 6.5 Title

### Purpose

The Title section defines the presentation of the chart title.

The chart title identifies the family chart being presented and forms part of the chart presentation.

The Layout Engine reserves space for the chart title before calculating the available area for the family tree.

### Presentation Decisions

#### Visibility

- Visible

#### Position

- Above Chart
- Below Chart

#### Typography

- Font
- Size
- Weight
- Color

#### Alignment

- Left
- Center
- Right

#### Spacing

- Top Margin
- Bottom Margin

### Design Notes

The Chart component defines only the presentation of the title.

The Publication subsystem provides the title text.

The Layout Engine shall reserve the required space before positioning the family tree.

---

# 7. Person Box

## 7.1 Purpose

The Person Box component defines the appearance of an individual person.

---
## 7.2 Presentation Variants

### Purpose

Presentation Variants allow the Theme to define multiple visual styles for the Person Box.

Each Presentation Variant represents a complete visual appearance for a Person Box.

The application is responsible only for selecting the appropriate Presentation Variant.

The Theme completely defines the appearance of every Presentation Variant.

### Version 1 Presentation Variants

Version 1 defines the following Presentation Variants.

- Default
- Male
- Female

### Design Notes

Presentation Variants are a Theme concept.

The application shall not define presentation characteristics such as colours, borders, typography or background appearance.

Instead, the application selects the appropriate Presentation Variant according to the characteristics of the individual being rendered.

For Version 1, Presentation Variants are selected according to the person's gender.

Future versions may introduce additional Presentation Variants without modifying the Theme architecture.

Examples include:

- Living
- Deceased
- Highlighted
- Root Person
- Direct Ancestor

## 7.3 Geometry

### Purpose

The Geometry section defines the preferred physical dimensions of an individual Person Box.

The Theme provides presentation preferences rather than fixed layout rules.

The Layout Engine is responsible for selecting the final dimensions of each Person Box while maintaining a visually balanced and readable family chart.

### Presentation Decisions

- Preferred Width
- Minimum Width
- Maximum Width
- Minimum Height
- Auto Height

### Design Notes

The Theme defines the preferred appearance of a Person Box.

The Layout Engine shall determine the final box dimensions using these preferences together with the layout requirements of the chart.

The Layout Engine should strive to produce visually consistent Person Box dimensions throughout a chart while preserving readability.

When additional horizontal space is available, the Layout Engine may increase the width of Person Boxes to reduce unnecessary text wrapping, provided that the configured Maximum Width is not exceeded.

Likewise, the Layout Engine shall not reduce the width below the configured Minimum Width.

The Preferred Width represents the desired visual appearance and should be used whenever possible.

---

## 7.4 Interior Layout

### Purpose

The Interior Layout section defines the usable content area within a Person Box.

It establishes the spacing between the Person Box border and the content rendered inside the box.

The Interior Layout does not define the positioning or alignment of individual content elements.

Those responsibilities belong to the respective presentation components, such as Name, Birth and Death.

### Presentation Decisions

#### Padding

- Top Padding
- Bottom Padding
- Left Padding
- Right Padding

### Design Notes

Padding defines the internal whitespace surrounding the contents of the Person Box.

The Layout Engine shall render all Person Box contents within the padded content area.

Alignment of individual content elements is intentionally excluded from the Interior Layout.

Each content element is responsible for defining its own presentation characteristics, including typography, alignment and spacing.

This separation ensures that each presentation component owns all information required to render itself while the Interior Layout remains responsible solely for the geometry of the available content area.

---

## 7.5 Border

### Purpose

The Border section defines the visual boundary surrounding a Person Box.

The border separates the Person Box from the surrounding chart while contributing to the overall visual style of the publication.

The border is a presentation feature only.

It does not influence the dimensions of the Person Box or participate in layout calculations.

### Presentation Decisions

#### Visibility

- Visible

#### Appearance

- Width
- Style
- Color
- Corner Radius

### Design Notes

The border is rendered after the Person Box background has been painted and before the Person Box contents are rendered.

The Layout Engine shall calculate the Person Box geometry independently of the border.

Border width shall not alter the available content area within the Person Box.

The rendering subsystem is responsible for drawing the border according to the configured presentation properties.
---

## 7.6 Fill

Presentation decisions

- Background Color

---

## 7.7 Name

### Purpose

The Name section defines the presentation of an individual's name within the Person Box.

The Name is the primary visual element of the Person Box and should receive the greatest visual emphasis.

### Presentation Decisions

#### Visibility

- Visible

#### Typography

- Font
- Size
- Weight
- Color

#### Alignment

- Left
- Center
- Right

#### Layout

- Line Spacing

### Design Notes

The Layout Engine shall wrap the person's name as required to fit within the available width of the Person Box.

The height of the Person Box shall automatically increase as necessary to accommodate the rendered name.

The Theme does not impose an artificial limit on the number of lines used to render a person's name.

The Theme defines only the preferred presentation of the name.

The Layout Engine is responsible for determining line breaks while preserving readability and maintaining a visually balanced chart.

---

## 7.8 Birth

### Purpose

The Birth section defines the presentation of an individual's birth date.

The Birth section presents only the birth date.

The Theme determines how the birth date is visually distinguished from the death date.

### Presentation Decisions

#### Visibility

- Visible

#### Typography

- Font
- Size
- Weight
- Color

#### Alignment

- Left
- Center
- Right

#### Position

- Above Death Date
- Below Death Date

### Design Notes

The Theme is responsible for visually distinguishing the birth date from the death date.

Distinction may be achieved through:

- Position
- Typography
- Color
- Symbol

The Theme does not require a textual prefix such as "Born" or "Birth".

---

## 7.9 Death

### Purpose

The Death section defines the presentation of an individual's death date.

The Death section presents only the death date.

The Theme determines how the death date is visually distinguished from the birth date.

### Presentation Decisions

#### Visibility

- Visible

#### Typography

- Font
- Size
- Weight
- Color

#### Alignment

- Left
- Center
- Right

#### Position

- Above Birth Date
- Below Birth Date

### Design Notes

The Theme is responsible for visually distinguishing the death date from the birth date.

Distinction may be achieved through:

- Position
- Typography
- Color
- Symbol

The Theme does not require a textual prefix such as "Death" or "Died".

---

## 7.10 Publication Number

### Purpose

The Publication Number section defines the presentation of the individual's Publication Number within the Person Box.

The Publication Number uniquely identifies an individual within the publication and provides a stable reference between the family charts and the index.

### Presentation Decisions

#### Visibility

- Visible

#### Position

- Top Left
- Top Right
- Bottom Left
- Bottom Right

#### Typography

- Font
- Size
- Weight
- Color

### Design Notes

The Theme defines only the presentation of the Publication Number.

The Publication Number itself is supplied by the Publication subsystem.

The Publication Number shall be identical to the Publication Number stored within the project database.

The Publication Number provides a unique publication-wide reference for an individual and complements the page number presented in the publication index.

---

# 8. Relationship Lines

## 8.1 Purpose

The Relationship Lines component defines the visual presentation of relationships between individuals within a family chart.

The Relationship Lines component controls appearance only.

The Layout Engine is solely responsible for determining routing, connection points, collision avoidance and line placement.

---

## 8.2 Relationship Types

### Purpose

The Theme may define independent presentation styles for different relationship types.

Each relationship type represents a distinct visual element of the family chart.

### Version 1 Relationship Types

- Parent–Child
- Spouse

### Design Notes

Relationship types may share the same presentation or use different presentation styles according to the active Theme.

The Theme defines only appearance.

The Layout Engine determines how relationships are routed and connected.

---

## 8.3 Parent–Child

### Purpose

The Parent–Child section defines the presentation of relationships between parents and their children.

The Theme controls only the visual appearance of the relationship.

The Layout Engine determines the routing and placement of the relationship.

### Presentation Decisions

- Width
- Style
- Color

### Design Notes

The Parent–Child relationship is rendered after all Person Boxes have been positioned.

The Theme defines appearance only.

The Layout Engine is responsible for determining the routing of the relationship.
---

## 8.4 Spouse

### Purpose

The Spouse section defines the presentation of the relationship connecting two spouses.

The Theme controls only the visual appearance of the relationship.

The Layout Engine determines the routing and placement of the relationship.

### Presentation Decisions

- Width
- Style
- Color

### Design Notes

The Spouse relationship is rendered after all Person Boxes have been positioned.

The Theme defines appearance only.

The Layout Engine is responsible for determining the routing of the relationship.

---

# 9. Publication

## 9.1 Purpose

The Publication component defines the presentation of publication-level elements that exist outside the family charts.

The Publication component is responsible for the appearance of publication sections such as the cover, title page, headers, footers and index.

The Publication component does not define the appearance of family charts, Person Boxes or relationship lines.

Those are defined by their respective Theme components.
---

## 9.2 Cover

### Purpose

The Cover section defines the presentation of the publication cover.

The Cover provides the first visual impression of the publication and presents the publication title and subtitle.

The Cover defines presentation only.

Publication content is supplied by the Publication subsystem.

### Presentation Decisions

#### Background

- Background Color
- Background Image

#### Border

- Visible
- Width
- Style
- Color

#### Title

- Visible
- Font
- Size
- Weight
- Color
- Alignment

#### Subtitle

- Visible
- Font
- Size
- Weight
- Color
- Alignment

### Back Cover

The Back Cover defines presentation independently from the Front Cover.

#### Background

- Background Color
- Background Image

#### Border

- Visible
- Width
- Style
- Color

#### Text

- Visible
- Font
- Size
- Weight
- Color
- Alignment

### Design Notes

The Cover displays only publication content available within the Version 1 publication model.

The Theme defines only the visual presentation.

The publication title and subtitle are obtained from the `publication_content` table.

Background Images reference Image Assets.

The rendering subsystem is responsible for composing the cover background before rendering the publication title and subtitle.

- The existing Cover background, border, title, and subtitle properties
  define the Front Cover presentation.

- The Back Cover presentation is defined independently under
  `publication.cover.back`.

- Back Cover text is Publication content. Theme properties control its
  visibility and presentation but do not define the text itself.

- Back Cover background artwork references the independent
  `back_background` Image Asset.

- The physical spine is not defined by Cover Theme properties. Spine
  geometry and physical cover-spread composition belong to the
  Production subsystem.
---

## 9.3 Text Sections

### Purpose

The Text Sections component defines the presentation of publication sections that consist primarily of flowing text.

The Text Sections component provides a common presentation model for:

- Introduction
- Dedication
- Acknowledgements
- Explanatory Text

The Theme defines only the visual presentation of these sections.

The publication content is supplied by the Publication subsystem.

### Presentation Decisions

#### Heading

- Font
- Size
- Weight
- Color
- Alignment

#### Body

- Font
- Size
- Weight
- Color
- Alignment
- Line Spacing

#### Spacing

- Paragraph Spacing
- Section Top Margin
- Section Bottom Margin

### Design Notes

The Text Sections component provides a shared presentation model for publication sections whose primary purpose is to display flowing text.

Each publication section remains an independent content item within the publication.

The Theme defines only the visual presentation.

The Publication subsystem supplies the corresponding content from the publication model.

## 9.4 Footer

### Purpose

The Footer section defines the presentation of the page footer.

The Footer occupies the Footer Region defined by the Page component.

The Footer defines presentation only.

The Page component defines the geometry of the Footer Region.

### Presentation Decisions

#### Visibility

- Visible

#### Border

- Visible
- Width
- Style
- Color

#### Background

- Background Color

#### Typography

- Font
- Size
- Weight
- Color

#### Alignment

- Left
- Center
- Right

### Design Notes

The Footer is rendered within the Footer Region defined by the Page component.

The Theme defines only the visual presentation of the Footer.

The Layout Engine reserves the Footer Region before calculating the available content area for family charts.

The content rendered within the Footer is determined by the Publication subsystem.

## 9.5 Page Numbers

### Purpose

The Page Numbers section defines the presentation of page numbers throughout the publication.

Page numbers are an independent publication element.

They may be rendered within either the Header Region or the Footer Region.

### Presentation Decisions

#### Visibility

- Visible

#### Position

- Header
- Footer

#### Alignment

- Left
- Center
- Right
- Inside
- Outside

#### Typography

- Font
- Size
- Weight
- Color

### Design Notes

The Theme defines only the presentation of page numbers.

The page number value is supplied by the Publication subsystem.

The Layout Engine positions the page number within the selected page region.

## 9.6 Table of Contents

### Purpose

The Table of Contents section defines the presentation of the publication's Table of Contents.

The Table of Contents provides readers with an overview of the publication structure together with the corresponding page numbers.

The Theme defines presentation only.

The Publication subsystem supplies the contents of the Table of Contents.

### Presentation Decisions

#### Visibility

- Visible

#### Heading

- Font
- Size
- Weight
- Color
- Alignment

#### Entry

- Font
- Size
- Weight
- Color

#### Page Number

- Font
- Size
- Weight
- Color

#### Leader Dots

- Visible

#### Spacing

- Entry Spacing

### Design Notes

The Theme defines only the presentation of the Table of Contents.

The Publication subsystem determines the entries included in the Table of Contents together with their corresponding page numbers.

The Layout Engine is responsible for placing the Table of Contents across one or more pages when required.

# 10. Index

## 10.1 Purpose

The Index component defines the presentation of the publication index.

The Index provides readers with an alphabetical list of individuals together with their Publication Number and the page on which they appear.

The Theme defines only the visual presentation of the Index.

The Publication subsystem supplies the index entries.

---

## 10.2 Presentation Decisions

### Visibility

- Visible

### Heading

- Font
- Size
- Weight
- Color
- Alignment

### Entry

- Font
- Size
- Weight
- Color

### Publication Number

- Visible
- Font
- Size
- Weight
- Color

### Page Number

- Font
- Size
- Weight
- Color

### Leader Dots

- Visible

### Layout

- Columns (1 or 2)
- Entry Spacing

---

## 10.3 Design Notes

The Theme defines only the presentation of the Index.

The Publication subsystem determines the individuals included in the Index together with their Publication Numbers and page numbers.

The Layout Engine is responsible for flowing Index entries across one or more pages and into one or two columns according to the active Theme.

The Index shall support one-column and two-column layouts.

Version 1 does not support more than two columns.