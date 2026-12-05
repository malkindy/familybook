# 0800 – Renderer Interface

## Purpose

This document defines the interface between the Family Book application and the rendering system responsible for producing the final publication output.

The rendering system converts the completed Publication Model and Effective Theme into a physical publication representation.

The rendering architecture shall remain sufficiently independent that the rendering engine may be replaced without redesigning the genealogy database, chart-generation engine, or publication model.

Prince is the selected production rendering engine for Version 1.

---

# Chapter 1 – Renderer Architecture and Responsibilities

## RI-001 Rendering Pipeline

The publication rendering pipeline shall follow this logical sequence:

    Genealogy Database
            │
            ▼
      Chart Generator
            │
            ▼
     Publication Model
            │
            + Effective Theme
            │
            ▼
      Renderer Adapter
            │
            ▼
       HTML / CSS / SVG
            │
            ▼
           Prince
            │
            ▼
           PDF
            │
            ▼
    Press-Ready PDF/X-4

The Renderer Adapter forms the boundary between the application and the selected rendering technology.

---

## RI-002 Renderer Adapter

The application shall communicate with the rendering technology through a Renderer Adapter.

The Renderer Adapter shall be responsible for translating:

- Publication objects.
- Effective Theme properties.
- Page geometry.
- Typography.
- Relationship-line geometry.
- Publication elements.

into the representation required by the selected rendering engine.

For Version 1, the target representation shall use HTML, CSS, and SVG as appropriate.

---

## RI-003 Renderer Independence

The following application components shall not depend directly on Prince:

- Genealogy database.
- GEDCOM importer.
- Chart-generation engine.
- Publication model.
- Theme model.
- Publication configuration.

Prince-specific behaviour shall be isolated within the rendering and production-output layers.

---

## RI-004 Version 1 Renderer

**Classification: IMPLEMENTATION DECISION**

Prince shall be the production PDF rendering engine for Version 1.

Prince was selected because it provides the capabilities required by the application, including:

- Professional paged-media rendering.
- HTML and CSS processing.
- SVG support.
- Arabic and RTL typography.
- Font embedding.
- Physical page geometry.
- PDF generation.
- PDF/X-4 production capability.
- Output-intent support.

The use of Prince in Version 1 shall not make Prince part of the genealogy or publication data model.

---

## RI-005 Renderer Responsibilities

The rendering system shall be responsible for:

- Creating physical pages.
- Rendering text.
- Rendering Person Boxes.
- Rendering relationship lines.
- Applying typography.
- Applying colors and styling.
- Rendering headers and footers.
- Rendering page numbers.
- Rendering index pages.
- Applying page geometry.
- Embedding fonts.
- Producing the requested PDF output.

---

## RI-006 Renderer Non-Responsibilities

The rendering system shall not be responsible for determining:

- Which Persons belong to a chart.
- Genealogical relationships.
- Child ordering.
- Repeated Person occurrences.
- Person Box coordinates.
- Relationship-line routes.
- Number of child rows.
- Chart pagination strategy.
- Layout optimization.

These decisions shall already have been completed before rendering begins.

---

## RI-007 Rendering Input

The Renderer Adapter shall receive a complete and validated Publication Model together with:

- Effective Theme.
- Publication configuration.
- Required publication metadata.
- Production-output configuration where applicable.

The Renderer Adapter shall not query the genealogy database to reconstruct relationships.

---

## RI-008 Rendering Output

The rendering system shall produce a PDF representing the complete family book.

Depending on the requested workflow, output may include:

- Development PDF.
- Preview PDF.
- Production PDF.
- Press-ready PDF/X-4.

The exact production requirements shall be defined by the Press Output Specification.

---

## RI-009 Intermediate Representation

For Version 1, the Renderer Adapter shall generate an intermediate publication representation using:

- HTML for document structure.
- CSS for visual presentation and paged-media rules.
- SVG where appropriate for graphical chart elements.

The intermediate representation shall be generated automatically.

Normal application users shall not be required to edit HTML, CSS, or SVG.

---

## RI-010 HTML Responsibility

HTML shall represent the semantic and structural publication content.

Examples include:

- Book sections.
- Chart containers.
- Person Box content.
- Titles.
- Headers and footers.
- Index content.
- Front matter.
- Back matter.

HTML shall not become the authoritative genealogy model.

---

## RI-011 CSS Responsibility

CSS shall express renderer-facing presentation derived from the Effective Theme.

Examples include:

- Physical dimensions.
- Typography.
- Colors.
- Borders.
- Padding.
- Page geometry.
- Publication-element styling.

CSS is an output of the Renderer Adapter and shall not be the authoritative Theme definition.

---

## RI-012 SVG Responsibility

SVG may be used where appropriate for chart graphics requiring explicit geometry.

Examples include:

- Relationship lines.
- Connector structures.
- Other vector chart elements.

SVG coordinates shall be derived from the completed Publication Model.

SVG shall not independently calculate genealogy or chart layout.

---

## RI-013 Physical Units

Renderer output intended for print shall use physical dimensions corresponding to the Effective Theme.

Appropriate units include:

- mm
- pt

Screen-oriented units shall not be used as the authoritative representation of physical publication geometry.

---

## RI-014 Rendering Determinism

Given the same:

- Publication Model.
- Effective Theme.
- Publication configuration.
- Renderer Adapter version.
- Rendering-engine version.
- Production configuration.

the rendering process should produce an equivalent publication result.

---

## RI-015 Rendering Failure

If the rendering engine cannot produce the requested output, the application shall report the failure.

The application shall not silently:

- Substitute fonts.
- Remove publication content.
- Change page dimensions.
- Alter chart geometry.
- Ignore production requirements.

---

## RI-016 Renderer Availability

Before production rendering begins, the application shall verify that the configured rendering engine is available and usable.

For Prince, this may include verification of:

- Prince executable availability.
- Supported Prince version.
- Required fonts.
- Required filesystem resources.
- Required production profiles.

---

## RI-017 Licensing Independence

Renderer licensing shall remain an operational deployment concern.

The application architecture shall not depend on a particular Prince license type.

Development, testing, and production installations may therefore use licensing appropriate to their environment.

---

## RI-018 Development Rendering

The application shall support rendering during development without requiring the complete production press workflow.

Development rendering may omit production-specific requirements where explicitly permitted.

This shall allow chart layout, typography, pagination, and publication structure to be tested independently of final press production.

---

## RI-019 Production Rendering

Production rendering shall apply the output requirements defined by the Press Output Specification.

Production output shall not be considered press-ready merely because a visually correct PDF was generated.

Press-readiness requires successful production configuration and validation.

---

## RI-020 Renderer Boundary

