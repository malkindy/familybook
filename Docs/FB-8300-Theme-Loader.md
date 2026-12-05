# FB-8300 — Theme Loader Specification

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

This specification defines the Theme Loader within the Family Book Theme subsystem.

The Theme Loader is responsible for loading Theme Definition Files and translating their contents into the persistent Theme representation used by Family Book.

The Theme Loader provides the controlled boundary between the external Theme Definition File and the internal Theme property representation used by the Theme subsystem.
---

## 1.2 Relationship to Other Documents

This specification derives from the approved Theme subsystem specifications.

The Theme subsystem is defined by:

- FB-8000 — Theme Subsystem Overview.
- FB-8100 — Theme Architecture.
- FB-8150 — Theme Definition File Specification.
- FB-8200 — Theme Object Model.
- FB-8250 — Theme Property Catalog.

The implementation sequence is defined by:

- FB-8410 — Theme Subsystem Implementation Plan.

This document defines the behaviour and responsibilities of the Theme Loader within that architecture.

---

# 2. Architectural Role

The Theme Loader operates between the Theme Definition File and the Theme Manager.

Conceptually:

    Theme Definition File
            │
            ▼
       Theme Loader
            │
            ▼
      Theme Properties
            │
            ▼
       Theme Manager
            │
            ▼
    Persistent Theme Storage
            │
            ▼
       Current Theme

The Theme Loader shall translate the hierarchical Theme Definition File into the persistent Theme representation used by the Theme subsystem.

The Theme Loader owns the interpretation, resolution and preparation of Theme properties derived from a Theme Definition File.

The Theme Loader shall not directly access persistent Theme storage.

All access to persistent Theme storage shall occur through the Theme Manager, which owns the Theme persistence boundary defined by FB-8400.

The Theme Loader shall not determine the active Family Book project or database.

Project context shall be established by the applicable Project and application-service workflow before Theme loading is performed.

The Theme Loader shall not redefine the Theme Object Model or the Theme Property Catalog.

---

# 3. Responsibilities

The Theme Loader shall:

- Read a Theme Definition File.
- Parse the Theme Definition File.
- Validate the file structure.
- Validate Theme metadata.
- Validate Theme properties.
- Resolve the hierarchical Theme definition into persistent Theme properties.
- Translate Theme property values into their persistent representation.
- Submit the complete resolved Theme property set to the Theme Manager for persistence.
- Preserve the existing Theme if loading fails.

The Theme Loader shall not directly access persistent Theme storage.

The Theme Loader shall operate only on properties defined by the Theme subsystem.

---

# 4. Theme Definition Input

The Theme Loader shall accept Theme Definition Files conforming to FB-8150.

Version 1 Theme Definition Files use YAML.

The structure of the Theme Definition File shall remain governed by FB-8150.

The Theme Loader shall not require Theme Definition Files to mirror the relational database schema.

The external representation shall remain based upon the logical Theme structure.

---

# 5. Theme Metadata

The Theme Loader shall read and validate the metadata defined by the Theme Definition File.

Theme metadata includes, where defined by FB-8150:

- Theme name.
- Description.
- Version.
- Author.
- Creation date.
- Family Book version.

Metadata describes the Theme Definition File and shall not be interpreted as arbitrary Theme properties.

Required metadata shall be validated before the Theme is persisted.

---

# 6. Theme Property Resolution

The Theme Definition File represents Theme information hierarchically.

Persistent Theme storage represents Theme information through controlled Theme properties.

The Theme Loader shall perform the translation between these representations.

Conceptually:

    Hierarchical Theme Definition
                │
                ▼
           Theme Loader
                │
                ▼
      Controlled Theme Properties

The loader shall resolve Theme Definition values only to properties defined by the Family Book Theme subsystem.

The loader shall not create new Theme property definitions from arbitrary content appearing in a Theme Definition File.

---

# 7. Theme Property Catalog

FB-8250 defines the controlled Theme Property Catalog.

The Theme Loader shall use the Theme Property Catalog when interpreting Theme Definition values.

The catalog determines which Theme properties are recognised by Family Book.

A Theme Definition File containing unsupported Theme properties shall be rejected.

The Theme Loader shall not modify the definition of the Theme Property Catalog while loading a Theme.

---

# 8. Property Values

The Theme Loader shall preserve the meaning and data type of each Theme property.

Property values shall be interpreted according to the property definition established by the Theme subsystem.

Where applicable, this includes values representing:

- Boolean values.
- Integer values.
- Decimal values.
- Text values.
- Enumerated values.
- Colors.
- Fonts.

The Theme Loader shall not treat all Theme property values as untyped text.

---

# 9. Units

Where a Theme property has an established unit, the Theme Loader shall preserve and validate that unit according to the Theme Property Catalog and Theme specifications.

The Theme Definition File shall not be permitted to redefine the canonical meaning of a Theme property by supplying an unsupported unit.

Unit conversion, if supported in the future, shall require explicit specification.

Version 1 shall not silently reinterpret incompatible units.

---

# 10. Loading Process

Loading a Theme Definition File shall proceed through the following logical stages:

1. Read the Theme Definition File.
2. Parse the file.
3. Validate the file structure.
4. Validate Theme metadata.
5. Identify Theme properties.
6. Validate Theme property values.
7. Translate the hierarchical definition into persistent Theme properties.
8. Submit the complete resolved Theme property set to the Theme Manager.
9. The Theme Manager shall persist the complete Theme through the Database Subsystem.
10. Make the successfully persisted Theme available to the Theme subsystem.

