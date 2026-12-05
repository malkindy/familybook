#!/usr/bin/env python3

"""
FB-1100 — Production Constraint Verification

Verify SQLite production constraints using an
in-memory database.

Existing project databases are never modified.
"""

import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCHEMA = PROJECT_ROOT / "resources/database/schema.sql"


def main():
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA.read_text(encoding="utf-8"))

    # Temporarily disable foreign-key enforcement so
    # the CHECK constraint can be tested independently.
    db.execute("PRAGMA foreign_keys = OFF")

    try:
        db.execute(
            """
            INSERT INTO production_evaluation (
                production_artifact_id,
                evaluation_result,
                evaluator_name,
                evaluator_version,
                evaluated_at,
                requirements_reference
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                999999999,
                "INVALID",
                "Verification",
                "1.0",
                "2026-10-09T00:00:00Z",
                "FB-1100",
            ),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: Invalid evaluation result rejected")
    else:
        raise AssertionError(
            "FAIL: Invalid evaluation result accepted"
        )

    finally:
        pass

    # Verify production finding constraints independently.
    finding_tests = [
        ("evaluation_result", "INVALID"),
        ("severity", "INVALID"),
        ("is_blocking", 2),
    ]

    for column, invalid_value in finding_tests:
        try:
            db.execute(
                f"""
                INSERT INTO production_finding (
                    production_evaluation_id,
                    requirement_code,
                    evaluation_result,
                    severity,
                    is_blocking,
                    evidence_provenance,
                    message,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    999999999,
                    "TEST-001",
                    invalid_value if column == "evaluation_result" else "FAIL",
                    invalid_value if column == "severity" else "ERROR",
                    invalid_value if column == "is_blocking" else 1,
                    "Verification",
                    "Constraint verification",
                    "2026-10-09T00:00:00Z",
                ),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(f"PASS: production_finding.{column}")
        else:
            raise AssertionError(
                f"FAIL: production_finding.{column} accepted invalid value"
            )


    # Verify preflight execution status.
    try:
        db.execute(
            """
            INSERT INTO production_preflight_run (
                production_artifact_id,
                execution_status,
                preflight_result
            )
            VALUES (?, ?, ?)
            """,
            (999999999, "INVALID", "NOT_EVALUATED"),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: Invalid preflight execution status rejected")
    else:
        raise AssertionError(
            "FAIL: Invalid preflight execution status accepted"
        )


    # A PASS result requires COMPLETED execution status.
    try:
        db.execute(
            """
            INSERT INTO production_preflight_run (
                production_artifact_id,
                execution_status,
                preflight_result
            )
            VALUES (?, ?, ?)
            """,
            (999999999, "PENDING", "PASS"),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: Preflight PASS requires COMPLETED status")
    else:
        raise AssertionError(
            "FAIL: PENDING preflight accepted PASS result"
        )


    # A completed preflight requires a report and checksum.
    for missing_field in ("report_reference", "report_checksum"):
        values = {
            "production_artifact_id": 999999999,
            "preflight_provider": "Verification",
            "execution_status": "COMPLETED",
            "preflight_result": "PASS",
            "executed_at": "2026-10-09T00:00:00Z",
            "report_reference": "verification-report.pdf",
            "report_checksum": "a" * 64,
        }

        values[missing_field] = None

        columns = ", ".join(values)
        placeholders = ", ".join("?" for _ in values)

        try:
            db.execute(
                f"INSERT INTO production_preflight_run "
                f"({columns}) VALUES ({placeholders})",
                tuple(values.values()),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(
                f"PASS: COMPLETED preflight requires {missing_field}"
            )
        else:
            raise AssertionError(
                f"FAIL: COMPLETED preflight accepted missing {missing_field}"
            )


    # An active preflight requires provider and execution timestamp.
    for missing_field in ("preflight_provider", "executed_at"):
        values = {
            "production_artifact_id": 999999999,
            "preflight_provider": "Verification",
            "execution_status": "RUNNING",
            "preflight_result": "NOT_EVALUATED",
            "executed_at": "2026-10-09T00:00:00Z",
        }

        values[missing_field] = None

        columns = ", ".join(values)
        placeholders = ", ".join("?" for _ in values)

        try:
            db.execute(
                f"INSERT INTO production_preflight_run "
                f"({columns}) VALUES ({placeholders})",
                tuple(values.values()),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(f"PASS: RUNNING preflight requires {missing_field}")
        else:
            raise AssertionError(
                f"FAIL: RUNNING preflight accepted missing {missing_field}"
            )


    # Verify preflight report checksum formatting.
    checksum_tests = [
        ("short checksum", "a" * 63),
        ("non-hexadecimal checksum", "g" * 64),
    ]

    for label, invalid_checksum in checksum_tests:
        try:
            db.execute(
                """
                INSERT INTO production_preflight_run (
                    production_artifact_id,
                    execution_status,
                    preflight_result,
                    report_checksum
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    999999999,
                    "PENDING",
                    "NOT_EVALUATED",
                    invalid_checksum,
                ),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(f"PASS: Preflight rejects {label}")
        else:
            raise AssertionError(
                f"FAIL: Preflight accepted {label}"
            )


    # Verify authorization type enumeration.
    try:
        db.execute(
            """
            INSERT INTO production_authorization (
                production_artifact_id,
                authorization_type,
                authorization_requirement,
                authorized_by,
                authorized_role,
                authorized_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                999999999,
                "INVALID",
                "REQUIRED",
                "Verification",
                "Reviewer",
                "2026-10-09T00:00:00Z",
            ),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: Invalid authorization type rejected")
    else:
        raise AssertionError(
            "FAIL: Invalid authorization type accepted"
        )


    # A revocation must reference an earlier authorization.
    try:
        db.execute(
            """
            INSERT INTO production_authorization (
                production_artifact_id,
                authorization_type,
                authorization_requirement,
                authorized_by,
                authorized_role,
                authorized_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                999999999,
                "REVOCATION",
                "REQUIRED",
                "Verification",
                "Reviewer",
                "2026-10-09T00:00:00Z",
            ),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: REVOCATION requires related_authorization_id")
    else:
        raise AssertionError(
            "FAIL: REVOCATION accepted without prior authorization"
        )


    # Warning acceptance must identify specific warning evidence.
    try:
        db.execute(
            """
            INSERT INTO production_authorization (
                production_artifact_id,
                authorization_type,
                authorization_requirement,
                authorized_by,
                authorized_role,
                authorized_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                999999999,
                "WARNING_ACCEPTANCE",
                "REQUIRED",
                "Verification",
                "Reviewer",
                "2026-10-09T00:00:00Z",
            ),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: WARNING_ACCEPTANCE requires warning evidence")
    else:
        raise AssertionError(
            "FAIL: WARNING_ACCEPTANCE accepted without warning evidence"
        )


    # Warning acceptance cannot combine internal and external evidence.
    try:
        db.execute(
            """
            INSERT INTO production_authorization (
                production_artifact_id,
                authorization_type,
                authorization_requirement,
                authorized_by,
                authorized_role,
                authorized_at,
                warning_finding_id,
                warning_preflight_run_id,
                warning_report_checksum,
                warning_report_locator
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                999999999,
                "WARNING_ACCEPTANCE",
                "REQUIRED",
                "Verification",
                "Reviewer",
                "2026-10-09T00:00:00Z",
                999999999,
                999999999,
                "a" * 64,
                "report:warning-1",
            ),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: WARNING_ACCEPTANCE rejects mixed warning evidence")
    else:
        raise AssertionError(
            "FAIL: WARNING_ACCEPTANCE accepted mixed warning evidence"
        )


    # External warning evidence requires checksum and locator.
    for missing_field in (
        "warning_report_checksum",
        "warning_report_locator",
    ):
        values = {
            "production_artifact_id": 999999999,
            "authorization_type": "WARNING_ACCEPTANCE",
            "authorization_requirement": "REQUIRED",
            "authorized_by": "Verification",
            "authorized_role": "Reviewer",
            "authorized_at": "2026-10-09T00:00:00Z",
            "warning_preflight_run_id": 999999999,
            "warning_report_checksum": "a" * 64,
            "warning_report_locator": "report:warning-1",
        }

        values[missing_field] = None

        columns = ", ".join(values)
        placeholders = ", ".join("?" for _ in values)

        try:
            db.execute(
                f"INSERT INTO production_authorization "
                f"({columns}) VALUES ({placeholders})",
                tuple(values.values()),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(
                f"PASS: External warning requires {missing_field}"
            )
        else:
            raise AssertionError(
                f"FAIL: External warning accepted missing {missing_field}"
            )


    # Verify external warning report checksum formatting.
    checksum_tests = [
        ("short warning checksum", "a" * 63),
        ("non-hexadecimal warning checksum", "g" * 64),
    ]

    for label, invalid_checksum in checksum_tests:
        try:
            db.execute(
                """
                INSERT INTO production_authorization (
                    production_artifact_id,
                    authorization_type,
                    authorization_requirement,
                    authorized_by,
                    authorized_role,
                    authorized_at,
                    warning_preflight_run_id,
                    warning_report_checksum,
                    warning_report_locator
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    999999999,
                    "WARNING_ACCEPTANCE",
                    "REQUIRED",
                    "Verification",
                    "Reviewer",
                    "2026-10-09T00:00:00Z",
                    999999999,
                    invalid_checksum,
                    "report:warning-1",
                ),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(f"PASS: Authorization rejects {label}")
        else:
            raise AssertionError(
                f"FAIL: Authorization accepted {label}"
            )


    # Verify artifact lifecycle event type enumeration.
    try:
        db.execute(
            """
            INSERT INTO production_artifact_event (
                production_artifact_id,
                event_type,
                event_at,
                actor_identity,
                artifact_checksum
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                999999999,
                "INVALID",
                "2026-10-09T00:00:00Z",
                "Verification",
                "a" * 64,
            ),
        )
    except sqlite3.IntegrityError as exc:
        if "CHECK constraint failed" not in str(exc):
            raise
        print("PASS: Invalid artifact lifecycle event type rejected")
    else:
        raise AssertionError(
            "FAIL: Invalid artifact lifecycle event type accepted"
        )


    # Verify artifact lifecycle event checksum formatting.
    checksum_tests = [
        ("short artifact checksum", "a" * 63),
        ("non-hexadecimal artifact checksum", "g" * 64),
    ]

    for label, invalid_checksum in checksum_tests:
        try:
            db.execute(
                """
                INSERT INTO production_artifact_event (
                    production_artifact_id,
                    event_type,
                    event_at,
                    actor_identity,
                    artifact_checksum
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    999999999,
                    "ARCHIVE",
                    "2026-10-09T00:00:00Z",
                    "Verification",
                    invalid_checksum,
                ),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(f"PASS: Artifact event rejects {label}")
        else:
            raise AssertionError(
                f"FAIL: Artifact event accepted {label}"
            )


    # DELIVER events require delivery and readiness evidence.
    for missing_field in (
        "delivery_reference",
        "readiness_evidence_reference",
    ):
        values = {
            "production_artifact_id": 999999999,
            "event_type": "DELIVER",
            "event_at": "2026-10-09T00:00:00Z",
            "actor_identity": "Verification",
            "artifact_checksum": "a" * 64,
            "delivery_reference": "delivery-001",
            "readiness_evidence_reference": "readiness-001",
        }

        values[missing_field] = None

        columns = ", ".join(values)
        placeholders = ", ".join("?" for _ in values)

        try:
            db.execute(
                f"INSERT INTO production_artifact_event "
                f"({columns}) VALUES ({placeholders})",
                tuple(values.values()),
            )
        except sqlite3.IntegrityError as exc:
            if "CHECK constraint failed" not in str(exc):
                raise
            print(f"PASS: DELIVER requires {missing_field}")
        else:
            raise AssertionError(
                f"FAIL: DELIVER accepted missing {missing_field}"
            )

    db.close()


if __name__ == "__main__":
    main()


def verify_positive_production_chain():
    """
    Verify valid production records using a separate
    in-memory database with foreign keys enabled.
    """

    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA.read_text(encoding="utf-8"))

    try:
        timestamp = "2026-10-09T00:00:00Z"

        cursor = db.execute(
            """
            INSERT INTO production_profile (
                name,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?)
            """,
            (
                "FB-1100 Verification Profile",
                timestamp,
                timestamp,
            ),
        )

        profile_id = cursor.lastrowid

        cursor = db.execute(
            """
            INSERT INTO publication (
                production_profile_id,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?)
            """,
            (
                profile_id,
                timestamp,
                timestamp,
            ),
        )

        publication_id = cursor.lastrowid

        assert db.execute(
            """
            SELECT production_profile_id
            FROM publication
            WHERE publication_id = ?
            """,
            (publication_id,),
        ).fetchone() == (profile_id,)

        assert db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall() == []


        # Create a valid production artifact.
        artifact_checksum = "a" * 64

        cursor = db.execute(
            """
            INSERT INTO production_artifact (
                publication_id,
                artifact_type,
                artifact_purpose,
                file_reference,
                filename,
                checksum,
                file_size_bytes,
                generated_at,
                renderer_name,
                renderer_version,
                generation_state_version,
                generation_state
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                publication_id,
                "PDF",
                "DEVELOPMENT",
                "verification/test-artifact.pdf",
                "test-artifact.pdf",
                artifact_checksum,
                1024,
                timestamp,
                "Verification Renderer",
                "1.0",
                1,
                "{}",
            ),
        )

        artifact_id = cursor.lastrowid

        assert db.execute(
            """
            SELECT publication_id
            FROM production_artifact
            WHERE production_artifact_id = ?
            """,
            (artifact_id,),
        ).fetchone() == (publication_id,)

        assert db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall() == []


        # Create a valid evaluation of the production artifact.
        cursor = db.execute(
            """
            INSERT INTO production_evaluation (
                production_artifact_id,
                evaluation_result,
                evaluator_name,
                evaluator_version,
                evaluated_at,
                requirements_reference
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                artifact_id,
                "PASS",
                "FB-1100 Verification",
                "1.0",
                timestamp,
                "FB-1000",
            ),
        )

        evaluation_id = cursor.lastrowid

        assert db.execute(
            """
            SELECT production_artifact_id
            FROM production_evaluation
            WHERE production_evaluation_id = ?
            """,
            (evaluation_id,),
        ).fetchone() == (artifact_id,)

        assert db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall() == []


        # Create a finding linked to the evaluation.
        cursor = db.execute(
            """
            INSERT INTO production_finding (
                production_evaluation_id,
                requirement_code,
                evaluation_result,
                severity,
                is_blocking,
                evidence_provenance,
                message,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                evaluation_id,
                "FB-1100-TEST",
                "PASS",
                "INFO",
                0,
                "INTERNAL_EVALUATION",
                "Positive verification finding",
                timestamp,
            ),
        )

        finding_id = cursor.lastrowid

        assert db.execute(
            """
            SELECT production_evaluation_id
            FROM production_finding
            WHERE production_finding_id = ?
            """,
            (finding_id,),
        ).fetchone() == (evaluation_id,)

        assert db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall() == []


        # Create a completed external preflight run.
        report_checksum = "b" * 64

        cursor = db.execute(
            """
            INSERT INTO production_preflight_run (
                production_artifact_id,
                preflight_provider,
                preflight_version,
                preflight_profile_reference,
                execution_status,
                preflight_result,
                executed_at,
                report_reference,
                report_checksum
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                artifact_id,
                "FB-1100 Verification Provider",
                "1.0",
                "verification-profile",
                "COMPLETED",
                "PASS",
                timestamp,
                "verification/preflight-report.pdf",
                report_checksum,
            ),
        )

        preflight_run_id = cursor.lastrowid

        assert db.execute(
            """
            SELECT production_artifact_id
            FROM production_preflight_run
            WHERE production_preflight_run_id = ?
            """,
            (preflight_run_id,),
        ).fetchone() == (artifact_id,)

        assert db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall() == []


        # Create a valid production authorization.
        cursor = db.execute(
            """
            INSERT INTO production_authorization (
                production_artifact_id,
                authorization_type,
                authorization_requirement,
                authorized_by,
                authorized_role,
                authorized_at,
                decision_reason
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                artifact_id,
                "APPROVAL",
                "REQUIRED",
                "FB-1100 Verification",
                "Reviewer",
                timestamp,
                "Synthetic authorization for schema verification",
            ),
        )

        authorization_id = cursor.lastrowid

        assert db.execute(
            """
            SELECT production_artifact_id, authorization_type
            FROM production_authorization
            WHERE production_authorization_id = ?
            """,
            (authorization_id,),
        ).fetchone() == (artifact_id, "APPROVAL")

        assert db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall() == []


        # Create a valid artifact lifecycle event.
        cursor = db.execute(
            """
            INSERT INTO production_artifact_event (
                production_artifact_id,
                event_type,
                event_at,
                actor_identity,
                artifact_checksum,
                event_reason
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                artifact_id,
                "ARCHIVE",
                timestamp,
                "FB-1100 Verification",
                artifact_checksum,
                "Synthetic lifecycle event for schema verification",
            ),
        )

        event_id = cursor.lastrowid

        assert db.execute(
            """
            SELECT production_artifact_id, event_type, artifact_checksum
            FROM production_artifact_event
            WHERE production_artifact_event_id = ?
            """,
            (event_id,),
        ).fetchone() == (artifact_id, "ARCHIVE", artifact_checksum)

        assert db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall() == []

        print("PASS: Valid artifact lifecycle event created")
        print("PASS: Lifecycle event references correct artifact")
        print("PASS: Lifecycle event preserves artifact checksum")

        print("PASS: Valid production authorization created")
        print("PASS: Authorization references correct artifact")

        print("PASS: Valid external preflight run created")
        print("PASS: Preflight references correct artifact")

        print("PASS: Valid production finding created")
        print("PASS: Finding references correct evaluation")

        print("PASS: Valid production evaluation created")
        print("PASS: Evaluation references correct artifact")

        print("PASS: Valid production artifact created")
        print("PASS: Artifact references correct publication")

        print("PASS: Valid production profile created")
        print("PASS: Valid publication references production profile")
        print("PASS: Positive verification foreign keys valid")

    finally:
        db.close()


if __name__ == "__main__":
    verify_positive_production_chain()
