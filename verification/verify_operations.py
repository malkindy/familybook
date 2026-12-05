#!/usr/bin/env python3

"""
Family Book Operations Verification
"""

from pathlib import Path

from familybook.db.operations import Operations
from familybook.db.persistence import Persistence


def main():

    print()
    print("--------------------------------")
    print("Operations Component Verification")
    print("--------------------------------")

    persistence = Persistence()

    operations = Operations(
        persistence
    )

    print("Verifying shared persistence...")

    assert operations._persistence is persistence

    print("✓ Shared persistence verified.")

    print("Verifying lifecycle methods...")

    assert hasattr(
        operations,
        "connect",
    )

    assert hasattr(
        operations,
        "disconnect",
    )

    assert hasattr(
        operations,
        "install_schema",
    )

    assert hasattr(
        operations,
        "verify_schema",
    )

    print("✓ Lifecycle methods available.")

    print()

    print("Operations verification completed successfully.")


if __name__ == "__main__":
    main()