The Theme Loader shall not directly access persistent Theme storage.

Failure at any stage shall terminate the load operation.

A Theme shall become available to the Theme subsystem only after the complete Theme has been successfully persisted.

---

# 11. File Parsing

The Theme Loader shall parse the Theme Definition File using the file format defined by FB-8150.

For Version 1 this format is YAML.

A Theme Definition File that cannot be parsed shall be rejected.

Parsing failure shall not modify the existing Theme.

---

# 12. Structural Validation

The Theme Loader shall verify that the parsed document conforms to the Theme Definition structure defined by FB-8150.

Structural validation shall include:

- Required Theme sections.
- Required metadata.
- Recognised Theme components.
- Recognised Theme properties.
- Correct structural relationships between Theme components.

Unsupported Theme components shall cause the definition to be rejected.

---

# 13. Property Validation

Before persistence, Theme property values shall be validated against the requirements of the Theme subsystem.

Validation shall include, where applicable:

- Property existence.
- Required property presence.
- Property data type.
- Permitted value.
- Permitted unit.
- Enumerated value membership.
- Numeric constraints.
- Theme-specific property constraints.

The Theme Loader shall ensure that invalid Theme property values are not persisted.

Reusable and detailed Theme validation behaviour shall be provided by the Theme Validator defined by the Theme subsystem architecture.

The Theme Loader may invoke the Theme Validator when that component is available, but shall not duplicate its responsibilities.

---

# 14. Complete Theme Definition

A Theme Definition File shall represent a complete Theme definition as required by FB-8150.

The loader shall not depend upon arbitrary undocumented values to complete an otherwise incomplete Theme Definition File.

Required Theme properties shall therefore be present or otherwise resolvable according to the approved Theme specifications.

---

# 15. Persistent Representation

The Theme Loader shall translate the hierarchical Theme Definition File into the persistent Theme property representation required by the Theme subsystem.

The Theme Loader shall prepare the complete resolved Theme property set for persistence.

The Theme Loader shall not directly access the `theme_property` table.

Persistence of the resolved Theme property set shall be performed through the Theme Manager, which owns the Theme persistence boundary defined by FB-8400.

The Theme Definition File shall remain independent of the relational database structure.

The mapping between:

    Theme Definition hierarchy

and:

    theme_property

is an internal responsibility of the Theme subsystem.

The Theme Definition File shall represent the logical Theme structure and shall not expose relational database implementation details.

Changes to the internal persistence implementation shall not require Theme Definition Files to mirror the database schema.

---
# 16. Theme Property Mapping

The Theme Loader shall use an explicit Version 1 mapping between the hierarchical Theme Definition and persistent `theme_property` records.

The mapping shall define, for each persistent Theme value:

- Theme Definition path.
- `theme_property.code`.
- `property_group`.
- `data_type`.
- `unit`.
- `classification`.

The mapping shall be controlled by the Theme subsystem.

The Theme Loader shall not derive persistent property codes mechanically from Theme Definition paths.

The Theme Definition hierarchy and the persistent Theme Property vocabulary intentionally serve different purposes and therefore shall remain independently defined.

For example:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `person_box.geometry.width` | `PERSON_BOX.WIDTH` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |

The complete Version 1 mapping shall be defined by this specification before Theme persistence is implemented.

## 16.1 Page Property Mapping

