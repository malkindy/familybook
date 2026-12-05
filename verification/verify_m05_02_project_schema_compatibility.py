#!/usr/bin/env python3
"""Verify fresh and legacy project compatibility for M05 finding table."""
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from familybook.db.project_schema import (
    install_project_schema, verify_project_schema,
    upgrade_preflight_finding_schema,
)


def main():
    current = sqlite3.connect(":memory:")
    current.execute("PRAGMA foreign_keys = ON")
    install_project_schema(current)
    verify_project_schema(current)
    assert upgrade_preflight_finding_schema(current) is False

    legacy = sqlite3.connect(":memory:")
    legacy.execute("PRAGMA foreign_keys = ON")
    schema = (ROOT / "resources/database/schema.sql").read_text(encoding="utf-8")
    marker = "CREATE TABLE production_preflight_finding ("
    start = schema.index(marker)
    end = schema.index(";", start) + 1
    legacy.executescript(schema[:start] + schema[end:])
    legacy.execute("CREATE TABLE IF NOT EXISTS __migration_probe (x INTEGER)")
    legacy.execute("DROP TABLE __migration_probe")
    assert upgrade_preflight_finding_schema(legacy) is True
    verify_project_schema(legacy)
    assert upgrade_preflight_finding_schema(legacy) is False
    assert legacy.execute("PRAGMA foreign_key_check").fetchall() == []
    print("[PASS] Fresh schema, legacy upgrade, idempotency and foreign keys")


if __name__ == "__main__":
    main()
