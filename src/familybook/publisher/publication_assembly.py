from dataclasses import dataclass

from familybook.publisher.cover_assembly import (
    CoverAssembly,
)
from familybook.publisher.publication_section import (
    PublicationSection,
)


@dataclass(frozen=True)
class PublicationAssembly:
    """
    Complete logical runtime Publication assembly.
    """

    publication_id: int
    cover: CoverAssembly
    interior: tuple[PublicationSection, ...]
    theme_properties: tuple = ()
    production_profile: object | None = None
    
    @property
    def section_count(self) -> int:
        return len(self.interior)