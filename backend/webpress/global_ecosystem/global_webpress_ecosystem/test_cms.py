import tempfile
import unittest
from pathlib import Path
from .cms import ContentRepository
from .render import render_content

class CMSTest(unittest.TestCase):
    def test_publish(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = ContentRepository(Path(directory) / "content.db")
            item = repo.create("hello", "post", "Hello", "<script>")
            self.assertIsNone(repo.get_public("hello"))
            self.assertTrue(repo.publish(item))
            self.assertIn("&lt;script&gt;", render_content(repo.get_public("hello")))
    def test_invalid_kind(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = ContentRepository(Path(directory) / "content.db")
            with self.assertRaises(ValueError):
                repo.create("hello", "invalid", "Hello", "")
