"""PD-05A: pure readiness policy verification, no project writes."""
from dataclasses import replace
from familybook.db.contracts import (
    ProductionEvaluationHistoryRecord, ProductionFindingHistoryRecord,
    ProductionPreflightRunHistoryRecord,
)
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.print_readiness import assess_print_readiness


def main():
    profile = ProductionProfileDefinition("Test", None, None, ())
    finding = ProductionFindingHistoryRecord(1, 1, "TEST", "PASS", "INFO", False,
                                             None, None, None, "TEST", None, "Test", "now")
    evaluation = ProductionEvaluationHistoryRecord(1, 3, "PASS", "Test", "1", "now", "profile", None, (finding,))
    run = ProductionPreflightRunHistoryRecord(1, 3, "Acrobat", "1", "X4", "COMPLETED", "PASS", "now", "report", "digest")
    base = dict(artifact_id=3, profile=profile, evaluation=evaluation,
                artifact_verified=True, evaluation_profile_verified=True, coverage_verified=True)
    def check(label, expected, **changes):
        result = assess_print_readiness(**(base | changes))
        assert result.status == expected, (label, result)
        print("[PASS]", label)
    check("Optional external evidence not mandatory", "READY")
    check("Missing internal evaluation", "INCOMPLETE", evaluation=None)
    check("Unverified artifact", "INCOMPLETE", artifact_verified=False)
    check("Unverified profile", "INCOMPLETE", evaluation_profile_verified=False)
    check("Unverified coverage", "INCOMPLETE", coverage_verified=False)
    evaluation.evaluation_result = "FAIL"
    check("Internal FAIL overrides Acrobat PASS", "NOT_READY", external_run=run)
    evaluation.evaluation_result = "PASS"
    finding.evaluation_result = "NOT_EVALUATED"
    check("Incomplete finding cannot establish readiness", "INCOMPLETE")
    finding.evaluation_result = "PASS"
    evaluation.production_artifact_id = 2
    check("Older internal evaluation excluded", "INCOMPLETE")
    evaluation.production_artifact_id = 3
    required = replace(profile, properties=(ProductionPropertyRecord("PREFLIGHT_PROFILE_REFERENCE", "PREFLIGHT", "TEXT", None, "X4"),))
    check("Required external evidence missing", "INCOMPLETE", profile=required)
    check("Unverified external PASS", "INCOMPLETE", profile=required, external_run=run)
    check("Verified matching external PASS", "READY", profile=required, external_run=run, external_evidence_verified=True)
    run.preflight_profile_reference = "Other"
    check("External profile mismatch", "INCOMPLETE", profile=required, external_run=run, external_evidence_verified=True)
    run.preflight_result = "FAIL"
    check("External FAIL blocks readiness", "NOT_READY", external_run=run)
    run.production_artifact_id = 2
    check("Older external result excluded", "INCOMPLETE", profile=required, external_run=run)
    standard = replace(profile, properties=(ProductionPropertyRecord("PDF_STANDARD", "PDF", "TEXT", None, "PDF/X-4"),))
    check("Internal PASS alone cannot prove PDF/X", "INCOMPLETE", profile=standard)
    check("Independent standard proof permits readiness", "READY", profile=standard, standard_compliance_verified=True)
    print("PD-05A readiness policy: PASS")


if __name__ == "__main__":
    main()
