"""
Family Book Import Subsystem

Importer
"""

from hashlib import sha256
from pathlib import Path

from ged4py.date import DateValueTypes
from ged4py.parser import GedcomReader

from .import_information import ImportInformation
from .imported_family import ImportedFamily
from .imported_family_child import ImportedFamilyChild
from .imported_person import ImportedPerson

class Importer:
    """
    Family Book Importer.
    """

    def open_source(
        self,
        source: Path,
    ) -> GedcomReader:
        """
        Open a GEDCOM source.
        """

        return GedcomReader(str(source))

    def read_import_information(
        self,
        parser: GedcomReader,
        source: Path,
    ) -> ImportInformation:
        """
        Read import information from a GEDCOM file.
        """

        header = parser.header

        file_record = header.sub_tag("FILE")
        char_record = header.sub_tag("CHAR")
        gedc_record = header.sub_tag("GEDC")
        sour_record = header.sub_tag("SOUR")

        gedcom_version = None

        if gedc_record is not None:

            version = gedc_record.sub_tag("VERS")

            if version is not None:
                gedcom_version = version.value

        persons = list(parser.records0("INDI"))
        families = list(parser.records0("FAM"))

        family_child_count = 0

        for family in families:

            for record in family.sub_records:

                if record.tag == "CHIL":
                    family_child_count += 1

        digest = sha256()

        with source.open("rb") as fp:

            while True:

                chunk = fp.read(8192)

                if not chunk:
                    break

                digest.update(chunk)

        return ImportInformation(
            original_filename=file_record.value if file_record else source.name,
            source_hash=digest.hexdigest(),
            gedcom_version=gedcom_version,
            character_encoding=char_record.value if char_record else None,
            source_application=sour_record.value if sour_record else None,
            person_count=len(persons),
            family_count=len(families),
            family_child_count=family_child_count,
        )

    def read_persons(
        self,
        parser: GedcomReader,
    ) -> list:
        """
        Read every GEDCOM individual record.
        """

        return list(parser.records0("INDI"))

    def read_families(
        self,
        parser: GedcomReader,
    ) -> list:
        """
        Read every GEDCOM family record.
        """

        return list(parser.records0("FAM"))

    def get_person_data(
        self,
        person,
    ) -> ImportedPerson:
        """
        Return the imported representation of a GEDCOM person.
        """

        imported = ImportedPerson(
            gedcom_id=person.xref_id,
            name_original=person.name.format(),
            sex=person.sex,
        )

        self._extract_name(person, imported)
        self._extract_birth(person, imported)
        self._extract_death(person, imported)

        return imported

    def get_family_data(
        self,
        family,
    ) -> ImportedFamily:
        """
        Return the imported representation of a GEDCOM family.
        """

        husband = family.sub_tag("HUSB")
        wife = family.sub_tag("WIFE")

        return ImportedFamily(
            gedcom_id=family.xref_id,
            spouse_1_gedcom_id=(
                husband.xref_id
                if husband is not None
                else None
            ),
            spouse_2_gedcom_id=(
                wife.xref_id
                if wife is not None
                else None
            ),
        )

    def get_family_child_data(
        self,
        family,
    ) -> list[ImportedFamilyChild]:
        """
        Return the imported representation of all GEDCOM
        family-child relationships.
        """

        children: list[ImportedFamilyChild] = []

        child_pointers = [
            record
            for record in family.sub_records
            if record.tag == "CHIL"
        ]

        for child_order, pointer in enumerate(
            child_pointers,
            start=1,
        ):
            children.append(
                ImportedFamilyChild(
                    gedcom_family_id=family.xref_id,
                    gedcom_child_id=pointer.value,
                    child_order=child_order,
                )
            )

        return children
    
    def _extract_name(
        self,
        person,
        imported: ImportedPerson,
    ) -> None:

        name = person.name

        if name is None:
            return

        imported.given_name = name.given or None
        imported.surname = name.surname or None

    def _extract_birth(
        self,
        person,
        imported: ImportedPerson,
    ) -> None:

        birth = person.sub_tag("BIRT")

        if birth is None:
            return

        date = birth.sub_tag("DATE")

        if date is None:
            return

        value = date.value

        imported.birth_date_qualifier = self._map_date_qualifier(
            value.kind,
        )

        if hasattr(value, "date"):

            imported.birth_calendar = value.date.calendar.name
            imported.birth_year = value.date.year
            imported.birth_month = value.date.month_num
            imported.birth_day = value.date.day
            imported.birth_date_original = value.date.original

            return

        if hasattr(value, "date1") and hasattr(value, "date2"):

            imported.birth_calendar = value.date1.calendar.name
            imported.birth_year = value.date1.year
            imported.birth_month = value.date1.month_num
            imported.birth_day = value.date1.day

            imported.birth_end_calendar = value.date2.calendar.name
            imported.birth_end_year = value.date2.year
            imported.birth_end_month = value.date2.month_num
            imported.birth_end_day = value.date2.day

            imported.birth_date_original = (
                value.date1.original
                + " - "
                + value.date2.original
            )

    def _extract_death(
        self,
        person,
        imported: ImportedPerson,
    ) -> None:

        death = person.sub_tag("DEAT")

        if death is None:
            return

        date = death.sub_tag("DATE")

        if date is None:
            return

        value = date.value

        imported.death_date_qualifier = self._map_date_qualifier(
            value.kind,
        )

        if hasattr(value, "date"):

            imported.death_calendar = value.date.calendar.name
            imported.death_year = value.date.year
            imported.death_month = value.date.month_num
            imported.death_day = value.date.day
            imported.death_date_original = value.date.original

            return

        if hasattr(value, "date1") and hasattr(value, "date2"):

            imported.death_calendar = value.date1.calendar.name
            imported.death_year = value.date1.year
            imported.death_month = value.date1.month_num
            imported.death_day = value.date1.day

            imported.death_end_calendar = value.date2.calendar.name
            imported.death_end_year = value.date2.year
            imported.death_end_month = value.date2.month_num
            imported.death_end_day = value.date2.day

            imported.death_date_original = (
                value.date1.original
                + " - "
                + value.date2.original
            )

    def _map_date_qualifier(
        self,
        kind,
    ) -> str | None:

        match kind:

            case DateValueTypes.SIMPLE:
                return "EXACT"

            case DateValueTypes.ABOUT:
                return "ABT"

            case DateValueTypes.BEFORE:
                return "BEF"

            case DateValueTypes.AFTER:
                return "AFT"

            case DateValueTypes.RANGE:
                return "BET"

            case _:
                return None