Version 1 Page properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `page.physical_dimensions.width` | `PAGE.WIDTH` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.physical_dimensions.height` | `PAGE.HEIGHT` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.physical_dimensions.orientation` | `PAGE.ORIENTATION` | `PAGE` | `ENUM` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.margins.top` | `PAGE.MARGIN_TOP` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.margins.bottom` | `PAGE.MARGIN_BOTTOM` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.margins.inside` | `PAGE.MARGIN_INSIDE` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.margins.outside` | `PAGE.MARGIN_OUTSIDE` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.regions.header.height` | `PAGE.HEADER_HEIGHT` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.regions.header.padding` | `PAGE.HEADER_PADDING` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.regions.content.padding` | `PAGE.CONTENT_PADDING` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.regions.footer.height` | `PAGE.FOOTER_HEIGHT` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.regions.footer.padding` | `PAGE.FOOTER_PADDING` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `page.background.background_color` | `PAGE.BACKGROUND_COLOR` | `PAGE` | `COLOR` | — | `USER_CONFIGURABLE` |
| `page.background.background_image` | `PAGE.BACKGROUND_IMAGE` | `PAGE` | `TEXT` | — | `OPTIONAL_USER_CONFIGURABLE` |
| `page.border.visible` | `PAGE.BORDER_VISIBLE` | `PAGE` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `page.border.width` | `PAGE.BORDER_WIDTH` | `PAGE` | `DECIMAL` | `pt` | `USER_CONFIGURABLE` |
| `page.border.style` | `PAGE.BORDER_STYLE` | `PAGE` | `ENUM` | — | `USER_CONFIGURABLE` |
| `page.border.color` | `PAGE.BORDER_COLOR` | `PAGE` | `COLOR` | — | `USER_CONFIGURABLE` |
| `page.border.corner_radius` | `PAGE.BORDER_CORNER_RADIUS` | `PAGE` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |

Image-valued Page properties store the logical Image Asset reference rather than the physical image file.

## 16.2 Chart Property Mapping

Version 1 Chart properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `chart.background.background_color` | `CHART.BACKGROUND_COLOR` | `CHART` | `COLOR` | — | `USER_CONFIGURABLE` |
| `chart.background.background_image` | `CHART.BACKGROUND_IMAGE` | `CHART` | `TEXT` | — | `OPTIONAL_USER_CONFIGURABLE` |
| `chart.spacing.margin.top` | `CHART.MARGIN_TOP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.margin.bottom` | `CHART.MARGIN_BOTTOM` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.margin.left` | `CHART.MARGIN_LEFT` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.margin.right` | `CHART.MARGIN_RIGHT` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.padding.top` | `CHART.PADDING_TOP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.padding.bottom` | `CHART.PADDING_BOTTOM` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.padding.left` | `CHART.PADDING_LEFT` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.padding.right` | `CHART.PADDING_RIGHT` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.border.visible` | `CHART.BORDER_VISIBLE` | `CHART` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `chart.border.width` | `CHART.BORDER_WIDTH` | `CHART` | `DECIMAL` | `pt` | `USER_CONFIGURABLE` |
| `chart.border.style` | `CHART.BORDER_STYLE` | `CHART` | `ENUM` | — | `USER_CONFIGURABLE` |
| `chart.border.color` | `CHART.BORDER_COLOR` | `CHART` | `COLOR` | — | `USER_CONFIGURABLE` |
| `chart.border.corner_radius` | `CHART.BORDER_CORNER_RADIUS` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |
| `chart.title.visible` | `CHART.TITLE_VISIBLE` | `CHART` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `chart.title.position` | `CHART.TITLE_POSITION` | `CHART` | `ENUM` | — | `USER_CONFIGURABLE` |
| `chart.title.typography.font` | `CHART.TITLE_FONT` | `CHART` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.title.typography.size` | `CHART.TITLE_FONT_SIZE` | `CHART` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.title.typography.weight` | `CHART.TITLE_FONT_WEIGHT` | `CHART` | `ENUM` | — | `USER_CONFIGURABLE` |
| `chart.title.typography.color` | `CHART.TITLE_COLOR` | `CHART` | `COLOR` | — | `USER_CONFIGURABLE` |
| `chart.title.alignment` | `CHART.TITLE_ALIGNMENT` | `CHART` | `ENUM` | — | `USER_CONFIGURABLE` |
| `chart.title.spacing.top_margin` | `CHART.TITLE_MARGIN_TOP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.title.spacing.bottom_margin` | `CHART.TITLE_MARGIN_BOTTOM` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.layout.sibling_gap` | `CHART.SIBLING_GAP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.layout.generation_gap` | `CHART.GENERATION_GAP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.layout.spouse_gap` | `CHART.SPOUSE_GAP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.layout.child_row_gap` | `CHART.CHILD_ROW_GAP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `chart.spacing.layout.family_gap` | `CHART.FAMILY_GAP` | `CHART` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |

Image-valued Chart properties store the logical Image Asset reference rather than the physical image file.

Chart properties define presentation inputs only. They shall not persist calculated family-tree positions, connector routes, pagination results or other Layout Engine outputs.

## 16.3 Person Box Property Mapping

### 16.3.1 Shared Geometry and Interior Layout

Version 1 Person Box geometry and interior layout properties are shared by all Presentation Variants.

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `person_box.geometry.width` | `PERSON_BOX.WIDTH` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.geometry.height` | `PERSON_BOX.HEIGHT` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.interior_layout.padding.top` | `PERSON_BOX.PADDING_TOP` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |
| `person_box.interior_layout.padding.bottom` | `PERSON_BOX.PADDING_BOTTOM` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |
| `person_box.interior_layout.padding.left` | `PERSON_BOX.PADDING_LEFT` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |
| `person_box.interior_layout.padding.right` | `PERSON_BOX.PADDING_RIGHT` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |

Shared Person Box geometry and interior layout properties apply equally to the Default, Male and Female Presentation Variants.

### 16.3.2 Default Presentation Variant

The Default Presentation Variant defines the fallback Person Box appearance.

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `person_box.presentation_variants.default.fill.background_color` | `PERSON_BOX.DEFAULT.BACKGROUND_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.border.visible` | `PERSON_BOX.DEFAULT.BORDER_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.border.width` | `PERSON_BOX.DEFAULT.BORDER_WIDTH` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.border.style` | `PERSON_BOX.DEFAULT.BORDER_STYLE` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.border.color` | `PERSON_BOX.DEFAULT.BORDER_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.border.corner_radius` | `PERSON_BOX.DEFAULT.BORDER_CORNER_RADIUS` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.name.visible` | `PERSON_BOX.DEFAULT.NAME_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.name.typography.font` | `PERSON_BOX.DEFAULT.NAME_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.default.name.typography.size` | `PERSON_BOX.DEFAULT.NAME_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.default.name.typography.weight` | `PERSON_BOX.DEFAULT.NAME_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.name.typography.color` | `PERSON_BOX.DEFAULT.NAME_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.name.alignment` | `PERSON_BOX.DEFAULT.NAME_ALIGNMENT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.name.layout.line_spacing` | `PERSON_BOX.DEFAULT.NAME_LINE_SPACING` | `PERSON_BOX` | `DECIMAL` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.default.birth.visible` | `PERSON_BOX.DEFAULT.BIRTH_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.death.visible` | `PERSON_BOX.DEFAULT.DEATH_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.life.typography.font` | `PERSON_BOX.DEFAULT.LIFE_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.default.life.typography.size` | `PERSON_BOX.DEFAULT.LIFE_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.default.life.typography.weight` | `PERSON_BOX.DEFAULT.LIFE_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.life.typography.color` | `PERSON_BOX.DEFAULT.LIFE_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.life.alignment` | `PERSON_BOX.DEFAULT.LIFE_ALIGNMENT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.life.position` | `PERSON_BOX.DEFAULT.LIFE_POSITION` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.publication_number.visible` | `PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.publication_number.position` | `PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_POSITION` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.publication_number.typography.font` | `PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.default.publication_number.typography.size` | `PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.default.publication_number.typography.weight` | `PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.default.publication_number.typography.color` | `PERSON_BOX.DEFAULT.PUBLICATION_NUMBER_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |

