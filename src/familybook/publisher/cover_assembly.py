from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class CoverComponent:
    """
    One logical Cover component.
    """

    content: Any = None
    background_image: Any = None


@dataclass(frozen=True)
class CoverAssembly:
    """
    Logical Publication Cover.

    Front Cover and Back Cover always exist
    logically. Physical spine, flaps, bleed,
    and imposition belong to Production.
    """

    front_cover: CoverComponent
    back_cover: CoverComponent