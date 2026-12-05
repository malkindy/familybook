"""UX-02A atomic publication content verification (isolated temporary SQLite DB)."""
import sqlite3
import tempfile
from pathlib import Path

from familybook.db.contracts import SetPublicationContentsRequest, GetPublicationContentRequest
from familybook.db.operations import Operations
from familybook.db.persistence import Persistence


def main():
    with tempfile.TemporaryDirectory() as directory:
        db = Path(directory) / "test.fbk"
        connection = sqlite3.connect(db)
        connection.executescript("""
            CREATE TABLE publication (publication_id INTEGER PRIMARY KEY);
            CREATE TABLE publication_content (
                publication_content_id INTEGER PRIMARY KEY,
                publication_id INTEGER NOT NULL REFERENCES publication(publication_id),
                content_type TEXT NOT NULL,
                content_text TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(publication_id, content_type)
            );
            INSERT INTO publication(publication_id) VALUES (1), (2);
        """)
        connection.close()
        persistence = Persistence()
        operations = Operations(persistence)
        operations.connect(db)
        try:
            result = operations.execute(SetPublicationContentsRequest(1, {
                "TITLE": "Original", "SUBTITLE": "First subtitle",
            }))
            assert result.success
            result = operations.execute(SetPublicationContentsRequest(1, {
                "TITLE": "Updated", "SUBTITLE": "Second subtitle",
            }))
            assert result.success
            records = operations.execute(GetPublicationContentRequest(1)).contents
            assert {r.content_type: r.content_text for r in records} == {
                "TITLE": "Updated", "SUBTITLE": "Second subtitle",
            }
            print("[PASS] Batch insert and update")

            persistence._connection.execute("""
                CREATE TRIGGER fail_subtitle BEFORE UPDATE ON publication_content
                WHEN NEW.content_type = 'SUBTITLE'
                BEGIN SELECT RAISE(ABORT, 'Injected failure'); END
            """)
            persistence._connection.commit()
            try:
                operations.execute(SetPublicationContentsRequest(1, {
                    "TITLE": "Should roll back", "SUBTITLE": "Should roll back",
                }))
                raise AssertionError("Expected injected failure")
            except sqlite3.IntegrityError:
                pass
            records = operations.execute(GetPublicationContentRequest(1)).contents
            assert {r.content_type: r.content_text for r in records} == {
                "TITLE": "Updated", "SUBTITLE": "Second subtitle",
            }
            print("[PASS] Failed batch rolls back every change")
            for invalid in ({"INVALID": "text"}, {"TITLE": None}, {}):
                try:
                    SetPublicationContentsRequest(1, invalid)
                    raise AssertionError("Invalid content accepted")
                except ValueError:
                    pass
            print("[PASS] Invalid batch rejected before writes")
            assert operations.execute(GetPublicationContentRequest(2)).contents == ()
            print("[PASS] Other publications unaffected")
        finally:
            operations.disconnect()
    print("UX-02A atomic publication content verification: PASS")


if __name__ == "__main__":
    main()