The Default Presentation Variant shall provide a complete Person Box visual appearance independent of the Male and Female variants.

### 16.3.3 Male Presentation Variant

The Male Presentation Variant defines the Person Box appearance used when the application selects the Male variant.

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `person_box.presentation_variants.male.fill.background_color` | `PERSON_BOX.MALE.BACKGROUND_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.border.visible` | `PERSON_BOX.MALE.BORDER_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.border.width` | `PERSON_BOX.MALE.BORDER_WIDTH` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.border.style` | `PERSON_BOX.MALE.BORDER_STYLE` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.border.color` | `PERSON_BOX.MALE.BORDER_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.border.corner_radius` | `PERSON_BOX.MALE.BORDER_CORNER_RADIUS` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.name.visible` | `PERSON_BOX.MALE.NAME_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.name.typography.font` | `PERSON_BOX.MALE.NAME_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.male.name.typography.size` | `PERSON_BOX.MALE.NAME_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.male.name.typography.weight` | `PERSON_BOX.MALE.NAME_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.name.typography.color` | `PERSON_BOX.MALE.NAME_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.name.alignment` | `PERSON_BOX.MALE.NAME_ALIGNMENT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.name.layout.line_spacing` | `PERSON_BOX.MALE.NAME_LINE_SPACING` | `PERSON_BOX` | `DECIMAL` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.male.birth.visible` | `PERSON_BOX.MALE.BIRTH_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.death.visible` | `PERSON_BOX.MALE.DEATH_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.life.typography.font` | `PERSON_BOX.MALE.LIFE_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.male.life.typography.size` | `PERSON_BOX.MALE.LIFE_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.male.life.typography.weight` | `PERSON_BOX.MALE.LIFE_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.life.typography.color` | `PERSON_BOX.MALE.LIFE_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.life.alignment` | `PERSON_BOX.MALE.LIFE_ALIGNMENT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.life.position` | `PERSON_BOX.MALE.LIFE_POSITION` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.publication_number.visible` | `PERSON_BOX.MALE.PUBLICATION_NUMBER_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.publication_number.position` | `PERSON_BOX.MALE.PUBLICATION_NUMBER_POSITION` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.publication_number.typography.font` | `PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.male.publication_number.typography.size` | `PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.male.publication_number.typography.weight` | `PERSON_BOX.MALE.PUBLICATION_NUMBER_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.male.publication_number.typography.color` | `PERSON_BOX.MALE.PUBLICATION_NUMBER_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |

The Male Presentation Variant shall define a complete Person Box visual appearance independently of the Default and Female variants.

### 16.3.4 Female Presentation Variant

The Female Presentation Variant defines the Person Box appearance used when the application selects the Female variant.

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `person_box.presentation_variants.female.fill.background_color` | `PERSON_BOX.FEMALE.BACKGROUND_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.border.visible` | `PERSON_BOX.FEMALE.BORDER_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.border.width` | `PERSON_BOX.FEMALE.BORDER_WIDTH` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.border.style` | `PERSON_BOX.FEMALE.BORDER_STYLE` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.border.color` | `PERSON_BOX.FEMALE.BORDER_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.border.corner_radius` | `PERSON_BOX.FEMALE.BORDER_CORNER_RADIUS` | `PERSON_BOX` | `DECIMAL` | `mm` | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.name.visible` | `PERSON_BOX.FEMALE.NAME_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.name.typography.font` | `PERSON_BOX.FEMALE.NAME_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.female.name.typography.size` | `PERSON_BOX.FEMALE.NAME_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.female.name.typography.weight` | `PERSON_BOX.FEMALE.NAME_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.name.typography.color` | `PERSON_BOX.FEMALE.NAME_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.name.alignment` | `PERSON_BOX.FEMALE.NAME_ALIGNMENT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.name.layout.line_spacing` | `PERSON_BOX.FEMALE.NAME_LINE_SPACING` | `PERSON_BOX` | `DECIMAL` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.female.birth.visible` | `PERSON_BOX.FEMALE.BIRTH_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.death.visible` | `PERSON_BOX.FEMALE.DEATH_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.life.typography.font` | `PERSON_BOX.FEMALE.LIFE_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.female.life.typography.size` | `PERSON_BOX.FEMALE.LIFE_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.female.life.typography.weight` | `PERSON_BOX.FEMALE.LIFE_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.life.typography.color` | `PERSON_BOX.FEMALE.LIFE_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.life.alignment` | `PERSON_BOX.FEMALE.LIFE_ALIGNMENT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.life.position` | `PERSON_BOX.FEMALE.LIFE_POSITION` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.publication_number.visible` | `PERSON_BOX.FEMALE.PUBLICATION_NUMBER_VISIBLE` | `PERSON_BOX` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.publication_number.position` | `PERSON_BOX.FEMALE.PUBLICATION_NUMBER_POSITION` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.publication_number.typography.font` | `PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT` | `PERSON_BOX` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.female.publication_number.typography.size` | `PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT_SIZE` | `PERSON_BOX` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `person_box.presentation_variants.female.publication_number.typography.weight` | `PERSON_BOX.FEMALE.PUBLICATION_NUMBER_FONT_WEIGHT` | `PERSON_BOX` | `ENUM` | — | `USER_CONFIGURABLE` |
| `person_box.presentation_variants.female.publication_number.typography.color` | `PERSON_BOX.FEMALE.PUBLICATION_NUMBER_COLOR` | `PERSON_BOX` | `COLOR` | — | `USER_CONFIGURABLE` |

The Female Presentation Variant shall define a complete Person Box visual appearance independently of the Default and Male variants.

## 16.4 Relationship Lines Property Mapping

Version 1 Relationship Line properties shall use independent persistent properties for Parent–Child and Spouse relationships.

### 16.4.1 Parent–Child Relationship

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `relationship_lines.parent_child.width` | `RELATIONSHIP_LINES.PARENT_CHILD.WIDTH` | `RELATIONSHIP_LINES` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `relationship_lines.parent_child.style` | `RELATIONSHIP_LINES.PARENT_CHILD.STYLE` | `RELATIONSHIP_LINES` | `ENUM` | — | `USER_CONFIGURABLE` |
| `relationship_lines.parent_child.color` | `RELATIONSHIP_LINES.PARENT_CHILD.COLOR` | `RELATIONSHIP_LINES` | `COLOR` | — | `USER_CONFIGURABLE` |

### 16.4.2 Spouse Relationship

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `relationship_lines.spouse.width` | `RELATIONSHIP_LINES.SPOUSE.WIDTH` | `RELATIONSHIP_LINES` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `relationship_lines.spouse.style` | `RELATIONSHIP_LINES.SPOUSE.STYLE` | `RELATIONSHIP_LINES` | `ENUM` | — | `USER_CONFIGURABLE` |
| `relationship_lines.spouse.color` | `RELATIONSHIP_LINES.SPOUSE.COLOR` | `RELATIONSHIP_LINES` | `COLOR` | — | `USER_CONFIGURABLE` |

Relationship Line properties define presentation only.

The Theme Loader shall not persist routing coordinates, connector paths, collision-avoidance results, connection points, or other Layout Engine outputs.

## 16.5 Publication Property Mapping

### 16.5.1 Cover

Version 1 Cover properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `publication.cover.background.background_color` | `PUBLICATION_ELEMENTS.COVER.BACKGROUND_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.cover.background.background_image` | `PUBLICATION_ELEMENTS.COVER.BACKGROUND_IMAGE` | `PUBLICATION_ELEMENTS` | `TEXT` | — | `OPTIONAL_USER_CONFIGURABLE` |
| `publication.cover.border.visible` | `PUBLICATION_ELEMENTS.COVER.BORDER_VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.cover.border.width` | `PUBLICATION_ELEMENTS.COVER.BORDER_WIDTH` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE` |
| `publication.cover.border.style` | `PUBLICATION_ELEMENTS.COVER.BORDER_STYLE` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.cover.border.color` | `PUBLICATION_ELEMENTS.COVER.BORDER_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.cover.title.visible` | `PUBLICATION_ELEMENTS.COVER.TITLE_VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.cover.title.font` | `PUBLICATION_ELEMENTS.COVER.TITLE_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.cover.title.size` | `PUBLICATION_ELEMENTS.COVER.TITLE_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.cover.title.weight` | `PUBLICATION_ELEMENTS.COVER.TITLE_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.cover.title.color` | `PUBLICATION_ELEMENTS.COVER.TITLE_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.cover.title.alignment` | `PUBLICATION_ELEMENTS.COVER.TITLE_ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.cover.subtitle.visible` | `PUBLICATION_ELEMENTS.COVER.SUBTITLE_VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.cover.subtitle.font` | `PUBLICATION_ELEMENTS.COVER.SUBTITLE_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.cover.subtitle.size` | `PUBLICATION_ELEMENTS.COVER.SUBTITLE_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.cover.subtitle.weight` | `PUBLICATION_ELEMENTS.COVER.SUBTITLE_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.cover.subtitle.color` | `PUBLICATION_ELEMENTS.COVER.SUBTITLE_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.cover.subtitle.alignment` | `PUBLICATION_ELEMENTS.COVER.SUBTITLE_ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |

