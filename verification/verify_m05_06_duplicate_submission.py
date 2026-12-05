#!/usr/bin/env python3
"""FB-M05-06: one-shot manual upload tokens and independent re-imports."""
import multiprocessing
import sys
import tempfile
from pathlib import Path
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from familybook.production.manual_preflight_submission import (
    claim_preflight_submission, DuplicatePreflightSubmission,
)


def submit(root, token, results):
    try:
        with claim_preflight_submission(root, token, 2):
            results.put("ACCEPTED")
    except DuplicatePreflightSubmission:
        results.put("DUPLICATE")


def main():
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        token = str(uuid4())
        with multiprocessing.Manager() as manager:
            results = manager.Queue()
            workers = [multiprocessing.Process(target=submit, args=(root, token, results)) for _ in range(4)]
            for worker in workers: worker.start()
            for worker in workers:
                worker.join(timeout=10)
                assert worker.exitcode == 0
            outcomes = [results.get(timeout=5) for _ in workers]
            assert outcomes.count("ACCEPTED") == 1, outcomes
            assert outcomes.count("DUPLICATE") == 3, outcomes
        # Intentional re-import: new token, same artifact, allowed.
        with claim_preflight_submission(root, str(uuid4()), 2):
            pass
        # A crash or failure does not release the original token.
        failed = str(uuid4())
        try:
            with claim_preflight_submission(root, failed, 2):
                raise RuntimeError("simulated interruption")
        except RuntimeError:
            pass
        try:
            with claim_preflight_submission(root, failed, 2):
                pass
        except DuplicatePreflightSubmission:
            pass
        else:
            raise AssertionError("Interrupted upload token was replayed")
        assert len(list((root / "preflight_submissions").glob("*.json"))) == 3
    print("[PASS] FB-M05-06 one-shot tokens, concurrency, re-import, interruption")


if __name__ == "__main__":
    main()
