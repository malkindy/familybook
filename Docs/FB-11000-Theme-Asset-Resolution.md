# FB-11000 — Theme Asset Resolution

**Status:** Draft  
**Subsystem:** Theme  
**Primary Consumer:** Publisher  
**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of Theme Asset Resolution is to provide a controlled mechanism
for resolving logical Theme assets into physical resources that can be
consumed during publication rendering.

Theme definitions identify reusable presentation assets through logical
Theme properties. Presentation components reference those logical assets
without depending directly on physical filenames or arbitrary filesystem
paths.

Theme Asset Resolution establishes the boundary between these logical
Theme definitions and the physical resources used by the rendering
pipeline.

The initial implementation defined by this specification concerns image
assets. The first supported image asset is the Theme Background Image,
and the first publication consumer is the Front Cover.

The design shall remain applicable to the other image assets already
defined by the Theme Property Catalog:

- Background Image
- Watermark
- Publisher Logo
- Family Crest

Theme Asset Resolution does not define cover composition, page layout,
image positioning, image scaling, bleed, spine construction, flaps,
imposition, or other physical production behaviour.

---

# 2. Architectural Responsibilities

## 2.1 Theme Responsibility

The Theme subsystem owns the definition of presentation assets used by
Family Book publications.

A Theme identifies reusable image resources through the logical image
asset properties defined by the Theme Property Catalog.

For V1, these logical image asset slots are:

- `background`
- `watermark`
- `publisher_logo`
- `family_crest`

The value assigned to a logical image asset identifies the controlled
physical resource belonging to that Theme.

The Theme does not determine where or how an image is rendered within a
publication component.

---

## 2.2 Presentation Responsibility

Presentation properties determine which logical Theme asset is used by a
particular presentation component.

For example:

```yaml
publication:
  cover:
    background:
      background_image: "background"

---

# 3. Image Asset Model

## 3.1 Logical Image Asset Slots

The Theme Property Catalog defines the logical image asset slots available
to a Theme.

For V1, the image asset slots are:

| Logical Slot | Theme Property |
|---|---|
| `background` | `ASSETS.IMAGE_BACKGROUND` |
| `back_background` | `ASSETS.IMAGE_BACK_BACKGROUND` |
| `watermark` | `ASSETS.IMAGE_WATERMARK` |
| `publisher_logo` | `ASSETS.IMAGE_PUBLISHER_LOGO` |
| `family_crest` | `ASSETS.IMAGE_FAMILY_CREST` |

These slots identify the purpose of an image within the Theme architecture.

They are stable logical identifiers and are independent of physical
filenames.

---

## 3.2 Physical Resource Assignment

A Theme may assign a controlled physical image resource to a logical image
asset slot.

For example:

```yaml
assets:
  images:
    background: "cover-background.jpg"
```

In this definition:

```text
background
```

is the logical image asset slot, while:

```text
cover-background.jpg
```

is the physical resource name assigned to that slot.

The physical resource name is not itself the logical identity of the
asset.

---

## 3.3 Presentation Reference

A presentation property selects a logical image asset by its logical slot.

For example:

```yaml
publication:
  cover:
    background:
      background_image: "background"

    back:
      background:
        background_image: "back_background"
```

The value:

```text
background
```

means:

> use the Theme image asset assigned to the logical `background` slot.

It does not mean:

> load a file named `background`.

The presentation layer therefore remains independent of the physical
resource name.

### Back Cover Content

The Back Cover may contain a Publication-owned text block.

The text content belongs to the Publication subsystem and is not stored
as a Theme property.

The Theme controls the presentation of the Back Cover text, including
its visibility, typography, color, alignment, and placement.

This preserves the separation between:

- Publication content — what the Back Cover says.
- Theme presentation — how the Back Cover content appears.
- Publisher composition — how the Back Cover is assembled and rendered.

The Back Cover background artwork is selected independently through the
`back_background` logical image asset slot.

### Physical Spine Boundary

The logical Publication Cover consists of a Front Cover and a Back Cover.

A physical spine is not modeled as a third logical Cover component.

Spine geometry depends on physical production characteristics and
therefore belongs to the Production subsystem.

The physical composition of:

- Back Cover,
- spine, and
- Front Cover

into a continuous print cover spread is a Production integration
responsibility.

Theme may eventually define visual presentation associated with the
spine, such as typography or background treatment, but Theme does not
determine the physical spine width.

Publisher must not assume or calculate a fixed spine width independently
of Production.

---

## 3.4 Resolution Chain

Image resolution follows the chain:

```text
publication.cover.background.background_image
                    │
                    │ "background"
                    ▼
          ASSETS.IMAGE_BACKGROUND
                    │
                    │ "cover-background.jpg"
                    ▼
          Theme Asset Resolver
                    │
                    ▼
          Physical Image Resource