Image-valued Cover properties store the logical Image Asset reference rather than the physical image file.

The Theme controls Cover presentation only. Publication title and subtitle content are supplied by the Publication subsystem.

### 16.5.2 Text Sections

Version 1 Text Section properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `publication.text_sections.heading.font` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.HEADING_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.text_sections.heading.size` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.HEADING_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.text_sections.heading.weight` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.HEADING_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.text_sections.heading.color` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.HEADING_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.text_sections.heading.alignment` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.HEADING_ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.text_sections.body.font` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.BODY_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.text_sections.body.size` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.BODY_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.text_sections.body.weight` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.BODY_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.text_sections.body.color` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.BODY_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.text_sections.body.alignment` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.BODY_ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.text_sections.body.line_spacing` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.BODY_LINE_SPACING` | `PUBLICATION_ELEMENTS` | `DECIMAL` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.text_sections.spacing.paragraph_spacing` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.PARAGRAPH_SPACING` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.text_sections.spacing.section_top_margin` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.SECTION_TOP_MARGIN` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.text_sections.spacing.section_bottom_margin` | `PUBLICATION_ELEMENTS.TEXT_SECTIONS.SECTION_BOTTOM_MARGIN` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |

Text Section properties provide a shared presentation model for Introduction, Dedication, Acknowledgements and Explanatory Text.

