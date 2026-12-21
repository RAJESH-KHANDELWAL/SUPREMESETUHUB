import tempfile
import unittest
from pathlib import Path

from backend.translator.global_ecosystem.global_translator_ecosystem.service import (
    TranslationError,
    TranslationStore,
)


def fake_provider(**request):
    return {
        "translated_text": f"[{request['target_language']}] {request['text']}",
        "source_language": request["source_language"] or "en",
        "provider": "test-adapter",
    }


class TranslatorServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = TranslationStore(Path(self.temp.name) / "translations.sqlite3", fake_provider)

    def tearDown(self):
        self.temp.cleanup()

    def test_translation_is_saved_and_retrievable(self):
        item = self.store.translate_text("user-a", "Hello", "hi", source_language="en")
        self.assertEqual(item["translated_text"], "[hi] Hello")
        self.assertEqual(item["revision"], 1)
        self.assertEqual(item["provider_name"], "test-adapter")

    def test_same_id_creates_immutable_revisions(self):
        first = self.store.translate_text("user-a", "Hello", "hi", translation_id="t-1")
        second = self.store.translate_text("user-a", "Goodbye", "hi", translation_id="t-1")
        self.assertEqual((first["revision"], second["revision"]), (1, 2))
        self.assertEqual(self.store.get_revision("user-a", "t-1", 1)["source_text"], "Hello")

    def test_owner_isolation(self):
        item = self.store.translate_text("user-a", "Hello", "hi", translation_id="private")
        with self.assertRaises(TranslationError):
            self.store.get_revision("user-b", "private", item["revision"])

    def test_missing_provider_fails_closed(self):
        store = TranslationStore(Path(self.temp.name) / "no-provider.sqlite3")
        with self.assertRaisesRegex(TranslationError, "no translation provider"):
            store.translate_text("user-a", "Hello", "hi")

    def test_invalid_mode_rejected(self):
        with self.assertRaises(TranslationError):
            self.store.translate_text("user-a", "Hello", "hi", mode="magic")


if __name__ == "__main__":
    unittest.main()
