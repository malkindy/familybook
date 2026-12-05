from pathlib import Path

from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.db.contracts import (
    SetPublicationContentRequest,
    GetPublicationContentRequest,
)


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent
)

DATABASE = (
    PROJECT_ROOT
    / "projects"
    / "demo.fbk"
)


persistence = Persistence()

operations = Operations(
    persistence
)

operations.connect(
    DATABASE
)

try:

    save_result = operations.execute(
        SetPublicationContentRequest(
            publication_id=1,
            content_type="TITLE",
            content_text="Al Kindi Family Book",
        )
    )

    print(
        "Saved Content ID:",
        save_result.publication_content_id,
    )

    read_result = operations.execute(
        GetPublicationContentRequest(
            publication_id=1,
        )
    )

    for item in read_result.contents:

        print(
            item.content_type,
            item.content_text,
        )

finally:

    operations.disconnect()