Prince shall receive a publication that has already been logically completed.

Prince may perform physical paged-media composition required by the renderer, but it shall not become responsible for interpreting genealogy or inventing chart layout decisions.

---

## Design Principle

The Family Book application creates the publication.

The Renderer Adapter translates that publication into renderer-facing technologies.

Prince converts the renderer-facing representation into the final PDF.

Prince is therefore a production component of the system, not the architecture around which the system is designed.

# Chapter 2 – Intermediate Publication Representation

## RI-021 Purpose

The Renderer Adapter shall convert the completed Publication Model and Effective Theme into an intermediate representation suitable for the selected rendering engine.

For Version 1, the intermediate representation shall consist of:

- HTML
- CSS
- SVG

The intermediate representation is a rendering artifact and shall not become an authoritative application data source.

---

## RI-022 Document Structure

**Classification: RENDERER ADAPTER**

The generated HTML shall represent the complete publication in its required reading and rendering order.

The document structure shall support:

- Front matter.
- Family charts.
- Continuation pages.
- Individual index.
- Back matter.
- Other approved publication sections.

The Renderer Adapter shall generate this structure from the completed Publication Model.

---

## RI-023 Publication Order

**Classification: SYSTEM-FIXED**

The Renderer Adapter shall preserve the publication order supplied by the Publication Model.

It shall not independently:

- Reorder charts.
- Reorder individuals.
- Reorder publication sections.
- Change continuation-page relationships.
- Recalculate genealogy traversal.

---

## RI-024 Page Representation

**Classification: RENDERER ADAPTER**

The intermediate representation shall provide sufficient information for the renderer to create the physical pages defined by the Publication Model and Effective Theme.

Each page shall have access to:

- Page size.
- Orientation.
- Margins.
- Reserved publication areas.
- Page-specific content.
- Required page variant.

Page geometry shall be expressed using physical units.

---

## RI-025 Mixed Page Orientation

**Classification: RENDERER ADAPTER**

Where the Publication Model contains both portrait and landscape pages, the intermediate representation shall preserve the orientation assigned to each page.

The Renderer Adapter shall not independently choose a different orientation.

---

## RI-026 Chart Representation

**Classification: RENDERER ADAPTER**

Each Family Chart shall be represented as a distinct publication object within the intermediate document.

The chart representation shall contain:

- Chart identifier.
- Assigned page or pages.
- Person Box occurrences.
- Relationship-line geometry.
- Chart-level publication elements.

The Renderer Adapter shall not reconstruct the chart from genealogy records.

---

## RI-027 Person Box Representation

**Classification: RENDERER ADAPTER**

Every printed Person occurrence shall be represented by a distinct renderable Person Box object.

The rendered Person Box shall receive its content from the Publication Model.

This may include:

- Person name.
- Publication ID.
- Birth date.
- Death date.

The Renderer Adapter shall not independently query or reinterpret the Person record.

---

## RI-028 Person Box Geometry

**Classification: SYSTEM-FIXED INPUT**

The intermediate representation shall preserve the Person Box geometry calculated by the chart-generation process.

This includes:

- Position.
- Width.
- Height.
- Page assignment.

The rendering layer shall not independently reposition or resize Person Boxes.

---

## RI-029 Repeated Person Occurrences

**Classification: SYSTEM-FIXED**

Each repeated occurrence of a Person shall be represented independently in the intermediate document while retaining the same Person identity and Publication ID.

The renderer shall not treat repeated occurrences as different Persons.

---

## RI-030 Relationship-Line Representation

**Classification: RENDERER ADAPTER**

Relationship lines shall be represented using vector-capable rendering constructs.

For Version 1, SVG should normally be used for chart relationship lines.

The SVG representation shall be generated from relationship geometry already contained in the Publication Model.

---

## RI-031 SVG Geometry

**Classification: SYSTEM-FIXED INPUT**

SVG relationship geometry shall preserve:

- Start points.
- End points.
- Horizontal segments.
- Vertical segments.
- Distribution lines.
- Child spines.
- Other approved connector geometry.

The SVG generation layer shall not reroute relationships.

---

## RI-032 Coordinate System

**Classification: RENDERER ADAPTER**

The Renderer Adapter shall use a consistent coordinate system when translating Publication Model geometry into renderer-facing geometry.

Coordinate conversion shall preserve the physical dimensions defined by the Publication Model and Effective Theme.

The conversion process shall not introduce arbitrary scaling.

---

## RI-033 Layering

**Classification: RENDERER ADAPTER**

The intermediate representation shall provide predictable visual layering.

At minimum, layering shall ensure that:

- Page backgrounds remain behind publication content.
- Relationship lines remain visible.
- Person Boxes and their text remain readable.
- Decorative elements do not obscure genealogy.
- Publication elements remain visible in their reserved areas.

The exact renderer-facing implementation of layering belongs to the Renderer Adapter.

---

## RI-034 CSS Generation

**Classification: RENDERER ADAPTER**

CSS shall be generated from the Effective Theme.

The generated CSS may define:

- Page geometry.
- Fonts.
- Typography.
- Person Box styling.
- Colors.
- Borders.
- Padding.
- Relationship-line styling.
- Headers and footers.
- Index styling.
- Other approved publication presentation.

CSS shall not contain authoritative genealogy information.

---

## RI-035 Theme Translation

**Classification: RENDERER ADAPTER**

Each relevant Effective Theme property shall have a defined translation into the intermediate representation.

For example:

    Theme:
        Person Box Width = 45 mm

may become:

    CSS:
        width: 45mm;

The CSS representation is derived output.

The Theme value remains authoritative.

---

## RI-036 Renderer-Specific CSS

**Classification: RENDERER ADAPTER**

Where Prince requires renderer-specific CSS or paged-media features, such instructions shall be isolated within the Prince Renderer Adapter.

Prince-specific instructions shall not be stored in:

- Genealogy data.
- Publication Model.
- Logical Theme definition.
- Chart-generation rules.

---

## RI-037 Font References

**Classification: RENDERER ADAPTER**

The intermediate representation shall reference the fonts selected by the Effective Theme.

Font references shall be generated in a manner that allows the production renderer to locate and embed the required fonts.

The Renderer Adapter shall not silently substitute another font.

---

## RI-038 Arabic Direction

**Classification: SYSTEM-FIXED**

The intermediate representation shall provide the direction and language information required for correct Arabic rendering.

Arabic publication content shall support:

- RTL direction.
- Correct shaping.
- Correct line wrapping.
- Mixed RTL/LTR content.
- Publication IDs and numbers in their intended order.

The Renderer Adapter shall preserve the textual content supplied by the Publication Model.

---

## RI-039 Text Preservation

