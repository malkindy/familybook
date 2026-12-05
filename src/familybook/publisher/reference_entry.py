from dataclasses import dataclass


@dataclass(frozen=True)
class ReferenceEntry:
    """
    One semantic References entry.

    Entries preserve Publication-authored order.

    Physical pagination and column placement are
    deliberately absent from this model.
    """

    text: str