"""Filesystem-backed one-shot tokens for manual Acrobat uploads.

A token represents one operator submission, not report contents. State is
written before importing so a crash cannot silently replay a partial import.
"""
import fcntl
import json
import os
from contextlib import contextmanager
from pathlib import Path
from uuid import UUID


class DuplicatePreflightSubmission(ValueError):
    """This submission was already accepted; start a fresh upload to retry."""


@contextmanager
def claim_preflight_submission(project_directory: Path, token: str, artifact_id: int):
    """Atomically claim a one-shot token across workers and processes.

    Records remain on disk for reconciliation; no automated deletion occurs.
    """
    try:
        identifier = str(UUID(token))
        if identifier != token or UUID(token).version != 4:
            raise ValueError
    except (TypeError, ValueError, AttributeError) as exc:
        raise ValueError("Invalid Acrobat upload submission identifier") from exc

    directory = Path(project_directory) / "preflight_submissions"
    directory.mkdir(parents=True, exist_ok=True)
    record = directory / f"{identifier}.json"
    lock = directory / f"{identifier}.lock"
    with lock.open("a+b") as lock_file:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            if record.exists():
                raise DuplicatePreflightSubmission(
                    "This upload was already submitted. Refresh the page to start a new import."
                )
            # Exclusive creation; flush and sync before calling the importer.
            with record.open("x", encoding="utf-8") as output:
                json.dump({"status": "CLAIMED", "artifact_id": artifact_id}, output)
                output.flush()
                os.fsync(output.fileno())
            yield
        finally:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
