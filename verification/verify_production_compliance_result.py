#!/usr/bin/env python3

"""
FB-10300 — Production Compliance Result Verification
"""

from familybook.production.compliance_result import (
    ProductionComplianceResult,
    ProductionFinding,
)


def main():

    print("=" * 70)
    print(
        "FB-10300 — Production Compliance Result Verification"
    )
    print("=" * 70)

    finding = ProductionFinding(
        source="PREFLIGHT",
        requirement_code="PDF_STANDARD",
        severity="INFO",
        status="PASS",
        message="PDF standard requirement satisfied.",
        blocks_approval=False,
    )

    result = ProductionComplianceResult(
        findings=(finding,),
        passed=True,
    )

    assert result.findings == (finding,)
    assert result.passed is True

    assert finding.source == "PREFLIGHT"
    assert finding.requirement_code == "PDF_STANDARD"
    assert finding.severity == "INFO"
    assert finding.status == "PASS"
    assert finding.blocks_approval is False

    print(f"Findings : {len(result.findings)}")
    print(f"Passed   : {result.passed}")
    print()
    print("[PASS] Production Compliance Result")


if __name__ == "__main__":
    main()