**Classification: SYSTEM-FIXED**

Publication text shall remain text wherever practical.

Person names, dates, Publication IDs, titles, index entries, and other textual information shall not normally be converted into:

- Raster images.
- Outlined graphics.
- Vector drawings of individual glyphs.

This preserves:

- Searchability.
- Text selection.
- Accessibility of the PDF text layer.
- Efficient font embedding.
- Print quality.

---

## RI-040 Image Resources

**Classification: RENDERER ADAPTER**

Where publication images are introduced, the intermediate representation shall reference approved image resources explicitly.

The rendering layer shall not search for or invent missing image resources.

Image production requirements shall be defined by the Press Output Specification.

---

## RI-041 Generated Artifact Isolation

**Classification: SYSTEM-FIXED**

Generated HTML, CSS, and SVG shall be treated as temporary or reproducible rendering artifacts.

They shall not become the authoritative storage location for:

- Genealogy.
- Theme configuration.
- Publication configuration.
- Chart-generation decisions.

They may be retained for diagnostics or reproducibility where useful.

---

## RI-042 Intermediate Artifact Inspection

**Classification: APPLICATION FUNCTION**

The application may retain intermediate rendering artifacts when diagnostic or development output is enabled.

This may allow developers to inspect:

- Generated HTML.
- Generated CSS.
- Generated SVG.

Normal users shall not be required to inspect or modify these artifacts.

---

## RI-043 Intermediate Validation

**Classification: SYSTEM-FIXED**

Before invoking the production renderer, the Renderer Adapter shall verify that the intermediate representation contains the required publication objects and resources.

Validation should identify conditions such as:

- Missing Person Boxes.
- Missing required textual content.
- Missing relationship graphics.
- Missing fonts.
- Missing resources.
- Invalid page geometry.
- Unsupported renderer instructions.

---

## RI-044 No Layout Reinterpretation

**Classification: SYSTEM-FIXED**

The intermediate representation shall express the layout already determined by the application.

HTML flow, CSS layout algorithms, SVG automatic positioning, or renderer behaviour shall not be relied upon to determine the genealogy chart layout.

The renderer may perform ordinary text composition within the explicitly allocated publication areas.

---

## RI-045 Text Composition Within Person Boxes

**Classification: RENDERER RESPONSIBILITY WITH CONSTRAINTS**

The renderer may perform normal text composition within a Person Box, including:

- Arabic shaping.
- Line breaking.
- Glyph positioning.
- Bidirectional text handling.

The renderer shall perform this composition within the Person Box dimensions supplied by the Publication Model.

Text composition shall not cause the Person Box itself to be automatically resized beyond the approved geometry.

---

## RI-046 Overflow Detection

**Classification: SYSTEM-FIXED**

Text or graphical content shall not silently overflow its allocated publication area.

Where rendered content cannot fit within the geometry validated by the application, the condition shall be treated as a rendering or validation failure.

The renderer shall not solve overflow by silently:

- Reducing font size.
- Enlarging Person Boxes.
- Cropping text.
- Moving Person Boxes.
- Scaling the chart.

---

## RI-047 Metadata

**Classification: RENDERER ADAPTER**

The Renderer Adapter shall provide publication metadata required by the rendering and production pipeline.

Metadata may include:

- Publication title.
- Author.
- Publisher.
- Creation information.
- Other metadata required by the selected output standard.

The authoritative metadata values shall originate from the Project or production configuration.

---

## RI-048 Temporary Files

**Classification: IMPLEMENTATION DECISION**

The Renderer Adapter may use temporary files or directories for:

- HTML.
- CSS.
- SVG.
- Images.
- Fonts or font references.
- Renderer output.
- Diagnostic information.

Temporary-file management shall not affect the logical publication architecture.

---

## RI-049 Character Encoding

**Classification: SYSTEM-FIXED**

All generated textual intermediate artifacts shall use Unicode-compatible encoding.

UTF-8 shall be used for generated HTML, CSS, SVG, and other applicable textual rendering artifacts unless a specific technical requirement dictates otherwise.

Arabic text shall pass through the rendering pipeline without lossy character conversion.

---

## RI-050 Intermediate Representation Completeness

**Classification: SYSTEM-FIXED**

Once the intermediate representation has been generated, Prince shall have all information required to render the publication.

Prince shall not require direct access to:

- The genealogy database.
- GEDCOM files.
- Chart-generation logic.
- Theme configuration storage.
- Application business logic.

---

## Intermediate Representation Responsibility Summary

| Information / Function | Responsibility |
|---|---|
| Genealogical relationships | APPLICATION |
| Chart membership | CHART GENERATOR |
| Person Box coordinates | CHART GENERATOR |
| Connector routes | CHART GENERATOR |
| Page assignment | PUBLICATION MODEL |
| Visual properties | EFFECTIVE THEME |
| HTML structure | RENDERER ADAPTER |
| CSS generation | RENDERER ADAPTER |
| SVG generation | RENDERER ADAPTER |
| Arabic shaping | RENDERER |
| Text line breaking | RENDERER |
| PDF page creation | RENDERER |
| Genealogy interpretation by renderer | PROHIBITED |
| Chart-layout calculation by renderer | PROHIBITED |

---

## Design Principle

HTML, CSS, and SVG are transport and rendering technologies.

They describe to the renderer a publication that the application has already designed.

They shall never become substitutes for the genealogy model, Theme model, Publication Model, or chart-generation engine.

# Chapter 3 – Renderer Invocation and Execution

## RI-051 Purpose

The application shall invoke the configured rendering engine automatically as part of the publication-generation process.

Normal users shall not be required to:

- Open a command-line interface.
- Run Prince manually.
- Construct Prince command-line arguments.
- Locate intermediate HTML files.
- Manually convert generated output to PDF/X.

The Renderer Adapter shall manage the rendering operation.

---

## RI-052 Rendering Service

**Classification: APPLICATION FUNCTION**

Rendering shall be exposed internally as an application service.

Conceptually, the application shall request:

    Render Publication

and provide:

- Publication Model.
- Effective Theme.
- Publication configuration.
- Output configuration.

The rendering service shall return either:

- Successful rendering result, or
- Structured rendering failure.

---

## RI-053 Rendering Sequence

**Classification: SYSTEM-FIXED**

A rendering operation shall follow the general sequence:

    Validate Publication Model
              │
              ▼
      Resolve Effective Theme
              │
              ▼
    Validate Rendering Resources
              │
              ▼
    Generate HTML / CSS / SVG
              │
              ▼
      Validate Intermediate
              │
              ▼
         Invoke Prince
              │
              ▼
       Capture Result
              │
              ▼
       Validate PDF Output
              │
              ▼
       Return Render Result