```

Each stage has a distinct responsibility:

1. the presentation property selects a logical asset;
2. the Theme asset property assigns a physical resource;
3. the resolver validates and locates that resource;
4. the Publisher consumes the resolved resource.

---

## 3.5 Optional Assets

A Theme image asset may be unassigned where the corresponding Theme
property permits no image resource.

For example:

```yaml
assets:
  images:
    background: null
```

A `null` asset definition means that the Theme does not provide that
logical image asset.

This state is distinct from a configured asset whose physical resource is
missing or invalid.

A missing optional asset is therefore not inherently a resolution error.

However, if a presentation property explicitly selects a logical asset
that has no assigned resource, resolution shall fail explicitly rather
than silently substituting another image.

---

## 3.6 No Implicit Substitution

Theme Asset Resolution shall not:

- substitute one logical image asset for another;
- search unrelated directories for a similarly named image;
- guess a resource based on filename similarity;
- select among multiple candidate files;
- silently ignore an explicitly requested but unresolved asset.

Resolution must remain deterministic.

---

# 4. Theme Asset Resource Location

## 4.1 Controlled Resource Location

Version 1 Theme image resources shall be stored within the controlled
Family Book Theme asset directory:

```text
resources/themes/assets/images/
```

Theme Asset Resolution shall resolve image resources only within this
controlled directory.

---

## 4.2 Version 1 Resource Structure

The Version 1 Theme resource structure is:

```text
resources/
└── themes/
    ├── default.yaml
    ├── testing.yaml
    └── assets/
        └── images/
            └── ...
```

Theme Definition Files remain flat resources under:

```text
resources/themes/
```

This preserves the existing Theme discovery and loading architecture.

Physical Theme image resources are maintained separately under the
controlled Theme asset directory.

---

## 4.3 Current Theme Asset Namespace

Family Book Version 1 operates on a single current persistent Theme
configuration.

The Theme asset directory therefore represents the physical resource
namespace available to that current Theme configuration.

The resolver shall not derive an asset directory from:

- the Theme Definition filename;
- Theme display name;
- Theme author;
- Theme metadata;
- database identifiers; or
- other non-persistent Theme Definition identity.

This avoids introducing a runtime dependency on information that is not
part of the persistent Theme configuration.

---

## 4.4 Resource Assignment

An Image Asset property stores the physical resource name relative to the
controlled image asset directory.

For example:

```yaml
assets:
  images:
    background: "cover-background.jpg"
```

The physical resource is therefore resolved as:

```text
resources/themes/assets/images/cover-background.jpg
```

The Theme property shall not contain the complete filesystem path.

---

## 4.5 Controlled Scope

All resolved image resources shall remain within:

```text
resources/themes/assets/images/
```

The resolver shall reject resource assignments that attempt to escape
this controlled scope.

Examples of prohibited resource assignments include:

```text
../cover-background.jpg
../../other-resource/image.png
/absolute/path/image.jpg
```

The resolver shall not resolve arbitrary external filesystem resources.

---

## 4.6 No Implicit Search

The resolver shall not search elsewhere when a configured resource is not
present in the controlled Theme image asset directory.

It shall not:

- search recursively for matching filenames;
- search beside the Theme Definition File;
- search another Family Book resource directory;
- search the project directory;
- search the operating-system filesystem;
- substitute a similarly named resource.

A configured resource either resolves within the controlled Theme image
asset directory or resolution fails.

---

## 4.7 Future Theme Packaging

The Version 1 resource structure does not prevent a future Theme packaging
model in which each Theme Definition and its assets are represented as a
self-contained package.

Such a model would require explicit Theme package identity to survive the
Theme installation and persistence lifecycle.

That identity is not part of the current Version 1 persistent Theme
architecture.

A future packaging model shall therefore be introduced through a separate
architectural extension rather than inferred from Theme filenames or
metadata.

---

# 5. Theme Asset Resolver

## 5.1 Purpose

The Theme Asset Resolver provides the controlled boundary through which a
logical Theme Image Asset is resolved to a physical image resource.

The resolver shall perform resource resolution only.

It shall not determine:

- which image a presentation component should use;
- where an image is positioned;
- how an image is scaled or cropped;
- cover geometry;
- page geometry;
- bleed;
- production imposition.

Those responsibilities remain with the appropriate presentation,
Publisher, and Production components.

---

## 5.2 Resolver Input

For V1, resolution requires:

1. the applicable Theme resource identity;
2. the logical image asset slot;
3. the physical resource assignment associated with that slot.

Conceptually:

```text
Theme Resource : default
Logical Slot   : background
Resource       : cover-background.jpg
```

The resolver shall not infer any of these values from unrelated files or
directories.

---

## 5.3 Resolver Output

Successful resolution shall return a validated physical resource that can
be consumed by the publication rendering pipeline.

The returned resource shall identify an existing file within the
controlled asset scope of the applicable Theme.

Conceptually:

```text
ThemeAssetResolver.resolve_image(...)
        │
        ▼
