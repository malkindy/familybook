from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import sqlite3

from familybook.db.persistence import Persistence
from familybook.db.operations import Operations
from familybook.production.artifact_registration_service import ProductionArtifactRegistrationService


def main():
    with TemporaryDirectory(prefix='familybook-m02-') as temporary:
        project = Path(temporary)
        database = project / 'verification.fbk'
        with sqlite3.connect(database) as connection:
            connection.executescript('''
                PRAGMA foreign_keys = ON;
                CREATE TABLE publication (publication_id INTEGER PRIMARY KEY);
                INSERT INTO publication (publication_id) VALUES (1);
                CREATE TABLE production_artifact (
                    production_artifact_id INTEGER PRIMARY KEY,
                    publication_id INTEGER NOT NULL,
                    artifact_type TEXT NOT NULL CHECK (artifact_type = 'PDF'),
                    artifact_purpose TEXT NOT NULL CHECK (artifact_purpose IN ('PREVIEW', 'DEVELOPMENT', 'FINAL')),
                    file_reference TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    checksum TEXT NOT NULL CHECK (length(checksum) = 64 AND checksum NOT GLOB '*[^0-9a-fA-F]*'),
                    file_size_bytes INTEGER NOT NULL CHECK (file_size_bytes > 0),
                    generated_at TEXT NOT NULL,
                    renderer_name TEXT NOT NULL,
                    renderer_version TEXT NOT NULL,
                    generation_state_version INTEGER NOT NULL CHECK (generation_state_version >= 1),
                    generation_state TEXT NOT NULL,
                    FOREIGN KEY (publication_id) REFERENCES publication(publication_id) ON DELETE RESTRICT
                );
            ''')
        pdf = project / 'source.pdf'
        original = b'%PDF-1.4\n% Family Book M02 verification fixture\n%%EOF\n'
        pdf.write_bytes(original)
        persistence = Persistence()
        operations = Operations(persistence)
        operations.connect(database)
        persistence._connection.execute('PRAGMA foreign_keys = ON')
        service = ProductionArtifactRegistrationService(operations, project)
        parameters = dict(publication_id=1, source_pdf=pdf, artifact_purpose='DEVELOPMENT',
                          renderer_name='M02 Test Renderer', renderer_version='1.0',
                          generation_state_version=1, generation_state=json.dumps({'test': True}))
        try:
            first = service.register_pdf(**parameters)
            assert first.success and isinstance(first.production_artifact_id, int)
            print('[PASS] Successful registration returns artifact ID')
            with sqlite3.connect(database) as connection:
                row = connection.execute('SELECT file_reference, filename, checksum, file_size_bytes, generation_state, renderer_name FROM production_artifact WHERE production_artifact_id = ?', (first.production_artifact_id,)).fetchone()
            assert row is not None
            retained = project / row[0]
            assert retained.is_file() and retained.read_bytes() == original
            assert row[1] == retained.name and row[2] == hashlib.sha256(original).hexdigest()
            assert row[3] == len(original) and json.loads(row[4]) == {'test': True}
            assert row[5] == 'M02 Test Renderer'
            print('[PASS] Retained PDF, SHA-256, size and generation metadata')
            second = service.register_pdf(**parameters)
            assert second.success and second.production_artifact_id != first.production_artifact_id
            with sqlite3.connect(database) as connection:
                count = connection.execute('SELECT COUNT(*) FROM production_artifact').fetchone()[0]
            assert count == 2
            print('[PASS] Repeated generation creates a distinct record')
            try:
                service.register_pdf(**{**parameters, 'publication_id': 9999})
            except sqlite3.IntegrityError:
                pass
            else:
                raise AssertionError('Expected foreign-key failure')
            with sqlite3.connect(database) as connection:
                count = connection.execute('SELECT COUNT(*) FROM production_artifact').fetchone()[0]
            assert count == 2
            assert len(list((project / 'production' / 'artifacts').glob('*.pdf'))) == 3
            print('[PASS] Database failure rolls back and retains PDF for recovery')
            try:
                service.register_pdf(**{**parameters, 'generation_state': 'not-json'})
            except ValueError:
                pass
            else:
                raise AssertionError('Expected input validation failure')
            assert len(list((project / 'production' / 'artifacts').glob('*.pdf'))) == 3
            print('[PASS] Invalid metadata rejected before file retention')
        finally:
            operations.disconnect()
    print('M02-05 registration verification: PASS')


if __name__ == '__main__':
    main()
