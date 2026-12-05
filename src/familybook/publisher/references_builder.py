from familybook.publisher.reference_entry import (
    ReferenceEntry,
)


class ReferencesBuilder:
    """
    Build semantic References entries from
    Publication-authored References content.

    Blank-line-separated blocks define individual
    Reference entries.

    Authoritative authored order is preserved.
    """

    def build(
        self,
        content: str,
    ) -> tuple[ReferenceEntry, ...]:

        entries = []

        for block in content.replace("\r\n", "\n").split("\n\n"):
            text = block.strip()

            if not text:
                continue

            entries.append(
                ReferenceEntry(
                    text=text,
                )
            )

        return tuple(entries)