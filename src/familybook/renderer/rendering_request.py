from dataclasses import dataclass


@dataclass(frozen=True)
class RenderingRequest:
    """
    Renderer-neutral request for final publication rendering.

    The request contains the complete renderer-facing publication
    representation produced by Publisher together with the requested
    output destination and resource base location.

    Renderer-specific execution details do not belong here.
    """

    publication_id: int
    html: str
    production_profile: object | None
    output_path: str
    output_intent_path: str | None = None
    base_path: str | None = None