A production workflow may perform additional press-output validation after PDF generation.

---

## RI-054 Prince Invocation

**Classification: PRINCE RENDERER ADAPTER**

For Version 1, the Renderer Adapter shall invoke Prince programmatically.

The invocation shall provide the required:

- Input document.
- Output destination.
- PDF profile where applicable.
- Output intent where applicable.
- Metadata.
- Production options.
- Failure-safety options.

The user shall not be responsible for constructing the Prince command.

---

## RI-055 Command Construction

**Classification: PRINCE RENDERER ADAPTER**

Prince command-line arguments shall be constructed by the Renderer Adapter from validated application configuration.

Renderer command-line syntax shall not be stored within:

- Genealogy records.
- Theme definitions.
- Publication Model objects.
- User-authored publication content.

Prince-specific command construction shall remain isolated within the Prince Renderer Adapter.

---

## RI-056 Renderer Executable

**Classification: DEPLOYMENT CONFIGURATION**

The application shall know the location or invocation method of the configured renderer.

For Prince, this may correspond to an executable such as:

    prince

The exact executable path shall be deployment configuration rather than Theme or Project data.

---

## RI-057 Renderer Version

**Classification: SYSTEM-VERIFIED**

The application shall be able to determine the installed renderer version.

The application may define:

- Minimum supported version.
- Tested versions.
- Unsupported versions.

Production rendering shall report an error where the installed renderer does not satisfy required capabilities.

---

## RI-058 Version Recording

**Classification: SYSTEM-MANAGED**

The renderer version used for production generation should be recorded with the generation result.

For example:

    Renderer: Prince
    Version: 16.2

This information supports:

- Reproducibility.
- Diagnostics.
- Auditability.
- Future regeneration.

---

## RI-059 Input Isolation

**Classification: SYSTEM-FIXED**

Each rendering job shall operate on a defined set of input artifacts.

These may include:

- HTML.
- CSS.
- SVG.
- Images.
- Required font references.
- Other approved resources.

A rendering job shall not depend on unrelated temporary files from another rendering operation.

---

## RI-060 Output Destination

**Classification: APPLICATION FUNCTION**

The application shall control the output destination of the rendered PDF.

The output filename and storage location shall be determined by the application.

Prince shall not determine the project's publication naming convention.

---

## RI-061 Temporary Workspace

**Classification: IMPLEMENTATION DECISION**

Each rendering operation should use an isolated temporary workspace.

Conceptually:

    render-job/
        document.html
        theme.css
        charts/
        images/
        output.pdf
        logs/

The exact directory structure is an implementation decision.

The workspace shall prevent interference between concurrent or previous rendering jobs.

---

## RI-062 Temporary Artifact Retention

**Classification: APPLICATION CONFIGURATION**

Intermediate artifacts may be handled differently according to the rendering mode.

For example:

### Normal Production

Temporary HTML/CSS/SVG may be removed after successful generation.

### Diagnostic Mode

Intermediate artifacts may be retained for troubleshooting.

### Failed Rendering

Relevant artifacts may be retained to assist diagnosis.

The retention policy shall not affect the authoritative Project data.

---

## RI-063 Process Exit Status

**Classification: SYSTEM-FIXED**

The Renderer Adapter shall inspect the renderer process exit status.

A non-successful renderer exit shall not be treated as successful publication generation.

The application shall capture sufficient information to diagnose the failure.

---

## RI-064 Standard Output and Error Capture

**Classification: SYSTEM-FIXED**

The Renderer Adapter shall capture applicable renderer output, including:

- Standard output.
- Standard error.
- Warnings.
- Errors.

Relevant messages shall be associated with the rendering job.

---

## RI-065 Structured Application Logging

**Classification: SYSTEM-FIXED**

The application shall log significant rendering events.

Logging should include:

- Rendering job identifier.
- Start time.
- Completion time.
- Renderer name.
- Renderer version.
- Rendering mode.
- Output profile.
- Success or failure.
- Relevant warnings.
- Relevant errors.

Sensitive or unnecessary internal information shall not be exposed to normal users.

---

## RI-066 User-Facing Errors

**Classification: APPLICATION FUNCTION**

Renderer failures shall be translated into meaningful application errors where practical.

For example, instead of displaying only:

    Process exited with status 1

the application should report an explanation such as:

    Publication generation failed because the required
    Arabic font could not be located.

Technical diagnostic information may remain available to administrators or developers.

---

## RI-067 Warning Handling

**Classification: SYSTEM-FIXED**

Renderer warnings shall be captured and classified.

A warning may be:

- Informational.
- Non-production-critical.
- Production-critical.

A production-critical warning shall prevent the output from being marked as press-ready.

---

## RI-068 Fail-Safe Rendering

**Classification: SYSTEM-FIXED FOR PRODUCTION**

Production rendering shall use available renderer mechanisms that cause required production-profile failures to terminate the rendering operation.

For Prince PDF-profile generation, the Renderer Adapter shall use the appropriate failure mechanism rather than silently accepting output that violates the requested profile.

For the Version 1 Prince workflow, this includes use of the equivalent of:

    --fail-pdf-profile-error

when generating a production PDF profile that requires such validation.

---

## RI-069 Rendering Timeout

**Classification: SYSTEM-CONFIGURABLE**

The application shall prevent a renderer process from running indefinitely.

A rendering job may have a configurable maximum execution duration.

If the configured duration is exceeded:

- The renderer process shall be terminated safely.
- The job shall be marked as failed.
- Diagnostic information shall be retained as appropriate.

The timeout shall be sufficiently generous for large family books.

---

## RI-070 Concurrent Rendering

**Classification: IMPLEMENTATION REQUIREMENT**

The rendering architecture shall not assume that only one rendering operation can ever exist.

Each rendering job shall use isolated:

- Input artifacts.
- Temporary resources.
- Output paths.
- Logs.

Version 1 may limit the number of simultaneous rendering jobs operationally if required.

---

## RI-071 Resource Availability

**Classification: SYSTEM-VERIFIED**

Before invoking Prince for production rendering, the application shall verify required resources where practical.

This includes:

- Renderer executable.
- Fonts.
- Images.
- Stylesheets.
- SVG resources.
- Output directory.
- Production ICC profile where required.

Missing mandatory resources shall cause validation failure before final rendering where possible.

---

## RI-072 Font Availability

**Classification: SYSTEM-VERIFIED**

Fonts referenced by the Effective Theme shall be available to the renderer before rendering begins.

The application shall not intentionally rely on silent fallback fonts.

A missing required font shall be treated as a rendering validation failure.

---

## RI-073 Output Intent Availability

**Classification: PRODUCTION CONFIGURATION**

