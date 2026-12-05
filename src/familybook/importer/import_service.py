"""
Family Book Import Subsystem

Import Service
"""

from datetime import datetime
from pathlib import Path

from familybook.db.contracts import (
    RegisterImportRequest,
    RegisterPersonRequest,
    RegisterFamilyRequest,
    RegisterFamilyChildRequest,
)

from familybook.db.operations import (
    Operations,
)

from .importer import (
    Importer,
)


class ImportService:
    """
    Coordinates the import of a GEDCOM file into
    the currently open Family Book project.
    """

    def __init__(
        self,
        operations: Operations,
        progress_callback=None,
    ) -> None:
        """
        Initialize the Import Service.
        """

        self._operations = operations
        self._progress_callback = progress_callback
        self._importer = Importer()

        self._next_person_publication_number = 1
        self._next_family_publication_number = 1
        self._persons_imported = 0

        self._families_imported = 0

        self._family_children_imported = 0

    def _report_progress(
        self,
        message: str,
    ) -> None:
        """
        Report import progress if a callback is available.
        """

        if self._progress_callback is not None:
            self._progress_callback(message)

    def import_gedcom(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Import a GEDCOM file.
        """

        #
        # Publication-facing identifiers are
        # derived for each import.
        #
        self._next_person_publication_number = 1
        self._next_family_publication_number = 1
        self._report_progress("Registering import")
        self.register_import(
            gedcom_file,
        )

        #
        # Future milestones.
        #
        # FB-4000-M02
        #
        self._report_progress("Importing persons")
        self.import_persons(
            gedcom_file,
        )
        #
        # FB-4000-M03
        #
        self._report_progress("Importing families")
        self.import_families(
             gedcom_file,
        )
        #
        # FB-4000-M04
        #
        self._report_progress("Importing family-children")
        self.import_family_children(
             gedcom_file,
        )
        self._report_progress(
            (      
                "Import completed successfully\n"
                f"Persons: {self._persons_imported}\n"
                f"Families: {self._families_imported}\n"
                f"Family-Child Relations: "
                f"{self._family_children_imported}"
            )
        )
         
    def register_import(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Register the current import.
        """
        self._register_import(
            gedcom_file
        )
        
    def _register_import(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Register the GEDCOM import.
        """

        with self._importer.open_source(
            gedcom_file
        ) as parser:

            information = (
                self._importer.read_import_information(
                    parser,
                    gedcom_file,
                )
            )

        request = RegisterImportRequest(

            original_filename=information.original_filename,

            source_hash=information.source_hash,

            gedcom_version=information.gedcom_version,

            character_encoding=information.character_encoding,

            source_application=information.source_application,

            imported_at=datetime.now(),

            person_count=information.person_count,

            family_count=information.family_count,

            family_child_count=(
                information.family_child_count
            ),
        )

        self._operations.execute(
            request
        )

    def import_persons(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Import all persons.
        """

        self._import_persons(
            gedcom_file,
        )
    
    def _import_persons(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Import all persons from the GEDCOM file.

        FB-4000-M02
        """

        with self._importer.open_source(
            gedcom_file
        ) as parser:

            persons = self._importer.read_persons(
            parser,
        )

        self._persons_imported = len(
            persons
        )

        for person in persons:

            self._import_person(
                person,
            )
            
    def _import_person(
        self,
        person,
    ) -> None:
        """
        Import a single GEDCOM person.

        FB-4000-M02-03 and later milestones
        will progressively implement this
        method.
        """

        imported = self._importer.get_person_data(
            person,
        )

        request = RegisterPersonRequest(

            gedcom_id=imported.gedcom_id,

            sex=imported.sex,

            given_name=imported.given_name,
            surname=imported.surname,
            name_original=imported.name_original,

            birth_date_qualifier=imported.birth_date_qualifier,
            birth_calendar=imported.birth_calendar,
            birth_year=imported.birth_year,
            birth_month=imported.birth_month,
            birth_day=imported.birth_day,
            birth_end_calendar=imported.birth_end_calendar,
            birth_end_year=imported.birth_end_year,
            birth_end_month=imported.birth_end_month,
            birth_end_day=imported.birth_end_day,
            birth_date_original=imported.birth_date_original,

            death_date_qualifier=imported.death_date_qualifier,
            death_calendar=imported.death_calendar,
            death_year=imported.death_year,
            death_month=imported.death_month,
            death_day=imported.death_day,
            death_end_calendar=imported.death_end_calendar,
            death_end_year=imported.death_end_year,
            death_end_month=imported.death_end_month,
            death_end_day=imported.death_end_day,
            death_date_original=imported.death_date_original,

            publication_id=self._next_person_publication_id(),
        )

        self._operations.execute(
            request,
        )

    def _import_family(
        self,
        family,
    ) -> None:
        """
        Import a single GEDCOM family.

        FB-4000-M03
        """

        imported = self._importer.get_family_data(
            family,
        )

        spouse_1_id = None

        if imported.spouse_1_gedcom_id is not None:

            spouse_1_id = (
                self._operations.person_id_for_gedcom(
                    imported.spouse_1_gedcom_id,
                )
            )

        spouse_2_id = None

        if imported.spouse_2_gedcom_id is not None:

            spouse_2_id = (
                self._operations.person_id_for_gedcom(
                    imported.spouse_2_gedcom_id,
                )
            )

        request = RegisterFamilyRequest(

            gedcom_id=imported.gedcom_id,

            spouse_1_id=spouse_1_id,

            spouse_2_id=spouse_2_id,

            publication_id=(
                self._next_family_publication_id()
            ),
        )

        self._operations.execute(
            request,
        )


    def _next_person_publication_id(
        self,
    ) -> str:
        """
        Return the next publication-facing
        identifier.
        """

        publication_id = (
            f"P-{self._next_person_publication_number:06d}"
        )

        self._next_person_publication_number += 1

        return publication_id

    def _next_family_publication_id(
        self,
    ) -> str:
        """
        Return the next family publication-facing
        identifier.
        """

        publication_id = (
            f"F-{self._next_family_publication_number:06d}"
        )

        self._next_family_publication_number += 1

        return publication_id

    def import_families(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Import all families.
        """

        self._import_families(
            gedcom_file,
        )
    
    def _import_families(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Import all families from the GEDCOM file.

        FB-4000-M03.
        """
        self._families_imported = 0
        
        with self._importer.open_source(
            gedcom_file
        ) as parser:

            for family in self._importer.read_families(
                parser,
            ):
                self._families_imported += 1
                self._import_family(
                    family,
                )
       
    def import_family_children(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Import all family-child relationships.
        """

        self._import_family_children(
            gedcom_file,
        )
    
    def _import_family_children(
        self,
        gedcom_file: Path,
    ) -> None:
        """
        Import family-child relationships.

        FB-4000-M04.
        """
        self._family_children_imported = 0
        with self._importer.open_source(
            gedcom_file,
        ) as parser:

            for family in self._importer.read_families(
                parser,
            ):

                family_id = (
                    self._operations.family_id_for_gedcom(
                        family.xref_id,
                    )
                )

                if family_id is None:

                    print(
                        f"WARNING: Family {family.xref_id} "
                        "was not found in the database. "
                        "Skipping family."
                    )

                    continue

                imported_children = (
                    self._importer.get_family_child_data(
                        family,
                    )
                )

                for imported in imported_children:

                    child_person_id = (
                        self._operations.person_id_for_gedcom(
                            imported.gedcom_child_id,
                        )
                    )

                    if child_person_id is None:

                        print(
                            f"WARNING: Family {family.xref_id} "
                            f"(Publication {family_id}) "
                            f"references missing child "
                            f"{imported.gedcom_child_id}. "
                            f"Relationship skipped."
                        )

                        continue

                    request = RegisterFamilyChildRequest(
                        family_id=family_id,
                        child_person_id=child_person_id,
                        child_order=imported.child_order,
                    )

                    self._operations.execute(
                        request,
                    )
                    self._family_children_imported += 1
