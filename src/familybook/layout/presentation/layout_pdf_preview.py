"""
Family Book Layout Subsystem

Layout PDF Preview.

Produces the transient PDF artifact used to review
the completed Layout presentation.

This component is preview-only and does not represent
the final Family Book publication renderer.
"""
import subprocess

from familybook.db.project import (
    APPLICATION_ROOT,
)

from familybook.layout.presentation.html_publication import (
    HtmlPublication,
)

class LayoutPdfPreview:

    def generate(
        self,
        rendered: HtmlPublication,
    ):
        """
        Generate the current transient Layout PDF preview.
        """

        preview_directory = (
            APPLICATION_ROOT
            / "temp"
            / "layout-preview"
        )

        preview_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        html_file = (
            preview_directory
            / "preview.html"
        )

        pdf_file = (
            preview_directory
            / "preview.pdf"
        )

        html_file.write_text(
            rendered.html,
            encoding="utf-8",
        )

        if pdf_file.exists():

            pdf_file.unlink()

        try:

            subprocess.run(
                [
                    "prince",
                    str(html_file),
                    "-o",
                    str(pdf_file),
                ],
                check=True,
            )

        finally:

            if html_file.exists():

                html_file.unlink()

        return pdf_file

    def exists(
        self,
    ) -> bool:
        """
        Return whether the current preview PDF exists.
        """

        return self.file().exists()

    def file(
        self,
    ):
        """
        Return the current preview PDF path.
        """

        return (
            APPLICATION_ROOT
            / "temp"
            / "layout-preview"
            / "preview.pdf"
        )