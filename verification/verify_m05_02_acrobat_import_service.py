#!/usr/bin/env python3
"""FB-M05-02B3A end-to-end manual Acrobat report import verification."""
import hashlib
import json
import sqlite3
import sys
from pathlib import Path

from familybook.production.registered_artifact_integrity import (
    RegisteredArtifactIntegrityError,
)
from tempfile import TemporaryDirectory

from familybook.db.contracts import ListArtifactPreflightRunsRequest, ListPreflightFindingsRequest
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.production.acrobat_preflight_report_parser import (
    parse_acrobat_preflight_report,
)
from familybook.production.acrobat_preflight_import_service import (
    AcrobatPreflightImportService, AcrobatPreflightImportError,
)

ROOT = Path(__file__).resolve().parent.parent
SQL = (ROOT / "resources/database/schema.sql").read_text(encoding="utf-8")


def ddl(name):
    start = SQL.index("CREATE TABLE " + name + " (")
    return SQL[start:SQL.index(";", start) + 1]


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python verification/verify_m05_02_acrobat_import_service.py PASS_REPORT.pdf FAIL_REPORT.pdf")
    reports = [Path(p).resolve(strict=True) for p in sys.argv[1:]]
    with TemporaryDirectory() as folder:
        project = Path(folder)
        db = project / "test.fbk"
        artifact_bytes = b"%PDF-1.7\n% Family Book M05-02 test artifact\n"
        artifact_directory = project / "production" / "artifacts"
        artifact_directory.mkdir(parents=True)
        artifact_file = artifact_directory / "test-artifact.pdf"
        artifact_file.write_bytes(artifact_bytes)
        artifact_checksum = hashlib.sha256(artifact_bytes).hexdigest()
        with sqlite3.connect(db) as con:
            con.execute("PRAGMA foreign_keys=ON")
            con.execute("""CREATE TABLE production_artifact (
                production_artifact_id INTEGER PRIMARY KEY,
                publication_id INTEGER NOT NULL,
                artifact_type TEXT NOT NULL,
                artifact_purpose TEXT NOT NULL,
                file_reference TEXT NOT NULL,
                filename TEXT NOT NULL,
                checksum TEXT NOT NULL,
                file_size_bytes INTEGER NOT NULL,
                generated_at TEXT NOT NULL,
                renderer_name TEXT NOT NULL,
                renderer_version TEXT NOT NULL,
                generation_state_version INTEGER NOT NULL
            )""")
            con.executescript(ddl("production_profile"))
            con.executescript(ddl("publication"))
            con.executescript(ddl("production_profile_value"))
            con.executescript(ddl("production_preflight_run"))
            con.executescript(ddl("production_preflight_finding"))
            con.execute(
                "INSERT INTO production_profile VALUES (1, 'Test', NULL, NULL, ?, ?)",
                ("2026-10-23T00:00:00+00:00",) * 2,
            )
            con.execute(
                "INSERT INTO publication VALUES (1, 1, ?, ?)",
                ("2026-10-23T00:00:00+00:00",) * 2,
            )
            con.execute(
                "INSERT INTO production_artifact VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    1, 1, "PDF", "DEVELOPMENT",
                    "production/artifacts/test-artifact.pdf",
                    "test-artifact.pdf", artifact_checksum, len(artifact_bytes),
                    "2026-10-23T00:00:00+00:00", "M05 test", "1", 1,
                ),
            )
        ops = Operations(Persistence())
        ops.connect(db)
        try:
            service = AcrobatPreflightImportService(project, ops)
            try:
                service.import_report(1, reports[0], operator_confirmed=False)
            except ValueError:
                pass
            else:
                raise AssertionError("Missing confirmation was accepted")
            # Both supplied Acrobat reports name a document other than the
            # registered test-artifact.pdf; a normal confirmation is insufficient.
            before_files = set((project / "production" / "preflight").glob("*")) if (project / "production" / "preflight").exists() else set()
            try:
                service.import_report(1, reports[0], operator_confirmed=True)
            except ValueError as exc:
                assert "Filename difference" in str(exc)
            else:
                raise AssertionError("Unconfirmed filename discrepancy accepted")
            assert set((project / "production" / "preflight").glob("*")) == before_files
            try:
                service.import_report(
                    1, reports[0], operator_confirmed=True,
                    filename_difference_confirmed=True,
                )
            except ValueError as exc:
                assert "written explanation" in str(exc)
            else:
                raise AssertionError("Unexplained filename discrepancy accepted")
            assert set((project / "production" / "preflight").glob("*")) == before_files

            expected_provenance = {}
            for index, (source, expected, count) in enumerate(
                zip(reports, ("PASS", "FAIL"), (0, 7))
            ):
                parsed_report = parse_acrobat_preflight_report(source)
                configured = (
                    parsed_report.profile if index == 0 else "Different configured profile"
                )
                with sqlite3.connect(db) as con:
                    con.execute(
                        "INSERT OR REPLACE INTO production_profile_value "
                        "(production_profile_value_id, production_profile_id, code, "
                        "property_group, data_type, value_text, updated_at) "
                        "VALUES (1, 1, 'PREFLIGHT_PROFILE_REFERENCE', 'PREFLIGHT', "
                        "'TEXT', ?, ?)",
                        (configured, "2026-10-23T00:00:00+00:00"),
                    )
                result = service.import_report(
                    1, source, operator_confirmed=True,
                    filename_difference_confirmed=True,
                    filename_difference_explanation="Registered PDF was renamed before Acrobat processing",
                )
                parsed_report = parse_acrobat_preflight_report(source)
                assert parsed_report.profile
                expected_provenance[result.preflight_run_id] = (
                    "Adobe Acrobat Pro",
                    parsed_report.acrobat_version,
                    parsed_report.profile,
                )
                assert result.outcome == expected and result.finding_count == count
                assert result.identity_basis == "OPERATOR_CONFIRMATION_ONLY"
                retained = project / result.report_reference
                assert retained.read_bytes() == source.read_bytes()
                assert result.report_checksum == hashlib.sha256(source.read_bytes()).hexdigest()
                sidecar = retained.with_suffix(".attestation.json")
                attestation = json.loads(sidecar.read_text(encoding="utf-8"))
                assert attestation["registered_filename"] == "test-artifact.pdf"
                assert attestation["filename_difference"] is True
                assert attestation["filename_difference_confirmed"] is True
                assert attestation["filename_difference_explanation"] == (
                    "Registered PDF was renamed before Acrobat processing"
                )
                assert attestation["retained_report_sha256"] == result.report_checksum
                assert attestation["configured_preflight_profile"] == configured
                assert attestation["acrobat_reported_profile"] == parsed_report.profile
                assert attestation["profile_comparison"] == (
                    "MATCH" if index == 0 else "MISMATCH"
                )
                findings = ops.execute(ListPreflightFindingsRequest(result.preflight_run_id))
                assert findings.success and len(findings.findings) == count
            history = ops.execute(ListArtifactPreflightRunsRequest(1))
            assert history.success and len(history.runs) == 2
            assert all(run.execution_status == "COMPLETED" for run in history.runs)
            assert set(expected_provenance) == {
                run.production_preflight_run_id for run in history.runs
            }
            for run in history.runs:
                assert (
                    run.preflight_provider,
                    run.preflight_version,
                    run.preflight_profile_reference,
                ) == expected_provenance[run.production_preflight_run_id]
            # EP-011: a known wrong-document association must not create
            # evidence or a preflight run, even when operator_confirmed=True.
            evidence_before = {
                p.relative_to(project)
                for p in (project / "production" / "preflight").rglob("*")
                if p.is_file()
            }
            try:
                service.import_report(
                    1,
                    reports[0],
                    operator_confirmed=True,
                    known_wrong_document=True,
                )
            except ValueError as exc:
                assert "wrong-document" in str(exc).lower()
            else:
                raise AssertionError("Known wrong-document association was accepted")
            evidence_after = {
                p.relative_to(project)
                for p in (project / "production" / "preflight").rglob("*")
                if p.is_file()
            }
            assert evidence_after == evidence_before, "Rejected report retained evidence"
            history = ops.execute(ListArtifactPreflightRunsRequest(1))
            assert history.success and len(history.runs) == 2, "Rejected report created a run"

            before = len(list((project / "production" / "preflight").glob("*.pdf")))
            try:
                service.import_report(999, reports[0], operator_confirmed=True)
            except RegisteredArtifactIntegrityError:
                pass
            else:
                raise AssertionError("Missing artifact accepted")
            after = len(list((project / "production" / "preflight").glob("*.pdf")))
            assert after == before, "Rejected import unexpectedly retained evidence"

            # EP-013: absent configured profile is explicitly recorded.
            with sqlite3.connect(db) as con:
                con.execute(
                    "DELETE FROM production_profile_value "
                    "WHERE code = 'PREFLIGHT_PROFILE_REFERENCE'"
                )
            unconfigured = service.import_report(
                1, reports[0], operator_confirmed=True,
                filename_difference_confirmed=True,
                filename_difference_explanation="Fixture filename differs",
            )
            unconfigured_attestation = json.loads(
                (project / unconfigured.report_reference)
                .with_suffix(".attestation.json").read_text(encoding="utf-8")
            )
            assert unconfigured_attestation["configured_preflight_profile"] is None
            assert unconfigured_attestation["profile_comparison"] == "NOT_CONFIGURED"
            before = len(list((project / "production" / "preflight").glob("*.pdf")))

            artifact_file.write_bytes(artifact_bytes + b"tampered")
            try:
                service.import_report(1, reports[0], operator_confirmed=True)
            except RegisteredArtifactIntegrityError:
                pass
            else:
                raise AssertionError("Tampered registered artifact accepted")
            assert len(list((project / "production" / "preflight").glob("*.pdf"))) == before
            history = ops.execute(ListArtifactPreflightRunsRequest(1))
            assert history.success and len(history.runs) == 3
        finally:
            ops.disconnect()
    print("[PASS] Acrobat report import, findings, evidence recovery and operator confirmation")


if __name__ == "__main__":
    main()