Resolved Theme Image Resource
```

The exact Python representation of the resolved resource is an
implementation decision and shall be defined during implementation.

The architectural contract does not require the Publisher to understand
how the physical resource was located.

---

## 5.4 Resolution Procedure

For an assigned image asset, the resolver shall:

1. identify the controlled image directory for the applicable Theme;
2. interpret the configured resource as relative to that controlled
   directory;
3. construct the candidate physical resource;
4. ensure that the candidate remains within the controlled Theme asset
   scope;
5. verify that the candidate exists;
6. verify that the candidate is a regular file;
7. verify that the resource type is supported;
8. return the validated resource.

If any required validation fails, resolution shall fail explicitly.

---

## 5.5 Deterministic Resolution

Resolution shall produce at most one result.

The resolver shall not:

- recursively search for matching filenames;
- try alternative filenames;
- guess file extensions;
- search another Theme;
- search global image directories;
- select the first matching candidate;
- substitute a default image.

The configured Theme resource assignment determines the single candidate
resource.

---

## 5.6 Resolution Failure

Resolution failure shall be distinguishable from an unassigned optional
asset.

Examples of resolution failure include:

- configured resource does not exist;
- configured resource is not a regular file;
- configured resource escapes the Theme asset scope;
- configured resource uses an unsupported image type;
- configured resource is otherwise invalid for Theme Asset Resolution.

A configured but unresolved asset shall not silently become `null`.

---

## 5.7 No Rendering Side Effects

The resolver shall not modify the physical image resource.

In particular, resolution shall not:

- resize images;
- crop images;
- convert image formats;
- alter image colour spaces;
- change image resolution;
- generate derivative files;
- perform PDF production processing.

Such operations, where required, belong to later rendering or Production
responsibilities.

Theme Asset Resolution establishes resource identity and validity only.

---

# 6. Supported Image Resources

## 6.1 Version 1 Scope

Version 1 of Theme Asset Resolution supports raster image resources.

The initially supported physical image formats are:

- JPEG
- PNG

This scope is sufficient for the initial Background Image implementation
and for photographic or raster artwork used by the Front Cover.

Support by the underlying rendering technology does not by itself make an
image format part of the Family Book Theme Asset Resolution contract.

---

## 6.2 JPEG Resources

JPEG resources shall be recognized using the controlled file extensions:

```text
.jpg
.jpeg
```

Extension matching shall be case-insensitive.

JPEG is intended primarily for continuous-tone photographic and
illustrated raster content.

The resolver is responsible only for establishing that the configured
resource is an allowed physical resource.

Image quality and effective resolution remain Production concerns.

---

## 6.3 PNG Resources

PNG resources shall be recognized using the controlled file extension:

```text
.png
```

Extension matching shall be case-insensitive.

PNG may be used where lossless raster representation or raster
transparency is required.

The presence of transparency in a PNG resource does not itself determine
whether the resulting publication satisfies a selected Production
Profile. Production compliance remains responsible for evaluating the
finished artifact against applicable Production requirements.

---

## 6.4 Vector Resources

Vector image resources, including SVG, are outside the initial Version 1
Theme Asset Resolution contract.

This exclusion does not imply that the underlying rendering technology is
incapable of rendering vector graphics.

Vector resources introduce Production considerations that differ from
raster-image requirements, including concerns associated with externally
supplied graphics whose geometry and other characteristics may not be
fully represented by Family Book's own presentation model.

Vector image support may be added by a later controlled extension after
those Production requirements are explicitly defined.

---

## 6.5 Unsupported Resource Types

A configured Image Asset whose resource type is not supported by the
applicable Theme Asset Resolution contract shall fail resolution
explicitly.

The resolver shall not:

- convert an unsupported resource into a supported format;
- infer support from operating-system file associations;
- invoke an external conversion utility;
- silently omit the resource;
- substitute another image.

---

## 6.6 Resource Type and Production Validation

Acceptance of a JPEG or PNG resource by Theme Asset Resolution establishes
only that the resource type is supported by the resolver.

It does not establish that the image is acceptable for final production.

Production requirements such as effective raster-image resolution,
transparency policy, colour-management requirements, and other applicable
final-artifact checks remain responsibilities of the Production
subsystem.

---

# 7. Resolution States and Failure Semantics

## 7.1 Purpose

Theme Asset Resolution shall distinguish between the legitimate absence
of an optional asset and the failure of a configured asset to resolve.

These states shall not be treated as equivalent.

---

## 7.2 Unassigned Asset

An Image Asset is unassigned when its Theme asset property contains no
physical resource assignment.

For example:

```yaml
assets:
  images:
    background: null
