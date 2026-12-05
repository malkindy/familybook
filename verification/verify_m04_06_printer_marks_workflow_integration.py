#!/usr/bin/env python3
"""FB-M04-06B4B: printer marks wired into registered-PDF evaluation."""
import hashlib
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from familybook.production.internal_evaluation_service import ProductionInternalEvaluationService
from familybook.production.printer_marks import (
    PrinterMarkObservation, PrinterMarkRequirement, PrinterMarksEvidence,
)
from familybook.production.printer_marks_evaluator import evaluate_printer_marks
from familybook.production.compliance_result import ProductionComplianceResult, ProductionFinding


class Operations:
    def __init__(self, artifact):
        self.artifact = artifact
        self.records = []

    def execute(self, request):
        if type(request).__name__ == "GetProductionArtifactRequest":
            return SimpleNamespace(success=True, artifact=self.artifact)
        self.records.append(request)
        return SimpleNamespace(success=True)


class PdfInspector:
    def __init__(self, digest):
        self.digest = digest
    def inspect(self, path):
        return SimpleNamespace(artifact_sha256=self.digest, page_count=1)


class Checker:
    def __init__(self):
        self.calls = []
    def check(self, profile, inspection, **kwargs):
        self.calls.append(kwargs)
        if "printer_mark_requirements" in kwargs:
            status, message = evaluate_printer_marks(
                kwargs["printer_mark_requirements"],
                kwargs["printer_marks_evidence"],
                artifact_sha256=kwargs["artifact_sha256"],
                page_count=inspection.page_count,
            )
        else:
            status, message = "PASS", "Legacy inspection"
        return ProductionComplianceResult(
            findings=(ProductionFinding(
                source="VALIDATION", requirement_code="PRINTER_MARKS" if kwargs.get("printer_mark_requirements") is not None else "LEGACY",
                severity="INFO" if status == "PASS" else "WARNING" if status == "NOT_EVALUATED" else "ERROR",
                status=status, message=message, blocks_approval=status != "PASS",
            ),), passed=status == "PASS",
        )


def main():
    with TemporaryDirectory() as tmp:
        project = Path(tmp)
        pdf = project / "registered.pdf"
        pdf.write_bytes(b"%PDF-1.4\nfixture\n%%EOF\n")
        digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
        artifact = SimpleNamespace(
            artifact_type="PDF", file_reference="registered.pdf",
            file_size_bytes=pdf.stat().st_size, checksum=digest,
        )
        operations = Operations(artifact)
        checker = Checker()
        marks = PrinterMarksEvidence(
            artifact_sha256=digest,
            observations=(PrinterMarkObservation(
                page_number=1, kind="CROP", present=True,
                configuration_verified=True, inspection_complete=True,
            ),),
            inspected_pages=(1,), artifact_coverage_complete=True,
            inspection_supported=True, inspector_name="controlled fixture",
        )
        current = [marks]
        service = ProductionInternalEvaluationService(
            operations, project, inspector=PdfInspector(digest), checker=checker,
            printer_marks_inspector=lambda path: current[0],
        )
        requirements = (PrinterMarkRequirement("CROP", "REQUIRED"),)

        def evaluate(profile=object(), **kwargs):
            return service.evaluate_artifact(
                production_artifact_id=1, production_profile=profile,
                requirements_reference="B4B", **kwargs,
            )

        evaluate()
        assert checker.calls[-1] == {"artifact_sha256": digest}
        assert operations.records[-1].evaluation_result == "PASS"
        print("[PASS] Legacy evaluation call unchanged")

        evaluate(printer_mark_requirements=requirements)
        assert checker.calls[-1]["artifact_sha256"] == digest
        assert operations.records[-1].evaluation_result == "PASS"
        print("[PASS] Independent PDF evidence passed to compliance")

        profile = SimpleNamespace(properties=(SimpleNamespace(code="PRINTER_MARKS", value="CROP_MARKS"),))
        current[0] = replace(marks, observations=marks.observations + (
            PrinterMarkObservation(1, "REGISTRATION", False, None, True),
        ))
        evaluate(profile)
        assert operations.records[-1].evaluation_result == "PASS"
        assert checker.calls[-1]["printer_mark_requirements"] == (
            PrinterMarkRequirement("CROP", "REQUIRED"),
            PrinterMarkRequirement("REGISTRATION", "PROHIBITED"),
        )
        before = len(operations.records)
        try:
            evaluate(profile, printer_mark_requirements=())
        except ValueError as exc:
            assert "conflict" in str(exc)
        else:
            raise AssertionError("Configured requirements bypassed")
        assert len(operations.records) == before
        print("[PASS] Profile automatically activates marks and rejects conflicting override")

        current[0] = replace(marks, inspection_supported=False,
                             artifact_coverage_complete=False,
                             unsupported_configurations=("unsupported grammar",))
        evaluate(printer_mark_requirements=requirements)
        assert operations.records[-1].evaluation_result == "NOT_EVALUATED"
        print("[PASS] Unsupported inspection blocks approval")

        before = len(operations.records)
        current[0] = replace(marks, artifact_sha256="0" * 64)
        try:
            evaluate(printer_mark_requirements=requirements)
        except ValueError as exc:
            assert "identity" in str(exc)
        else:
            raise AssertionError("Mismatched printer-mark PDF evidence accepted")
        assert len(operations.records) == before
        print("[PASS] Mismatched mark evidence rejected before persistence")

        current[0] = marks
        service._inspector = PdfInspector("1" * 64)
        try:
            evaluate(printer_mark_requirements=requirements)
        except ValueError:
            pass
        else:
            raise AssertionError("Mismatched general PDF evidence accepted")
        assert len(operations.records) == before
        print("[PASS] Mismatched general inspection rejected before persistence")

        service._inspector = PdfInspector(digest)
        def mutate(path):
            pdf.write_bytes(pdf.read_bytes() + b"changed")
            return marks
        service._printer_marks_inspector = mutate
        try:
            evaluate(printer_mark_requirements=requirements)
        except ValueError:
            pass
        else:
            raise AssertionError("Changed PDF accepted")
        assert len(operations.records) == before
        print("[PASS] PDF mutation during mark inspection rejected")

    print("[PASS] M04-06B4B printer marks workflow integration")


if __name__ == "__main__":
    main()
