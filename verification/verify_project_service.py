from familybook.application.project.project_service import ProjectService

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def main():

    database = PROJECT_ROOT / "projects" / "web-proof.fbk"
    if database.exists():
        database.unlink()
    
    service = ProjectService()

    service.create_project(
        "web-proof"
    )

    service.import_gedcom(
    PROJECT_ROOT / "projects" / "example.ged"
)


if __name__ == "__main__":
    main()