Where the requested production profile requires an ICC output intent, the configured ICC profile shall exist and be accessible to the renderer.

The output intent is production configuration and shall not be obtained from the Theme.

---

## RI-074 PDF Profile Selection

**Classification: PRODUCTION CONFIGURATION**

The requested PDF output profile shall be selected according to the rendering mode and Press Output Specification.

Examples may include:

- Ordinary PDF for development or preview.
- PDF/X-4 for press-ready production.

The Theme shall not select the PDF production profile.

---

## RI-075 Development Invocation

**Classification: APPLICATION FUNCTION**

Development or preview rendering may use a simplified renderer invocation.

For example, development output may omit:

- PDF/X profile enforcement.
- Production ICC output intent.
- Final press-specific validation.

The visual layout shall nevertheless use the same Publication Model and Effective Theme where practical.

---

## RI-076 Production Invocation

**Classification: SYSTEM-FIXED WORKFLOW**

Production rendering shall use the production configuration required by the Press Output Specification.

For the proven Version 1 Prince PDF/X-4 workflow, the invocation is conceptually equivalent to:

    prince publication.html \
      --pdf-profile=PDF/X-4 \
      --pdf-output-intent=<configured-production-profile.icc> \
      --fail-pdf-profile-error \
      -o publication.pdf

The exact command construction shall remain internal to the Prince Renderer Adapter.

The ICC profile shown above represents the configured production profile and shall not be hard-coded into the Theme.

---

## RI-077 Output Existence

**Classification: SYSTEM-FIXED**

A successful renderer exit alone shall not be considered sufficient proof of successful publication generation.

The application shall verify that the expected output PDF:

- Exists.
- Is accessible.
- Is non-empty.

Additional validation may be required according to the rendering mode.

---

## RI-078 Atomic Output

**Classification: IMPLEMENTATION REQUIREMENT**

A failed rendering operation shall not replace a previously valid production PDF with incomplete or invalid output.

Where practical, rendering shall first produce a temporary output file.

Only after successful rendering and required validation shall that output become the current generated publication.

---

## RI-079 Rendering Job Identity

**Classification: SYSTEM-MANAGED**

Each rendering operation should receive a unique rendering job identifier.

The identifier may be used to associate:

- Logs.
- Intermediate artifacts.
- Output.
- Validation results.
- Error reports.

The rendering job identifier is operational information and shall not become a genealogy identifier.

---

## RI-080 Rendering Result

**Classification: APPLICATION INTERFACE**

The rendering service shall return a structured result.

A successful result may include:

- Job identifier.
- Output file.
- Rendering mode.
- Renderer name.
- Renderer version.
- Completion time.
- Warnings.
- Validation status.

A failed result may include:

- Job identifier.
- Failure stage.
- Error category.
- User-facing message.
- Diagnostic details.
- Retained diagnostic-artifact location where applicable.

---

## RI-081 Rendering Stages

**Classification: SYSTEM-FIXED**

Failures should identify the stage at which generation failed.

Possible stages include:

1. Publication validation.
2. Theme validation.
3. Resource validation.
4. Intermediate generation.
5. Intermediate validation.
6. Renderer invocation.
7. PDF generation.
8. Output validation.
9. Press validation.

This distinction shall assist diagnosis without requiring the user to interpret raw renderer output.

---

## RI-082 No Automatic Requirement Relaxation

**Classification: PROHIBITED**

If production rendering fails, the application shall not automatically solve the failure by weakening publication requirements.

It shall not silently:

- Change PDF profile.
- Remove the output intent.
- Substitute fonts.
- Remove content.
- Reduce page dimensions.
- Disable profile validation.
- Ignore production-critical errors.

The underlying problem shall instead be reported and corrected.

---

## RI-083 Diagnostic Reproducibility

**Classification: SYSTEM-FIXED**

Where a rendering failure requires investigation, the application should retain sufficient information to reproduce the failed rendering operation.

This may include:

- Intermediate HTML.
- Generated CSS.
- Generated SVG.
- Renderer version.
- Effective Theme identifier/version.
- Production configuration.
- Renderer messages.

---

## RI-084 Renderer Security

**Classification: SYSTEM-FIXED**

Renderer invocation shall use application-controlled arguments and resources.

User-supplied textual content shall not be interpreted as executable command-line arguments.

The Renderer Adapter shall construct process invocation safely without relying on unsafe command concatenation.

---

## RI-085 Successful Rendering

**Classification: SYSTEM-FIXED**

A rendering operation shall be considered successfully completed only when:

- Required input validation succeeded.
- The renderer completed successfully.
- The expected PDF was created.
- Required output validation succeeded.
- No production-critical rendering error remains unresolved.

For press-ready output, successful rendering alone does not replace the additional preflight requirements defined by the Press Output Specification.

---

## Renderer Invocation Responsibility Summary

| Function | Responsibility |
|---|---|
| Start rendering | APPLICATION |
| Generate HTML/CSS/SVG | RENDERER ADAPTER |
| Construct Prince arguments | PRINCE ADAPTER |
| Select Theme | PROJECT / USER |
| Select production PDF profile | PRODUCTION CONFIGURATION |
| Select ICC output intent | PRODUCTION CONFIGURATION |
| Invoke Prince | PRINCE ADAPTER |
| Capture exit status | PRINCE ADAPTER |
| Capture warnings/errors | PRINCE ADAPTER |
| Validate output existence | APPLICATION |
| Replace valid output after failure | PROHIBITED |
| Relax PDF/X requirements automatically | PROHIBITED |
| Run Prince manually in normal workflow | NOT REQUIRED |

---

## Design Principle

Rendering shall be a controlled application operation rather than a manual production procedure.

The user requests publication generation.

The application validates the publication, prepares the rendering artifacts, invokes Prince, captures the result, validates the output, and reports success or failure.

Renderer-specific execution details remain isolated within the Renderer Adapter.

# Chapter 4 – Rendering Validation and Output Contract

## RI-086 Purpose

The application shall validate the PDF produced by the rendering engine before accepting the rendering operation as successfully completed.

Rendering validation shall confirm that the generated PDF corresponds to the Publication Model, Effective Theme, publication configuration, and requested rendering mode.

Rendering validation is separate from final press preflight.

---

## RI-087 Validation Levels

**Classification: SYSTEM-FIXED**

The application shall distinguish between:

1. Rendering validation.
2. Production-profile validation.
3. Press preflight.

Rendering validation verifies that the renderer produced the expected publication.

Production-profile validation verifies requirements associated with the requested PDF profile.

Press preflight verifies compliance with the final printing requirements and is defined by the Press Output Specification.

---

## RI-088 Output File Validation

