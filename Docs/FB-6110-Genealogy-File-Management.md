# FB-6110 — Genealogy File Management

**Status:** Draft

**Version:** 1.0

---

# 1. Purpose

## 1.1 Objective

The purpose of this feature is to complete the Import Workspace by providing
basic management of GEDCOM genealogy files.

The user shall be able to:

- Upload a genealogy file.
- Delete a genealogy file.
- Select any available genealogy for import.

This feature is limited to managing the genealogy files stored in the
configured genealogy directory.

---

# 2. Scope

## In Scope

- List available GEDCOM files.
- Upload a GEDCOM file.
- Delete a GEDCOM file.
- Refresh the genealogy list after upload.
- Refresh the genealogy list after deletion.
- Display success and error messages.

## Out of Scope

The following capabilities are intentionally excluded from this feature:

- Rename genealogy files.
- Download genealogy files.
- Duplicate detection.
- Version management.
- Import history.
- File preview.
- Drag-and-drop upload.
- Multiple file upload.

---

# 3. Functional Requirements

## FB-6110-FR-001 — List Genealogy Files

The Import Workspace shall display all GEDCOM files located in the configured
genealogy directory.

Each genealogy shall display:

- File name
- Import action
- Delete action

---

## FB-6110-FR-002 — Upload Genealogy

The system shall allow the user to upload a GEDCOM file.

Upon successful upload the system shall:

- Store the file in the genealogy directory.
- Refresh the Import Workspace.
- Display a success message.

---

## FB-6110-FR-003 — Delete Genealogy

The system shall allow the user to delete a selected genealogy file.

Upon successful deletion the system shall:

- Remove the file from the genealogy directory.
- Refresh the Import Workspace.
- Display a success message.

---

## FB-6110-FR-004 — Import Genealogy

The existing import functionality shall continue to operate without
modification.

---

# 4. Validation Rules

## Upload Validation

The system shall reject uploads when:

- No file is selected.
- The filename is empty.
- The file extension is not `.ged`.

---

## Delete Validation

The system shall reject the delete request when:

- The requested file does not exist.

---

# 5. User Interface

The Import Workspace shall present the following information.

```
Import Workspace

---------------------------------------------------------

Available Genealogy Files

test.ged

[Import]    [Delete]

---------------------------------------------------------

smith-family.ged

[Import]    [Delete]

---------------------------------------------------------

Upload New Genealogy

[Choose File]

[Upload]
```

The page shall refresh after upload or deletion.

No asynchronous user interface is required.

---

# 6. Architecture

This feature belongs entirely to the Web Application layer.

No modifications shall be required to:

- ImportService
- ProjectService
- Project
- Importer
- BackgroundRunner

Implementation shall be limited to:

- Import Workspace routes
- Import Workspace templates
- Genealogy file management application service (if introduced)

---

# 7. Error Handling

The system shall notify the user when:

- Upload succeeds.
- Upload fails.
- Delete succeeds.
- Delete fails.
- Invalid file type is uploaded.
- Requested file cannot be found.

---

# 8. Acceptance Criteria

The feature shall be considered complete when:

1. A user can upload a valid GEDCOM file.
2. The uploaded file immediately appears in the genealogy list.
3. A user can delete an existing GEDCOM file.
4. The deleted file no longer appears in the genealogy list.
5. Import functionality continues to operate without regression.
6. Appropriate success and error messages are displayed for all supported operations.

---

# 9. Future Enhancements

The following enhancements are intentionally deferred:

- Rename genealogy files.
- Duplicate file detection.
- Overwrite confirmation.
- File metadata.
- Upload progress.
- Drag-and-drop upload.
- Download genealogy files.
- File versioning.