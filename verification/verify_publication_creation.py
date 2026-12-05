from pathlib import Path

from familybook.db.operations import Operations
from familybook.db.persistence import Persistence
from familybook.db.contracts import (
    CreatePublicationRequest,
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

    result = operations.execute(
        CreatePublicationRequest(
            production_profile_id=1,
        )
    )

    print(
        "Success:",
        result.success,
    )

    print(
        "Publication ID:",
        result.publication_id,
    )

finally:

    operations.disconnect()