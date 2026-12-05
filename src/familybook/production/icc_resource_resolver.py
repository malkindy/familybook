"""
Controlled Production ICC resource resolution.
"""

import hashlib

from pathlib import Path


class ProductionIccResourceResolver:
    """
    Resolve and verify controlled ICC resources.
    """

    def __init__(
        self,
        resource_directory: Path,
    ) -> None:

        self._resource_directory = (
            resource_directory
        )

    def resolve(
        self,
        reference: str,
        expected_checksum: str,
    ) -> Path:

        icc_path = (
            self._resource_directory
            / reference
        )

        if not icc_path.is_file():
            raise FileNotFoundError(
                f"ICC resource not found: {reference}"
            )

        actual_checksum = hashlib.sha256(
            icc_path.read_bytes()
        ).hexdigest()

        if (
            actual_checksum.lower()
            != expected_checksum.strip().lower()
        ):
            raise ValueError(
                "ICC resource checksum does not match "
                "the Production Profile requirement."
            )

        return icc_path