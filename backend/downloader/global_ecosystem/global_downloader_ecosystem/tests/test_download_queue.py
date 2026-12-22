import tempfile
import unittest
from pathlib import Path

from backend.downloader.global_ecosystem.global_downloader_ecosystem.service import DownloadQueue, DownloaderError


class DownloadQueueTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.queue = DownloadQueue(Path(self.temp.name) / "downloads.db")

    def tearDown(self):
        self.temp.cleanup()

    def test_authorized_job_lifecycle(self):
        job = self.queue.create_job("user-1", "https://example.com/file.pdf", authorized=True)
        self.assertEqual(job["status"], "queued")
        running = self.queue.transition(job["job_id"], "user-1", "running", bytes_received=100)
        self.assertEqual(running["bytes_received"], 100)
        completed = self.queue.transition(job["job_id"], "user-1", "completed", bytes_received=200)
        self.assertEqual(completed["status"], "completed")

    def test_rejects_missing_authorization_and_private_urls(self):
        with self.assertRaises(DownloaderError):
            self.queue.create_job("user-1", "https://example.com/a")
        with self.assertRaises(DownloaderError):
            self.queue.create_job("user-1", "http://127.0.0.1/file", authorized=True)

    def test_rejects_invalid_transition(self):
        job = self.queue.create_job("user-1", "https://example.com/a", authorized=True)
        with self.assertRaises(DownloaderError):
            self.queue.transition(job["job_id"], "user-1", "completed")


if __name__ == "__main__":
    unittest.main()
