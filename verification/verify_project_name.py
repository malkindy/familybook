from familybook.db.exceptions import (
    InvalidProjectNameError,
)

from familybook.db.project_name import (
    validate_project_name,
)

print("--------------------------------")
print("Project Name Verification")
print("--------------------------------")

project_names = [

    "smith-family",
    "demo-family",
    "family-2026",

    "My Family",
    "2026-family",
    "family-",
    "family--tree",
    "my_family",
    "con",
]

for project_name in project_names:

    try:

        validate_project_name(project_name)

        print(f"✓ {project_name}")

    except InvalidProjectNameError:

        print(f"✗ {project_name}")