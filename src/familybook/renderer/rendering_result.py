from dataclasses import dataclass


@dataclass(frozen=True)
class RenderingResult:
    """
    Result returned by a Renderer Adapter.

    The result reports whether rendering succeeded and
    captures the renderer process outcome without exposing
    renderer-specific behavior to Publisher.
    """

    success: bool
    output_path: str
    exit_code: int
    stdout: str
    stderr: str