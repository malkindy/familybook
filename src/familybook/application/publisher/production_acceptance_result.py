from dataclasses import dataclass

from familybook.renderer.rendering_result import (
    RenderingResult,
)
from familybook.production.artifact_inspection import (
    ArtifactInspection,
)
from familybook.production.compliance_result import (
    ProductionComplianceResult,
)


@dataclass(frozen=True)
class ProductionAcceptanceResult:
    """
    Result of rendering and technically evaluating
    a candidate Publication PDF for Production.
    """

    rendering_result: RenderingResult
    artifact_inspection: ArtifactInspection | None
    compliance_result: ProductionComplianceResult | None

    @property
    def passed(self) -> bool:
        """
        Return whether the candidate PDF passed the
        complete technical Production acceptance path.
        """

        return (
            self.rendering_result.success
            and self.artifact_inspection is not None
            and self.compliance_result is not None
            and self.compliance_result.passed
        )