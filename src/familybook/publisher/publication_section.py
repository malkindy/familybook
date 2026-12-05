from dataclasses import dataclass
from enum import Enum
from typing import Any


class PublicationSectionType(Enum):
    """
    Controlled logical Publication section types.
    """

    TITLE_PAGE = "TITLE_PAGE"
    DEDICATION = "DEDICATION"
    ACKNOWLEDGEMENTS = "ACKNOWLEDGEMENTS"
    INTRODUCTION = "INTRODUCTION"
    EXPLANATORY_TEXT = "EXPLANATORY_TEXT"
    FAMILY_TREE = "FAMILY_TREE"
    INDEX = "INDEX"
    REFERENCES = "REFERENCES"

    @property
    def visibly_numbered(self) -> bool:
        """
        Whether pages belonging to this section participate
        in visible Publication page numbering.
        """

        return self in (
            PublicationSectionType.FAMILY_TREE,
            PublicationSectionType.INDEX,
            PublicationSectionType.REFERENCES,
        )

@dataclass(frozen=True)
class PublicationSectionRule:
    """
    Define how one logical Publication section is assembled.

    content_type identifies the persistent authored Publication
    Content used by the section, where applicable.

    A content_type of None identifies a structural section whose
    content is supplied by another Publisher input.
    """

    section_type: PublicationSectionType
    content_type: str | None
    identity: str
    required: bool


PUBLICATION_SECTION_RULES = (
    PublicationSectionRule(
        section_type=PublicationSectionType.DEDICATION,
        content_type="DEDICATION",
        identity="dedication",
        required=False,
    ),
    PublicationSectionRule(
        section_type=PublicationSectionType.ACKNOWLEDGEMENTS,
        content_type="ACKNOWLEDGEMENTS",
        identity="acknowledgements",
        required=False,
    ),
    PublicationSectionRule(
        section_type=PublicationSectionType.INTRODUCTION,
        content_type="INTRODUCTION",
        identity="introduction",
        required=False,
    ),
    PublicationSectionRule(
        section_type=PublicationSectionType.EXPLANATORY_TEXT,
        content_type="EXPLANATORY_TEXT",
        identity="explanatory-text",
        required=False,
    ),
    PublicationSectionRule(
        section_type=PublicationSectionType.FAMILY_TREE,
        content_type=None,
        identity="family-tree",
        required=True,
    ),
    PublicationSectionRule(
        section_type=PublicationSectionType.INDEX,
        content_type=None,
        identity="index",
        required=True,
    ),
    PublicationSectionRule(
    section_type=PublicationSectionType.REFERENCES,
    content_type="REFERENCES",
    identity="references",
    required=False,
    ),
    
)


@dataclass(frozen=True)
class PublicationSection:
    """
    One logical section of the Publication interior.
    """

    section_type: PublicationSectionType
    content: Any = None
    identity: str | None = None
    destination: str | None = None