```

This represents a valid Theme state where no physical resource has been
assigned to the logical `background` asset.

An unassigned asset is not inherently an error.

If no presentation property requests that logical asset, no resolution
failure occurs.

---

## 7.3 Successfully Resolved Asset

An Image Asset is successfully resolved when:

1. the logical asset has a physical resource assignment;
2. the resource resolves within the applicable Theme asset scope;
3. the resource exists;
4. the resource is a regular file;
5. the resource type is supported; and
6. all resolver-level validation succeeds.

For example:

```text
Logical Slot : background
Resource     : cover-background.jpg
Result       : RESOLVED
```

The resolved result identifies the validated physical resource available
to the Publisher.

Successful resolution does not imply Production acceptance of the image
or of the final publication artifact.

---

## 7.4 Required Resolution Failure

If a presentation property explicitly selects a logical Image Asset, that
asset becomes required for that presentation operation.

For example:

```yaml
publication:
  cover:
    background:
      background_image: "background"
```

requires the logical `background` asset to resolve successfully when the
Front Cover is rendered.

If the selected logical asset is unassigned, resolution shall fail
explicitly.

The Publisher shall not silently render the requested image as absent.

---

## 7.5 Configured Resource Failure

A configured resource shall fail resolution when it cannot satisfy the
Theme Asset Resolution contract.

Failure conditions include:

- the physical resource does not exist;
- the candidate is not a regular file;
- the resource escapes the applicable Theme asset scope;
- the resource type is unsupported;
- the resource assignment is otherwise invalid.

For example:

```yaml
assets:
  images:
    background: "missing.jpg"
```

shall produce a resolution failure if `missing.jpg` does not exist within
the applicable Theme image asset directory.

It shall not be interpreted as an unassigned asset.

---

## 7.6 Unknown Logical Asset

A presentation property that references a logical Image Asset not defined
by the Theme Asset Resolution contract shall fail explicitly.

For example:

```yaml
publication:
  cover:
    background:
      background_image: "unknown_asset"
```

shall not cause the resolver to search for a file named
`unknown_asset`.

Logical asset references and physical resource names remain separate
concepts.

---

## 7.7 Failure Propagation

A resolution failure for an explicitly requested asset shall propagate to
the publication operation that requested the resource.

The resolver shall provide sufficient failure information for the caller
to identify:

- the applicable Theme;
- the logical asset;
- the configured resource, where one exists; and
- the reason resolution failed.

The exact Python exception or result representation is an implementation
decision.

---

## 7.8 No Silent Recovery

Theme Asset Resolution shall not recover from resolution failure by:

- omitting an explicitly requested image;
- substituting another logical asset;
- substituting another physical resource;
- searching another Theme;
- guessing another filename or extension;
- returning an unresolved path;
- converting the failure into a successful `null` result.

A Theme configuration or controlled resource error shall remain visible
until corrected.

---

## 7.9 Resolution State Model

The conceptual resolution states are:

```text
                         Theme Image Asset
                                │
                ┌───────────────┴───────────────┐
                │                               │
           unassigned                       assigned
                │                               │
                ▼                               ▼
        optional absence                 attempt resolution
                                                │
                                   ┌────────────┴────────────┐
                                   │                         │
                                   ▼                         ▼
                               RESOLVED                    FAILED
