from abc import ABC, abstractmethod

from familybook.renderer.measurement_request import (
    MeasurementRequest,
)
from familybook.renderer.measurement_result import (
    MeasurementResult,
)
from familybook.renderer.rendering_request import (
    RenderingRequest,
)
from familybook.renderer.rendering_result import (
    RenderingResult,
)


class RendererAdapter(ABC):
    """
    Renderer-neutral contract for publication rendering
    and physical measurement.

    Concrete renderer implementations are responsible for
    translating renderer-neutral requests into renderer-specific
    execution.
    """

    @abstractmethod
    def measure(
        self,
        request: MeasurementRequest,
    ) -> MeasurementResult:
        """
        Measure requested publication elements after layout.
        """

        raise NotImplementedError

    @abstractmethod
    def render(
        self,
        request: RenderingRequest,
    ) -> RenderingResult:
        """
        Render one final publication request.
        """

        raise NotImplementedError