**Classification: SYSTEM-FIXED**

The generated PDF shall be verified to:

- Exist.
- Be accessible.
- Be non-empty.
- Be recognizable as a valid PDF.
- Be readable by the application's validation tools.

Failure of any of these checks shall cause the rendering operation to fail.

---

## RI-089 Page Count

**Classification: SYSTEM-VALIDATED**

The number of pages in the rendered PDF shall correspond to the number of pages expected by the completed Publication Model.

An unexpected page count shall be treated as a validation failure.

This protects against conditions such as:

- Unexpected overflow pages.
- Missing pages.
- Renderer-generated blank pages.
- Incorrect pagination.

---

## RI-090 Page Dimensions

**Classification: SYSTEM-VALIDATED**

Every rendered page shall have the physical dimensions required by the Publication Model and Effective Theme.

Validation shall account for the assigned page orientation.

The renderer shall not silently alter the configured physical page size.

---

## RI-091 Page Orientation

**Classification: SYSTEM-VALIDATED**

The orientation of every rendered page shall correspond to the orientation assigned by the Publication Model.

Where mixed orientation is used, each page shall be validated independently.

The renderer shall not independently change chart orientation.

---

## RI-092 Required Publication Sections

**Classification: SYSTEM-VALIDATED**

The generated publication shall contain all enabled publication sections.

Depending on the publication configuration, these may include:

- Front matter.
- Family charts.
- Continuation pages.
- Individual index.
- Back matter.

The renderer shall not silently omit enabled publication sections.

---

## RI-093 Chart Completeness

**Classification: SYSTEM-VALIDATED**

Every Family Chart supplied to the Renderer Adapter shall be represented in the generated publication.

No chart shall be silently omitted.

Where a chart occupies multiple pages, all required continuation pages shall be present.

---

## RI-094 Person Occurrence Completeness

**Classification: SYSTEM-VALIDATED**

Every printed Person occurrence defined by the Publication Model shall be represented in the rendered publication.

Rendering shall not silently remove Person Boxes because of:

- Overflow.
- Pagination.
- Styling.
- Renderer limitations.
- Space constraints.

---

## RI-095 Relationship Completeness

**Classification: SYSTEM-VALIDATED**

All required relationship graphics supplied by the Publication Model shall be rendered.

The rendering process shall not silently omit:

- Parent connectors.
- Child spines.
- Sibling distribution lines.
- Individual child connectors.
- Other required relationship graphics.

---

## RI-096 Text Integrity

**Classification: SYSTEM-VALIDATED**

Required publication text shall survive the rendering process without unintended alteration.

This includes:

- Person names.
- Publication IDs.
- Birth dates.
- Death dates.
- Chart titles.
- Page-related textual elements.
- Index entries.

Rendering shall preserve Unicode textual content.

---

## RI-097 Arabic Text Integrity

**Classification: SYSTEM-VALIDATED**

Arabic text shall render with correct:

- Character shaping.
- Right-to-left direction.
- Glyph order.
- Line wrapping.
- Bidirectional behaviour.

Arabic text shall remain searchable and selectable in the final PDF where represented as text.

---

## RI-098 Publication ID Integrity

**Classification: SYSTEM-VALIDATED**

Publication IDs shall retain their intended character sequence when rendered within Arabic or other RTL contexts.

For example:

    P-001274

shall not be visually or logically corrupted by bidirectional text processing.

---

## RI-099 Font Embedding

**Classification: SYSTEM-VALIDATED**

All fonts required by the publication shall be embedded in production PDF output.

The validation process shall identify:

- Font name.
- Font type where available.
- Embedding status.
- Subsetting status where applicable.

A required production font that is not embedded shall cause production validation to fail.

---

## RI-100 Font Identity

**Classification: SYSTEM-VALIDATED**

The fonts present in the rendered publication shall correspond to the fonts required by the Effective Theme.

Unexpected font substitution shall be treated as a validation failure for production output.

---

## RI-101 Font Subsetting

**Classification: PERMITTED**

Embedded fonts may be subset where supported and appropriate.

Font subsetting shall not be considered a failure provided that:

- Required glyphs are present.
- Text renders correctly.
- Text remains searchable/selectable where required.
- The selected production standard permits the result.

---

## RI-102 Text Overflow

**Classification: SYSTEM-VALIDATED**

No required textual content shall extend outside its allocated publication area.

Validation shall detect or prevent conditions such as:

- Name text escaping a Person Box.
- Text overlapping adjacent Person Boxes.
- Publication IDs being clipped.
- Dates being clipped.
- Headers or footers overlapping chart content.

Where reliable automated detection is not possible, the rendering architecture shall minimize the possibility through pre-render geometry and text-fit validation.

---

## RI-103 Graphical Overflow

**Classification: SYSTEM-VALIDATED**

Chart graphics shall remain within their assigned publication areas.

Relationship lines shall not extend unintentionally into:

- Page margins.
- Headers.
- Footers.
- Binding areas.
- Unrelated charts.

---

## RI-104 PDF Metadata

**Classification: SYSTEM-VALIDATED**

Required publication metadata shall be present in production output.

This may include:

- Title.
- Author.
- Publisher where configured.
- Creation information.
- PDF producer information.
- Other metadata required by the selected production profile.

---

## RI-105 PDF Profile

**Classification: PRODUCTION-VALIDATED**

Where a specific PDF production profile is requested, the generated PDF shall identify and comply with that profile.

For Version 1 press-ready production, the intended profile is:

    PDF/X-4

The exact compliance requirements shall be defined by the Press Output Specification.

---

## RI-106 Output Intent

**Classification: PRODUCTION-VALIDATED**

Where required by the selected PDF profile, the generated PDF shall contain the configured output intent.

The application shall verify that an output intent is present where production configuration requires one.

The Theme shall not determine the output intent.

---

## RI-107 Image Presence

**Classification: SYSTEM-VALIDATED**

Where the publication contains image resources, all required images shall be present in the rendered PDF.

Missing image resources shall not be silently ignored.

Image-resolution and print-production requirements shall be defined by the Press Output Specification.

---

## RI-108 Vector Preservation

**Classification: SYSTEM-VALIDATED WHERE PRACTICAL**

Relationship lines and other chart graphics intended as vector content should remain vector content in the final PDF.

The rendering pipeline shall not intentionally rasterize the complete family chart merely to produce the PDF.

---

## RI-109 No Unexpected Rasterization

**Classification: SYSTEM-FIXED**

Text and vector chart structures shall not be converted into page-sized raster images as part of the normal production workflow.

This preserves:

- Print quality.
- Text searchability.
- Text selection.
- Vector-line quality.
- Efficient output.

---

