from pathlib import Path

from familybook.db.operations import Operations
from familybook.db.contracts import (
    ListProductionProfilesRequest,
)

from familybook.db.persistence import Persistence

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
        ListProductionProfilesRequest()
    )

    print(
        "Profiles:",
        len(result.profiles),
    )

    for profile in result.profiles:

        print(
            profile.production_profile_id,
            profile.name,
            profile.printer_name,
        )

finally:

    operations.disconnect()