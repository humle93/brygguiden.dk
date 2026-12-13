import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_keyword_baseline import audit


class KeywordBaselineTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.snapshot = Path(temporary.name) / "center #1.db"
        with closing(sqlite3.connect(self.snapshot)) as db:
            db.executescript("""
                CREATE TABLE sites (id INTEGER PRIMARY KEY, domain TEXT UNIQUE);
                CREATE TABLE keywords (keyword TEXT, site_id INTEGER);
                CREATE TABLE keyword_history (keyword TEXT, site_id INTEGER, position INTEGER, checked_at TEXT);
                INSERT INTO sites VALUES (2, 'brygguiden.dk');
                INSERT INTO keywords VALUES ('kaffe', 2), ('filter', 2), ('filter', 0), ('anden', 3);
                INSERT INTO keyword_history VALUES
                    ('kaffe', 2, NULL, '2026-12-10T12:00:00'),
                    ('filter', NULL, 8, '2026-12-10T12:00:00'),
                    ('filter', 2, 8, ''),
                    ('anden', 3, 5, '2026-12-10T12:00:00');
            """)

    def test_scopes_both_tracking_and_history_and_counts_unranked_measurements(self):
        before = self.snapshot.read_bytes()
        self.assertEqual(audit(self.snapshot, ['kaffe', 'filter', 'anden']), (['anden'], ['filter']))
        self.assertEqual(self.snapshot.read_bytes(), before)

    def test_legacy_history_only_counts_for_explicit_project_main_site(self):
        self.assertEqual(audit(self.snapshot, ['filter'], 'brygguiden.dk'), ([], []))
        with self.assertRaises(ValueError):
            audit(self.snapshot, ['filter'], 'steamgears.eu')

    def test_refuses_a_snapshot_with_pending_wal(self):
        Path(str(self.snapshot) + "-wal").touch()
        with self.assertRaises(ValueError):
            audit(self.snapshot, ['kaffe'])