## RI-110 Blank Pages

**Classification: SYSTEM-VALIDATED**

Unexpected blank pages shall be treated as a validation condition.

Blank pages intentionally introduced by the publication design, such as for section positioning or recto/verso control, shall be explicitly represented in the Publication Model.

The renderer shall not introduce unexplained blank pages.

---

## RI-111 Page Box Presence

**Classification: PRODUCTION-VALIDATED**

The generated PDF shall contain the page-box information required by the selected production workflow.

Applicable PDF page boxes may include:

- MediaBox.
- TrimBox.
- BleedBox.
- CropBox.
- ArtBox where applicable.

The exact required values and relationships shall be defined by the Press Output Specification.

---

## RI-112 Rendering Warnings

**Classification: SYSTEM-VALIDATED**

Warnings generated during rendering shall be reviewed according to their severity.

A production-critical warning shall prevent the PDF from being marked as production-ready.

Non-critical warnings may be retained with the rendering result.

---

## RI-113 Validation Result

**Classification: APPLICATION INTERFACE**

Rendering validation shall produce a structured result.

The result shall identify:

- Validation status.
- Checks performed.
- Passed checks.
- Warnings.
- Failed checks.
- Production-readiness status where applicable.

---

## RI-114 Validation Status

**Classification: SYSTEM-FIXED**

A rendering validation result shall use clearly distinguishable states.

At minimum:

    PASS
    PASS WITH WARNINGS
    FAIL

A PDF with a failed mandatory check shall not be marked as successfully validated.

---

## RI-115 Preview Validation

**Classification: APPLICATION FUNCTION**

Preview PDFs may use a reduced validation set.

Preview validation shall still verify basic publication integrity including:

- PDF creation.
- Expected page structure.
- Basic text rendering.
- Required chart content.

Production-specific requirements such as PDF/X compliance may be omitted from preview rendering.

---

## RI-116 Production Validation

**Classification: SYSTEM-FIXED**

Production PDF validation shall include all applicable rendering checks together with the required production-profile checks.

A production PDF shall not be presented as press-ready until the required Press Output validation has also succeeded.

---

## RI-117 External Preflight

**Classification: PRODUCTION WORKFLOW**

The final PDF may additionally be validated using an independent professional PDF preflight tool.

Examples include professional prepress applications capable of validating PDF/X and printing requirements.

External preflight provides an independent check of the generated production PDF.

It shall not replace the application's own rendering validation.

---

## RI-118 Validation Tool Independence

**Classification: IMPLEMENTATION DECISION**

The application may use one or more technical tools to inspect generated PDFs.

The Renderer Interface shall define what must be validated rather than permanently requiring one particular validation utility.

This allows validation tooling to evolve independently of the publication architecture.

---

## RI-119 Validation Failure

**Classification: SYSTEM-FIXED**

Where mandatory rendering validation fails:

- The rendering job shall be marked as failed.
- The PDF shall not become the current approved production output.
- The failed output may be retained for diagnostics.
- The validation failure shall be reported.
- A previously valid production output shall remain unaffected.

---

## RI-120 Validation Record

**Classification: SYSTEM-MANAGED**

The application should retain the validation result associated with each production rendering job.

The record may include:

- Rendering job identifier.
- Validation date and time.
- Renderer and version.
- Effective Theme and version.
- PDF profile.
- Validation status.
- Warnings.
- Failures.

This information supports reproducibility and production auditing.

---

## Rendering Validation Responsibility Summary

| Validation | Renderer Interface | Press Output Specification |
|---|---:|---:|
| PDF exists and opens | ✓ | |
| Expected page count | ✓ | |
| Page dimensions | ✓ | ✓ |
| Page orientation | ✓ | |
| Chart completeness | ✓ | |
| Person occurrence completeness | ✓ | |
| Relationship completeness | ✓ | |
| Arabic rendering | ✓ | |
| Publication ID integrity | ✓ | |
| Required fonts present | ✓ | ✓ |
| Font embedding | ✓ | ✓ |
| Unexpected font substitution | ✓ | |
| PDF/X profile present | ✓ | ✓ |
| Output intent present | ✓ | ✓ |
| Page boxes present | Basic | Detailed |
| Bleed correctness | | ✓ |
| ICC profile suitability | | ✓ |
| Image resolution | | ✓ |
| Image color space | | ✓ |
| Printing-press requirements | | ✓ |
| Professional final preflight | | ✓ |

---

## Design Principle

A PDF file existing on disk does not mean publication generation succeeded.

The application shall verify that the renderer produced the publication that was requested.

Rendering validation confirms structural and rendering correctness.

Press preflight subsequently confirms that the validated publication is suitable for professional printing.

# Chapter 5 – Renderer Contract and Replaceability

## RI-121 Purpose

The application shall interact with rendering technology through a defined Renderer Interface.

The Renderer Interface shall isolate renderer-specific implementation details from the rest of the application.

This boundary shall allow the selected rendering engine to be replaced in the future without redesigning:

- The genealogy database.
- GEDCOM import.
- Chart generation.
- Publication Model.
- Theme model.
- Publication configuration.

---

## RI-122 Renderer Interface

**Classification: SYSTEM-FIXED**

Every production Renderer Adapter shall implement the logical operations required by the Renderer Interface.

At minimum, the interface shall support:

- Renderer identification.
- Renderer availability checking.
- Capability checking.
- Publication rendering.
- Rendering-result reporting.

The exact programming-language interface shall be determined during implementation.

---

## RI-123 Renderer Identification

**Classification: RENDERER ADAPTER**

A Renderer Adapter shall identify:

- Renderer name.
- Renderer Adapter version.
- Rendering-engine version.
- Supported capabilities.

For Version 1, the production adapter shall identify Prince as the underlying rendering engine.

---

## RI-124 Capability Declaration

**Classification: RENDERER ADAPTER**

A Renderer Adapter shall declare the capabilities required by the application.

Relevant capabilities may include:

- Physical page sizing.
- Mixed page orientation.
- Arabic and RTL rendering.
- Unicode text.
- Font embedding.
- SVG rendering.
- Paged-media support.
- PDF generation.
- PDF/X-4 generation.
- Output-intent support.

A Renderer Adapter shall not be selected for a production operation requiring capabilities it does not provide.

---

## RI-125 Render Request

**Classification: APPLICATION INTERFACE**

The application shall submit a structured Render Request to the Renderer Adapter.

The Render Request shall provide or reference:

- Publication Model.
- Effective Theme.
- Publication configuration.
- Rendering mode.
- Production configuration where applicable.
- Requested output destination.

The Render Request shall not require the calling application component to construct renderer-specific command-line arguments.

---

## RI-126 Render Result

