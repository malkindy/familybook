#!/usr/bin/env python3
"""Verify provider-neutral external preflight finding schema in isolation."""

from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "resources/database/schema.sql"


def main():
    connection = sqlite3.connect(":memory:")
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(SCHEMA.read_text(encoding="utf-8"))
    columns = {row[1] for row in connection.execute(
        "PRAGMA table_info(production_preflight_finding)"
    )}
    expected = {
        "production_preflight_finding_id", "production_preflight_run_id",
        "finding_order", "severity", "original_message", "affected_pages",
    }
    assert columns == expected, (columns, expected)
    assert not any("acrobat" in name.lower() for name in columns)
    assert connection.execute("PRAGMA foreign_keys").fetchone()[0] == 1
    foreign_keys = connection.execute(
        "PRAGMA foreign_key_list(production_preflight_finding)"
    ).fetchall()
    assert any(row[2] == "production_preflight_run" for row in foreign_keys)
    print("[PASS] Provider-neutral external preflight finding schema")


if __name__ == "__main__":
    main()
