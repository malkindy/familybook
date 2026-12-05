from dataclasses import dataclass


@dataclass(frozen=True)
class HtmlPublicationRepresentation:
    """
    Complete renderer-facing HTML representation
    of one Publication.

    This is the Publisher output consumed by a
    Renderer Adapter.

    Renderer-specific execution and physical PDF
    production are outside this model.
    """

    publication_id: int
    html: str
    production_profile: object | None = None