from __future__ import annotations
import tempfile
import unittest
from pathlib import Path
from backend.monitoring.global_ecosystem.global_monitoring_ecosystem.global_android_monitoring_ecosystem.manager import AndroidWorkflowTracker

class FakeGitHubProvider:
    def token(self):
        return "test-token"
    def request(self, method, endpoint, *, params=None, json=None):
        if endpoint.endswith("/actions/workflows/backend-android-ecosystem.yml/runs"):
            return {"workflow_runs": [{
                "id": 987654, "path": ".github/workflows/backend-android-ecosystem.yml",
                "name": "ANDROID ECOSYSTEM", "status": "completed", "conclusion": "failure",
                "event": "push", "head_branch": "main", "head_sha": "abc123",
                "html_url": "https://github.com/example/repo/actions/runs/987654",
                "created_at": "2026-12-21T17:36:55Z", "updated_at": "2026-12-21T17:36:55Z",
                "run_attempt": 1
            }]}
        if endpoint.endswith("/actions/runs/987654/jobs"):
            return {"jobs": []}
        raise AssertionError(f"Unexpected endpoint: {endpoint}")

class AndroidWorkflowTrackerTests(unittest.TestCase):
    def test_sync_persists_failed_run_without_jobs(self):
        with tempfile.TemporaryDirectory() as directory:
            tracker = AndroidWorkflowTracker(provider=FakeGitHubProvider(), db_path=Path(directory) / "tracker.sqlite3")
            result = tracker.sync()
            self.assertEqual(result["runs_synced"], 1)
            stored = tracker.get_run(987654)
            self.assertIsNotNone(stored)
            self.assertEqual(stored["diagnostic_code"], "FAILED_BEFORE_JOB_CREATION")
            self.assertEqual(stored["jobs_count"], 0)

    def test_empty_tracker_status_is_explicit(self):
        with tempfile.TemporaryDirectory() as directory:
            tracker = AndroidWorkflowTracker(provider=FakeGitHubProvider(), db_path=Path(directory) / "tracker.sqlite3")
            status = tracker.status()
            self.assertEqual(status["tracked_runs"], 0)
            self.assertFalse(status["live_sync_verified"])

if __name__ == "__main__":
    unittest.main()