```

If an unassigned asset is explicitly requested by a presentation
component, that request also results in `FAILED`.

The distinction is therefore:

```text
unassigned + not requested     = valid absence

unassigned + explicitly used   = resolution failure

assigned + valid resource      = resolved

assigned + invalid resource    = resolution failure
```

---

# 8. Integration Architecture

## 8.1 Theme Manager Ownership

Theme Asset Resolution forms part of the existing Theme Manager runtime
responsibility.

The Theme Manager remains the runtime authority through which Theme
information is provided to application consumers.

Theme Asset Resolution shall therefore be integrated behind the Theme
Manager rather than exposed as an independent application-level service.

Conceptually:

```text
Persistent Theme Configuration
        │
        ▼
   Theme Manager
        │
        ▼
Theme Asset Resolver
        │
        ▼
Resolved Theme Assets
        │
        ▼
    Theme Object
        │
        ▼
Application Consumers
```

This preserves the Theme subsystem boundary established by the existing
Theme Manager architecture.

---

## 8.2 Resolver Component

Theme Asset Resolution may be implemented by a dedicated internal Theme
component.

Conceptually:

```text
ThemeAssetResolver
```

The resolver encapsulates the physical resource resolution and validation
rules defined by this specification.

The Theme Manager coordinates use of the resolver as part of Theme
construction.

The existence of a dedicated resolver component does not transfer runtime
Theme ownership away from the Theme Manager.

---

## 8.3 Theme Loader Boundary

The Theme Loader is responsible for reading and interpreting Theme
Definition Files.

It shall not become the runtime Theme Asset Resolver.

The lifecycle remains:

```text
Theme Definition File
        │
        ▼
    Theme Loader
        │
        ▼
Persistent Theme Configuration
        │
        ▼
    Theme Manager
        │
        ├── validation
        │
        ├── asset resolution
        │
        ▼
     Theme Object
```

This preserves the existing separation between Theme installation and
runtime Theme consumption.

---

## 8.4 Publisher Boundary

The Publisher shall not directly resolve Theme image resources from Theme
Definition Files or from the filesystem.

The established access boundary remains:

```text
Publisher
    │
    ▼
Project
    │
    ▼
Theme Manager
    │
    ▼
Theme Object
```

The Publisher consumes Theme information made available through this
boundary.

It shall not:

- instantiate the Theme Loader for normal publication generation;
- read Theme YAML directly;
- query `theme_property` directly;
- construct Theme asset filesystem paths;
- search Theme asset directories;
- create a separate Publisher-specific Theme Asset resolver.

---

## 8.5 Persistence Boundary

Physical image resources are not introduced as new Family Book database
entities by this specification.

Persistent Theme configuration continues to store the configured Theme
property values.

For example, the configured value associated with:

```text
ASSETS.IMAGE_BACKGROUND
```

may identify:

```text
cover-background.jpg
```

The physical image itself remains a controlled Theme resource.

FB-11000 therefore does not introduce:

- an image table;
- an asset table;
- binary image storage in SQLite;
- publication-specific image persistence.

Any future requirement for managed binary-asset persistence shall require
a separate architectural decision.

---

## 8.6 Initial Integration Scope

The first FB-11000 implementation shall establish the smallest complete
runtime path for:

```text
ASSETS.IMAGE_BACKGROUND
```

The implementation shall demonstrate that:

1. the configured Background Image resource can be obtained through the
   existing Theme runtime architecture;
2. the resource is resolved within the controlled Theme asset scope;
3. invalid resources fail according to this specification; and
4. the validated resource can be made available through the Theme runtime
   boundary for later Publisher consumption.

The initial implementation shall not yet render the Front Cover image.

Cover rendering is a subsequent integration step after Theme Asset
Resolution itself has been independently verified.

