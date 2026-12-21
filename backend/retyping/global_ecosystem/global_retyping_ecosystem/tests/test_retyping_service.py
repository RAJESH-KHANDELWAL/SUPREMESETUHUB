import tempfile
import unittest
from pathlib import Path

from backend.retyping.global_ecosystem.global_retyping_ecosystem.service import (
    RetypingError,
    RetypingStore,
)


def fake_extractor(**request):
    return {
        "text": "Extracted words",
        "confidence": 0.82,
        "segments": [{"page": 1, "text": "Extracted words", "confidence": 0.82}],
    }


class RetypingServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = RetypingStore(Path(self.temp.name) / "retyping.sqlite3", fake_extractor)

    def tearDown(self):
        self.temp.cleanup()

    def test_image_extraction_preserves_page_and_confidence(self):
        job = self.store.create_job("user-a", "image", "asset://img-1")
        revision = self.store.extract("user-a", job["job_id"])
        self.assertEqual(revision["extracted_text"], "Extracted words")
        self.assertEqual(revision["segments"][0]["page"], 1)
        self.assertEqual(revision["review_status"], "needs_review")

    def test_manual_text_is_saved_as_revision(self):
        job = self.store.create_job("user-a", "manual", "manual-entry")
        revision = self.store.save_manual_text("user-a", job["job_id"], "Typed content")
        self.assertEqual(revision["revision"], 1)
        self.assertEqual(revision["extracted_text"], "Typed content")

    def test_manual_entry_rejected_for_ocr_job(self):
        job = self.store.create_job("user-a", "pdf", "asset://pdf-1")
        with self.assertRaises(RetypingError):
            self.store.save_manual_text("user-a", job["job_id"], "wrong route")

    def test_missing_extractor_fails_closed(self):
        store = RetypingStore(Path(self.temp.name) / "no-provider.sqlite3")
        job = store.create_job("user-a", "audio", "asset://audio-1")
        with self.assertRaisesRegex(RetypingError, "no OCR/transcription provider"):
            store.extract("user-a", job["job_id"])

    def test_owner_isolation(self):
        job = self.store.create_job("user-a", "manual", "manual-entry")
        self.store.save_manual_text("user-a", job["job_id"], "Private")
        with self.assertRaises(RetypingError):
            self.store.get_job("user-b", job["job_id"])

    def test_invalid_segment_confidence_rejected(self):
        job = self.store.create_job("user-a", "manual", "manual-entry")
        with self.assertRaises(RetypingError):
            self.store.save_manual_text(
                "user-a", job["job_id"], "Text",
                segments=[{"text": "Text", "confidence": 1.5}],
            )


if __name__ == "__main__":
    unittest.main()