The Theme controls presentation only. The corresponding authored content remains the responsibility of the Publication subsystem.

### 16.5.3 Footer

Version 1 Footer properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `publication.footer.visible` | `PUBLICATION_ELEMENTS.FOOTER.VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.footer.border.visible` | `PUBLICATION_ELEMENTS.FOOTER.BORDER_VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.footer.border.width` | `PUBLICATION_ELEMENTS.FOOTER.BORDER_WIDTH` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE` |
| `publication.footer.border.style` | `PUBLICATION_ELEMENTS.FOOTER.BORDER_STYLE` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.footer.border.color` | `PUBLICATION_ELEMENTS.FOOTER.BORDER_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.footer.background.background_color` | `PUBLICATION_ELEMENTS.FOOTER.BACKGROUND_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.footer.typography.font` | `PUBLICATION_ELEMENTS.FOOTER.FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.footer.typography.size` | `PUBLICATION_ELEMENTS.FOOTER.FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.footer.typography.weight` | `PUBLICATION_ELEMENTS.FOOTER.FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.footer.typography.color` | `PUBLICATION_ELEMENTS.FOOTER.TEXT_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.footer.alignment` | `PUBLICATION_ELEMENTS.FOOTER.ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |

Footer properties define presentation only.

The Footer Region geometry belongs to the Page component. Footer content is supplied by the Publication subsystem.

### 16.5.4 Page Numbers

Version 1 Page Number properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `publication.page_numbers.visible` | `PUBLICATION_ELEMENTS.PAGE_NUMBERS.VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.page_numbers.position` | `PUBLICATION_ELEMENTS.PAGE_NUMBERS.POSITION` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.page_numbers.alignment` | `PUBLICATION_ELEMENTS.PAGE_NUMBERS.ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.page_numbers.typography.font` | `PUBLICATION_ELEMENTS.PAGE_NUMBERS.FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.page_numbers.typography.size` | `PUBLICATION_ELEMENTS.PAGE_NUMBERS.FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.page_numbers.typography.weight` | `PUBLICATION_ELEMENTS.PAGE_NUMBERS.FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.page_numbers.typography.color` | `PUBLICATION_ELEMENTS.PAGE_NUMBERS.COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |

Page Number properties define presentation only.

The actual page-number values are generated by the Publication subsystem. The selected position determines whether page numbers are rendered in the Header or Footer region.

### 16.5.5 Table of Contents

Version 1 Table of Contents properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `publication.table_of_contents.visible` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.heading.font` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.HEADING_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.table_of_contents.heading.size` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.HEADING_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.table_of_contents.heading.weight` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.HEADING_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.heading.color` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.HEADING_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.heading.alignment` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.HEADING_ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.entry.font` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.ENTRY_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.table_of_contents.entry.size` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.ENTRY_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.table_of_contents.entry.weight` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.ENTRY_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.entry.color` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.ENTRY_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.page_number.font` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.PAGE_NUMBER_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.table_of_contents.page_number.size` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.PAGE_NUMBER_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `publication.table_of_contents.page_number.weight` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.PAGE_NUMBER_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.page_number.color` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.PAGE_NUMBER_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.leader_dots.visible` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.LEADER_DOTS_VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `publication.table_of_contents.spacing.entry_spacing` | `PUBLICATION_ELEMENTS.TABLE_OF_CONTENTS.ENTRY_SPACING` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |

Table of Contents properties define presentation only.

The Publication subsystem supplies the entries and their page numbers. The Layout Engine is responsible for placing the Table of Contents across one or more pages when required.

## 16.6 Index Property Mapping

