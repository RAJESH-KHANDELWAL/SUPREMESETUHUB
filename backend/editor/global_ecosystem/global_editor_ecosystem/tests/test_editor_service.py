import tempfile
import unittest
from pathlib import Path

from backend.editor.global_ecosystem.global_editor_ecosystem.service import EditorError, EditorStore


class EditorStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = EditorStore(Path(self.temp.name) / "editor.db")
        self.project = self.store.create_project("user-1", "Demo")

    def tearDown(self):
        self.temp.cleanup()

    def test_revision_round_trip_and_restore(self):
        first = self.store.save_revision(self.project["project_id"], "user-1", {"text": "hello"})
        second = self.store.save_revision(self.project["project_id"], "user-1", {"text": "world"})
        restored = self.store.restore_revision(self.project["project_id"], "user-1", first["revision"])
        self.assertEqual(first["snapshot"], {"text": "hello"})
        self.assertEqual(second["revision"], 2)
        self.assertEqual(restored["revision"], 3)
        self.assertEqual(restored["snapshot"], {"text": "hello"})

    def test_owner_scope_is_enforced(self):
        with self.assertRaises(EditorError):
            self.store.get_project(self.project["project_id"], "another-user")

    def test_empty_title_is_rejected(self):
        with self.assertRaises(EditorError):
            self.store.create_project("user-1", "  ")


if __name__ == "__main__":
    unittest.main()
