from dataclasses import dataclass


@dataclass(frozen=True)
class ProductionFinding:
    """
    Result of evaluating one Production requirement.
    """

    source: str
    requirement_code: str
    severity: str
    status: str
    message: str
    blocks_approval: bool


@dataclass(frozen=True)
class ProductionComplianceResult:
    """
    Complete technical Production compliance result.
    """

    findings: tuple[ProductionFinding, ...]
    passed: bool