Version 1 Index properties shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `index.presentation.visible` | `PUBLICATION_ELEMENTS.INDEX.VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `index.presentation.heading.font` | `PUBLICATION_ELEMENTS.INDEX.HEADING_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.heading.size` | `PUBLICATION_ELEMENTS.INDEX.HEADING_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.heading.weight` | `PUBLICATION_ELEMENTS.INDEX.HEADING_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `index.presentation.heading.color` | `PUBLICATION_ELEMENTS.INDEX.HEADING_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `index.presentation.heading.alignment` | `PUBLICATION_ELEMENTS.INDEX.HEADING_ALIGNMENT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `index.presentation.entry.font` | `PUBLICATION_ELEMENTS.INDEX.ENTRY_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.entry.size` | `PUBLICATION_ELEMENTS.INDEX.ENTRY_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.entry.weight` | `PUBLICATION_ELEMENTS.INDEX.ENTRY_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `index.presentation.entry.color` | `PUBLICATION_ELEMENTS.INDEX.ENTRY_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `index.presentation.publication_number.visible` | `PUBLICATION_ELEMENTS.INDEX.PUBLICATION_NUMBER_VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `index.presentation.publication_number.font` | `PUBLICATION_ELEMENTS.INDEX.PUBLICATION_NUMBER_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.publication_number.size` | `PUBLICATION_ELEMENTS.INDEX.PUBLICATION_NUMBER_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.publication_number.weight` | `PUBLICATION_ELEMENTS.INDEX.PUBLICATION_NUMBER_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `index.presentation.publication_number.color` | `PUBLICATION_ELEMENTS.INDEX.PUBLICATION_NUMBER_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `index.presentation.page_number.font` | `PUBLICATION_ELEMENTS.INDEX.PAGE_NUMBER_FONT` | `PUBLICATION_ELEMENTS` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.page_number.size` | `PUBLICATION_ELEMENTS.INDEX.PAGE_NUMBER_FONT_SIZE` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `pt` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.page_number.weight` | `PUBLICATION_ELEMENTS.INDEX.PAGE_NUMBER_FONT_WEIGHT` | `PUBLICATION_ELEMENTS` | `ENUM` | — | `USER_CONFIGURABLE` |
| `index.presentation.page_number.color` | `PUBLICATION_ELEMENTS.INDEX.PAGE_NUMBER_COLOR` | `PUBLICATION_ELEMENTS` | `COLOR` | — | `USER_CONFIGURABLE` |
| `index.presentation.leader_dots.visible` | `PUBLICATION_ELEMENTS.INDEX.LEADER_DOTS_VISIBLE` | `PUBLICATION_ELEMENTS` | `BOOLEAN` | — | `USER_CONFIGURABLE` |
| `index.presentation.layout.columns` | `PUBLICATION_ELEMENTS.INDEX.COLUMNS` | `PUBLICATION_ELEMENTS` | `INTEGER` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `index.presentation.layout.entry_spacing` | `PUBLICATION_ELEMENTS.INDEX.ENTRY_SPACING` | `PUBLICATION_ELEMENTS` | `DECIMAL` | `mm` | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |

Index properties define presentation only.

The Publication subsystem determines the individuals included in the Index together with their Publication Numbers and page numbers.

Version 1 shall permit only one-column and two-column Index layouts.

---
## 16.7 Assets Property Mapping

Version 1 Theme Assets shall use the following mapping:

| Theme Definition Path | Code | Group | Data Type | Unit | Classification |
|---|---|---|---|---|---|
| `assets.fonts.primary` | `ASSETS.FONT_PRIMARY` | `TYPOGRAPHY` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `assets.fonts.secondary` | `ASSETS.FONT_SECONDARY` | `TYPOGRAPHY` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `assets.fonts.monospace` | `ASSETS.FONT_MONOSPACE` | `TYPOGRAPHY` | `FONT` | — | `USER_CONFIGURABLE_SYSTEM_ENFORCED` |
| `assets.symbols.birth` | `ASSETS.SYMBOL_BIRTH` | `PUBLICATION_ELEMENTS` | `TEXT` | — | `USER_CONFIGURABLE` |
| `assets.symbols.death` | `ASSETS.SYMBOL_DEATH` | `PUBLICATION_ELEMENTS` | `TEXT` | — | `USER_CONFIGURABLE` |
| `assets.images.background` | `ASSETS.IMAGE_BACKGROUND` | `PUBLICATION_ELEMENTS` | `TEXT` | — | `OPTIONAL_USER_CONFIGURABLE` |
| `assets.images.watermark` | `ASSETS.IMAGE_WATERMARK` | `PUBLICATION_ELEMENTS` | `TEXT` | — | `OPTIONAL_USER_CONFIGURABLE` |
| `assets.images.publisher_logo` | `ASSETS.IMAGE_PUBLISHER_LOGO` | `PUBLICATION_ELEMENTS` | `TEXT` | — | `OPTIONAL_USER_CONFIGURABLE` |
| `assets.images.family_crest` | `ASSETS.IMAGE_FAMILY_CREST` | `PUBLICATION_ELEMENTS` | `TEXT` | — | `OPTIONAL_USER_CONFIGURABLE` |

Asset properties store logical Theme Asset references or identifiers rather than physical asset files.

Font Asset properties identify the logical font resources used by presentation components.

Symbol Asset properties identify the logical symbols used by Theme presentation.

Image Asset properties identify logical image resources and may have no current value.

The Theme Loader shall persist Asset properties together with presentation properties so that the complete runtime Theme can be reconstructed independently of the original Theme Definition File.

---

# 17. Loading Atomicity

A Theme load shall either succeed completely or fail without replacing the existing Theme.

The Theme Loader shall submit the complete resolved Theme property set as one logical Theme replacement operation.

The Theme Manager shall persist that replacement atomically through the Database Subsystem.

Conceptually:

    Existing Theme
          │
          │
    Load new definition
          │
       ┌──┴──┐
       │     │
     Valid Invalid
       │     │
       ▼     ▼
      New   Existing
     Theme   Theme
             preserved

If persistence of the replacement Theme fails, the existing persistent Theme shall remain unchanged.

A partially loaded Theme shall not become the current Theme.

---

# 18. Failure Behaviour

The Theme Definition File shall be rejected when loading cannot be completed successfully.

Reasons for rejection include:

- The file cannot be read.
- The file cannot be parsed.
- Required metadata is missing.
- Required Theme properties are missing.
- Unsupported Theme properties are present.
- Property values are invalid.
- Unsupported Theme components are present.
- The Theme Definition format version is unsupported.

The existing Theme shall remain unchanged when loading fails.

---

# 19. Format Version

Theme Definition Files shall include the format/version information required by FB-8150.

The Theme Loader shall determine whether the supplied Theme Definition File version is supported.

Unsupported versions shall be rejected.

The Theme Loader shall not silently interpret an unsupported Theme Definition File as another version.

---

# 20. Default Theme

The built-in default Theme shall be represented by a Theme Definition File conforming to FB-8150.

The default Theme shall be loadable through the Theme Loader.

The Theme Loader shall not require a separate Theme representation solely for the built-in default Theme.

---

# 21. Relationship to Theme Object Model

FB-8200 defines the logical Theme Object Model.

Theme Definition Files mirror the logical Theme structure defined by FB-8200.

The Theme Loader shall use this correspondence when translating Theme Definition Files into persistent Theme properties.

The Theme Loader shall not construct Theme Objects.

Construction of Theme Objects from persistent Theme properties is outside the responsibility of the Theme Loader and shall remain governed by the Theme architecture.

The Theme Loader shall not redefine or extend the Theme Object Model.

---

# 22. Relationship to Theme Manager

The Theme Loader is responsible for loading and interpreting Theme definitions.

The Theme Loader shall resolve and prepare the complete Theme property set derived from a Theme Definition File.

The Theme Manager owns the Theme persistence boundary.

The Theme Loader shall submit the complete resolved Theme property set to the Theme Manager for persistence.

The Theme Manager shall persist the Theme through the Database Subsystem within the project context established by the Project subsystem.

The Theme Loader shall not directly access persistent Theme storage, the Database Subsystem or the active project database.

Following successful persistence, the Theme Manager shall make the newly loaded Theme available to Theme consumers according to the Theme architecture.

The Theme Loader shall not assume the responsibilities of the Theme Manager.

---

# 23. Relationship to Theme Validator

The Theme Loader and Theme Validator have separate responsibilities.

The Theme Loader is responsible for controlling the Theme loading process.

The Theme Validator is responsible for reusable validation of Theme definitions and Theme property values.

The Theme Loader shall use the Theme Validator to determine whether a Theme Definition is valid before persistence.

An invalid Theme Definition shall not be persisted.

The Theme Loader shall not duplicate validation rules owned by the Theme Validator.

---

# 24. Relationship to Layout and Rendering

The Theme Loader shall not perform family-tree layout.

It shall not:

- Calculate Person Box coordinates.
- Determine generation positions.
- Route relationship lines.
- Allocate chart geometry.
- Determine page breaks.
- Generate SVG.
- Generate HTML.
- Generate CSS.
- Render publication output.

The Theme Loader loads Theme information.

Layout and rendering components consume Theme information according to their respective specifications.

---

# 25. Version 1 Boundaries

Version 1 of the Theme Loader shall support the Theme architecture defined for the current Family Book Theme subsystem.

The Theme Loader shall not introduce:

- Theme inheritance.
- Theme packages.
- Theme export.
- Multiple named active Themes.
- Project-specific Theme inheritance.
- Publication-specific Theme overrides.
- Theme Version persistence.

Such capabilities require explicit future specification before implementation.

---

# 26. Implementation Requirements

The Theme Loader implementation shall:

- Reside within the Theme subsystem.
- Use the existing Theme Definition structure.
- Use the existing Theme Property Catalog.
- Preserve separation between external Theme representation and database representation.
- Avoid exposing relational database details in Theme Definition Files.
- Fail deterministically when a Theme cannot be loaded.
- Preserve the current Theme following a failed load.

Implementation-specific class names and internal helper structures are not prescribed by this specification unless required by another approved specification.

---

# 27. Verification

The Theme Loader shall be considered successfully implemented for FB-T05 when a valid Theme Definition File can be loaded successfully.

FB-T05 verification shall demonstrate that:

1. The Theme Loader can read a Theme Definition File.
2. The Version 1 YAML definition can be parsed.
3. The hierarchical Theme definition can be translated into persistent Theme properties.
4. The resulting values can be stored in `theme_property`.
5. The stored Theme property values correspond to the values supplied by the Theme Definition File.
6. A failed load does not replace or partially modify the existing Theme.

Comprehensive validation testing is outside the scope of FB-T05 and shall be performed as part of FB-T06 — Theme Validator.

---

# 28. Future Extensions

Future versions may extend Theme loading to support capabilities explicitly approved by later Theme specifications.

Possible extensions identified by the Theme Definition File specification include:

- Theme inheritance.
- Theme packages.
- Theme export.
- Multiple named Themes.
- Project-specific Themes.

These capabilities are outside the scope of Version 1.

---

# 29. Related Specifications

- FB-8000 — Theme Subsystem Overview.
- FB-8100 — Theme Architecture.
- FB-8150 — Theme Definition File Specification.
- FB-8200 — Theme Object Model.
- FB-8250 — Theme Property Catalog.
- FB-8410 — Theme Subsystem Implementation Plan.
