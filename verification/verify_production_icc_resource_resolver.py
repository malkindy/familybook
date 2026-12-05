#!/usr/bin/env python3

"""
Production ICC Resource Resolver verification.
"""

import hashlib

from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from familybook.production.icc_resource_resolver import (
    ProductionIccResourceResolver,
)


def main():

    with TemporaryDirectory() as temp_directory:

        resource_directory = Path(
            temp_directory
        )

        icc_path = (
            resource_directory
            / "verification.icc"
        )

        icc_bytes = (
            b"Family Book controlled ICC verification data"
        )

        icc_path.write_bytes(
            icc_bytes
        )

        expected_checksum = hashlib.sha256(
            icc_bytes
        ).hexdigest()

        resolver = ProductionIccResourceResolver(
            resource_directory=resource_directory,
        )

        assert icc_path.exists()

        resolved_path = resolver.resolve(
            reference="verification.icc",
            expected_checksum=expected_checksum,
        )

        assert resolved_path == icc_path

        with pytest.raises(
            ValueError,
            match="checksum does not match",
        ):
            resolver.resolve(
                reference="verification.icc",
                expected_checksum="0" * 64,
            )

        with pytest.raises(
            FileNotFoundError,
            match="ICC resource not found",
        ):
            resolver.resolve(
                reference="missing.icc",
                expected_checksum=expected_checksum,
            )

        assert (
            hashlib.sha256(
                icc_path.read_bytes()
            ).hexdigest()
            == expected_checksum
        )

    print(
        "[PASS] Production ICC Resource Resolver"
    )


if __name__ == "__main__":

    main()