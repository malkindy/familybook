"""
Family Book Layout Subsystem

Person Box Content Formatter.

Converts one Publication Person into presentation-ready
Person Box textual content.

The formatter prepares:

- Publication identifier;
- display name;
- compact birth/death life information.

It performs no geometry calculation, placement, Theme
loading, HTML generation, or rendering.
"""

from familybook.layout.presentation.person_box_content import (
    PersonBoxContent,
)

from familybook.layout.publication.model import (
    Person,
)


class PersonBoxContentFormatter:
    """
    Prepare textual content for one Person Box.
    """

    def format(
        self,
        person: Person,
    ) -> PersonBoxContent:
        """
        Format one Publication Person.
        """

        publication_id = (
            person.publication_id
            or ""
        )

        display_name = (
            person.display_name
            or ""
        )

        birth_text = self._format_event(
            qualifier=person.birth_qualifier,
            year=person.birth_year,
            month=person.birth_month,
            day=person.birth_day,
        )

        death_text = self._format_event(
            qualifier=person.death_qualifier,
            year=person.death_year,
            month=person.death_month,
            day=person.death_day,
        )

        life_text = self._format_life(
            birth_text=birth_text,
            birth_calendar=person.birth_calendar,
            death_text=death_text,
            death_calendar=person.death_calendar,
        )

        return PersonBoxContent(
            publication_id=publication_id,
            display_name=display_name,
            life_text=life_text,
        )

    def _format_life(
        self,
        birth_text: str | None,
        birth_calendar: str | None,
        death_text: str | None,
        death_calendar: str | None,
    ) -> str | None:
        """
        Combine birth and death presentation.

        Examples:

            1900 — 1995
            1900 —
            — 1995

            1298 — 14-02-1337 هـ

        Where both dates are Hijri, the Hijri marker is
        shown once at the end of the complete life line.
        """

        if (
            birth_text is None
            and death_text is None
        ):

            return None

        birth_is_hijri = (
            birth_text is not None
            and birth_calendar == "HIJRI"
        )

        death_is_hijri = (
            death_text is not None
            and death_calendar == "HIJRI"
        )

        if (
            birth_text is not None
            and death_text is not None
        ):

            if (
                birth_is_hijri
                and death_is_hijri
            ):

                return (
                    f"{birth_text} — "
                    f"{death_text} هـ"
                )

            if birth_is_hijri:

                birth_text = (
                    f"{birth_text} هـ"
                )

            if death_is_hijri:

                death_text = (
                    f"{death_text} هـ"
                )

            return (
                f"{birth_text} — {death_text}"
            )

        if birth_text is not None:

            if birth_is_hijri:

                birth_text = (
                    f"{birth_text} هـ"
                )

            return (
                f"{birth_text} —"
            )

        if death_is_hijri:

            death_text = (
                f"{death_text} هـ"
            )

        return (
            f"— {death_text}"
        )

    def _format_event(
        self,
        qualifier: str | None,
        year: int | None,
        month: int | None,
        day: int | None,
    ) -> str | None:
        """
        Format one birth or death date.

        Precision is preserved:

            YYYY
            MM-YYYY
            DD-MM-YYYY

        Calendar markers are added by _format_life() so
        the Hijri marker can be correctly shared where
        both life dates are Hijri.

        EXACT does not require a visible qualifier.
        Other qualifiers are preserved rather than
        silently discarded.
        """

        if year is None:

            return None

        if (
            month is not None
            and day is not None
        ):

            date_text = (
                f"{day:02d}-"
                f"{month:02d}-"
                f"{year}"
            )

        elif month is not None:

            date_text = (
                f"{month:02d}-"
                f"{year}"
            )

        else:

            date_text = str(
                year
            )

        if (
            qualifier
            and qualifier != "EXACT"
        ):

            date_text = (
                f"{qualifier} {date_text}"
            )

        return date_text