**Classification: APPLICATION INTERFACE**

The Renderer Adapter shall return a structured Render Result.

A successful result shall provide sufficient information to identify:

- Rendering job.
- Renderer used.
- Renderer version.
- Generated output.
- Rendering mode.
- Warnings.
- Validation information available at that stage.

A failed result shall provide:

- Failure status.
- Failure stage.
- Error category.
- Diagnostic information.
- User-facing error information where appropriate.

---

## RI-127 Renderer-Specific Configuration

**Classification: RENDERER ADAPTER / DEPLOYMENT CONFIGURATION**

Renderer-specific configuration shall remain outside the logical Publication Model and Theme.

For Prince, such configuration may include:

- Executable location.
- Supported Prince version.
- Prince-specific command options.
- Prince-specific CSS extensions.
- Environment requirements.

These properties shall not become genealogy or Theme properties.

---

## RI-128 Production Configuration

**Classification: PRODUCTION CONFIGURATION**

Production parameters that are not intrinsic to the Theme shall be supplied separately.

Examples include:

- Requested PDF profile.
- ICC output intent.
- Press-specific production options.
- Production validation requirements.

This allows the same Publication Model and Theme to be rendered for different production environments.

---

## RI-129 Renderer Replacement

**Classification: ARCHITECTURAL REQUIREMENT**

Replacing Prince with another rendering engine shall require implementation of a new Renderer Adapter.

Such replacement shall not require modification of authoritative:

- Person data.
- Family data.
- Family-child relationships.
- Publication IDs.
- Chart-generation rules.
- Publication Model semantics.
- Logical Theme semantics.

Renderer-specific translation may differ between adapters.

---

## RI-130 Intermediate Representation Independence

**Classification: ARCHITECTURAL REQUIREMENT**

HTML, CSS, and SVG are the selected intermediate technologies for the Version 1 Prince Renderer Adapter.

The abstract Renderer Interface shall not require every future renderer to consume HTML, CSS, or SVG.

A future Renderer Adapter may use another intermediate representation provided that it faithfully implements the same Publication Model and Effective Theme.

---

## RI-131 Output Equivalence

**Classification: SYSTEM REQUIREMENT**

Different compliant Renderer Adapters need not produce byte-identical PDF files.

They shall, however, preserve the intended publication semantics and visual requirements.

Equivalent rendering shall preserve, as applicable:

- Page geometry.
- Chart structure.
- Person placement.
- Person Box dimensions.
- Relationship geometry.
- Required textual content.
- Typography.
- Publication elements.
- Theme-defined visual characteristics.

---

## RI-132 No Renderer-Owned Genealogy Logic

**Classification: PROHIBITED**

A Renderer Adapter shall not contain authoritative genealogy logic.

In particular, it shall not independently determine:

- Parent-child relationships.
- Family membership.
- Child ordering.
- Chart membership.
- Repeated-person logic.
- Genealogy traversal.

Such information shall be supplied through the completed Publication Model.

---

## RI-133 No Renderer-Owned Layout Logic

**Classification: PROHIBITED**

A Renderer Adapter shall not become the authoritative chart-layout engine.

It shall not independently determine:

- Person Box placement.
- Child-row distribution.
- Relationship-line routing.
- Chart orientation.
- Chart pagination strategy.

The Renderer Adapter translates approved geometry into renderer-facing output.

---

## RI-134 Renderer Testing

**Classification: IMPLEMENTATION REQUIREMENT**

Each Renderer Adapter shall be testable independently against representative Publication Models.

Renderer tests should include cases covering:

- Arabic names.
- Long names.
- Mixed Arabic and Latin text.
- Publication IDs.
- Birth and death dates.
- Large families.
- Multiple family structures.
- Repeated individuals.
- Portrait pages.
- Landscape pages.
- Mixed-orientation publications.
- Multi-page charts.

Production-renderer tests shall additionally cover the required production PDF profile.

---

## RI-135 Reference Rendering Tests

**Classification: IMPLEMENTATION REQUIREMENT**

The project should maintain representative reference publications for regression testing.

Reference cases should allow changes to:

- Renderer Adapter.
- Rendering engine.
- Theme translation.
- Typography handling.

to be evaluated against previously approved results.

Reference testing shall focus on structural and visual equivalence rather than requiring byte-identical PDF files.

---

## RI-136 Prince Adapter

**Classification: VERSION 1 IMPLEMENTATION**

Version 1 shall provide a Prince Renderer Adapter.

The Prince Renderer Adapter shall be responsible for:

- Generating Prince-compatible HTML.
- Generating Prince-compatible CSS.
- Generating SVG where required.
- Applying Prince-specific paged-media instructions.
- Constructing the Prince invocation.
- Capturing Prince output.
- Returning a structured Render Result.

Prince-specific implementation details shall remain inside this adapter and the associated production-output layer.

---

## RI-137 Interface Stability

**Classification: ARCHITECTURAL REQUIREMENT**

The Renderer Interface should remain stable even when renderer implementation details evolve.

Changes to Prince command syntax, CSS extensions, executable location, or other renderer-specific behaviour should normally require changes only within the Prince Renderer Adapter or deployment configuration.

---

## RI-138 Failure Isolation

**Classification: SYSTEM-FIXED**

Failure of the rendering engine shall not corrupt authoritative Project or genealogy data.

A failed rendering operation may produce diagnostic artifacts but shall not alter:

- Persons.
- Families.
- Family-child relationships.
- Publication IDs.
- Project genealogy.
- Theme definitions.

---

## RI-139 Renderer Contract Completion

A Renderer Adapter shall be considered compliant only when it can:

1. Accept a valid Render Request.
2. Verify required capabilities and resources.
3. Translate the Publication Model and Effective Theme.
4. Invoke or operate the selected rendering engine.
5. Produce the requested publication output.
6. Capture renderer warnings and errors.
7. Return a structured Render Result.
8. Support the required rendering validation process.

---

## Renderer Boundary

The architectural boundary shall remain:

    Application
        │
        ├── Genealogy
        ├── Chart Generator
        ├── Publication Model
        ├── Publication Configuration
        └── Effective Theme
                 │
                 ▼
          Renderer Interface
                 │
          ┌──────┴──────┐
          │             │
          ▼             ▼
     Prince Adapter   Future Adapter
          │             │
          ▼             ▼
       Prince        Other Renderer
          │             │
          └──────┬──────┘
                 ▼
                PDF

---

## Design Principle

The application owns the genealogy, publication structure, layout, and design intent.

The Renderer Adapter owns translation into a particular rendering technology.

The rendering engine owns physical rendering.

No rendering technology shall become the authoritative source of genealogy, layout, or Theme semantics.