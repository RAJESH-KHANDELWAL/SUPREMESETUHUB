"""Persistent GitHub Actions tracking for the Android ecosystem."""
from __future__ import annotations
import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from backend.integration.provider.github import GitHubProvider

class AndroidWorkflowTracker:
    """Synchronize Android workflow runs into a local SQLite history."""
    WORKFLOW_FILE = "backend-android-ecosystem.yml"

    def __init__(self, provider: Any | None = None, db_path: str | Path | None = None):
        self.provider = provider or GitHubProvider()
        self.repository = os.getenv("SUPREMESETUHUB_GITHUB_REPOSITORY", "RAJESH-KHANDELWAL/SUPREMESETUHUB").strip()
        default_db = Path(__file__).resolve().parents[4] / "data" / "android_workflow_tracker.sqlite3"
        self.db_path = Path(db_path or os.getenv("SUPREME_ANDROID_TRACKER_DB") or default_db)
        self._initialize()

    def _connect(self):
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self):
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS android_workflow_runs (
                    run_id INTEGER PRIMARY KEY, workflow_path TEXT NOT NULL,
                    workflow_name TEXT, status TEXT, conclusion TEXT, event TEXT,
                    branch TEXT, head_sha TEXT, html_url TEXT, created_at TEXT,
                    updated_at TEXT, run_attempt INTEGER, jobs_count INTEGER,
                    failed_jobs TEXT NOT NULL DEFAULT '[]', diagnostic_code TEXT,
                    synced_at TEXT NOT NULL, raw_json TEXT NOT NULL
                )
            """)
            connection.execute("CREATE INDEX IF NOT EXISTS idx_android_runs_created ON android_workflow_runs(created_at DESC)")

    def _require_github(self):
        if not self.provider.token():
            raise RuntimeError("GITHUB_TOKEN_NOT_CONFIGURED")

    def _jobs_for_run(self, run_id: int):
        payload = self.provider.request("GET", f"/repos/{self.repository}/actions/runs/{run_id}/jobs", params={"per_page": 100, "page": 1})
        return payload.get("jobs", []) if isinstance(payload, dict) else []

    def sync(self, per_page: int = 25):
        self._require_github()
        payload = self.provider.request(
            "GET",
            f"/repos/{self.repository}/actions/workflows/{self.WORKFLOW_FILE}/runs",
            params={"per_page": max(1, min(int(per_page), 100)), "page": 1},
        )
        runs = payload.get("workflow_runs", []) if isinstance(payload, dict) else []
        synced = 0
        now = datetime.now(timezone.utc).isoformat()
        with self._connect() as connection:
            for run in runs:
                run_id = int(run["id"])
                conclusion = run.get("conclusion")
                jobs = self._jobs_for_run(run_id) if conclusion == "failure" else []
                failed_jobs = [
                    {
                        "id": job.get("id"), "name": job.get("name"),
                        "conclusion": job.get("conclusion"), "html_url": job.get("html_url"),
                        "failed_steps": [step.get("name") for step in (job.get("steps") or []) if step.get("conclusion") == "failure"],
                    }
                    for job in jobs if job.get("conclusion") == "failure"
                ]
                diagnostic = None
                if conclusion == "failure":
                    if not jobs:
                        diagnostic = "FAILED_BEFORE_JOB_CREATION"
                    elif failed_jobs:
                        diagnostic = "JOB_OR_STEP_FAILURE"
                    else:
                        diagnostic = "FAILED_WITHOUT_REPORTED_FAILED_JOB"
                connection.execute("""
                    INSERT INTO android_workflow_runs (
                        run_id, workflow_path, workflow_name, status, conclusion,
                        event, branch, head_sha, html_url, created_at, updated_at,
                        run_attempt, jobs_count, failed_jobs, diagnostic_code,
                        synced_at, raw_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(run_id) DO UPDATE SET
                        workflow_path=excluded.workflow_path, workflow_name=excluded.workflow_name,
                        status=excluded.status, conclusion=excluded.conclusion, event=excluded.event,
                        branch=excluded.branch, head_sha=excluded.head_sha, html_url=excluded.html_url,
                        created_at=excluded.created_at, updated_at=excluded.updated_at,
                        run_attempt=excluded.run_attempt, jobs_count=excluded.jobs_count,
                        failed_jobs=excluded.failed_jobs, diagnostic_code=excluded.diagnostic_code,
                        synced_at=excluded.synced_at, raw_json=excluded.raw_json
                """, (
                    run_id, run.get("path") or f".github/workflows/{self.WORKFLOW_FILE}",
                    run.get("name"), run.get("status"), conclusion, run.get("event"),
                    run.get("head_branch"), run.get("head_sha"), run.get("html_url"),
                    run.get("created_at"), run.get("updated_at"), run.get("run_attempt"),
                    len(jobs) if conclusion == "failure" else None, json.dumps(failed_jobs),
                    diagnostic, now, json.dumps(run),
                ))
                synced += 1
        return {"success": True, "repository": self.repository, "workflow_file": self.WORKFLOW_FILE, "runs_returned": len(runs), "runs_synced": synced, "synced_at": now}

    @staticmethod
    def _row_to_dict(row):
        result = dict(row)
        result["failed_jobs"] = json.loads(result.get("failed_jobs") or "[]")
        result.pop("raw_json", None)
        return result

    def list_runs(self, limit: int = 25):
        limit = max(1, min(int(limit), 100))
        with self._connect() as connection:
            rows = connection.execute("SELECT * FROM android_workflow_runs ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
            total = connection.execute("SELECT COUNT(*) FROM android_workflow_runs").fetchone()[0]
        return {"success": True, "repository": self.repository, "total_tracked": total, "runs": [self._row_to_dict(row) for row in rows]}

    def get_run(self, run_id: int):
        with self._connect() as connection:
            row = connection.execute("SELECT * FROM android_workflow_runs WHERE run_id = ?", (int(run_id),)).fetchone()
        return self._row_to_dict(row) if row else None

    def status(self):
        with self._connect() as connection:
            total = connection.execute("SELECT COUNT(*) FROM android_workflow_runs").fetchone()[0]
            failed = connection.execute("SELECT COUNT(*) FROM android_workflow_runs WHERE conclusion = 'failure'").fetchone()[0]
            latest = connection.execute("SELECT * FROM android_workflow_runs ORDER BY created_at DESC LIMIT 1").fetchone()
        return {
            "success": True, "ecosystem": "ANDROID WORKFLOW MONITORING",
            "repository": self.repository, "workflow_file": self.WORKFLOW_FILE,
            "github_token_configured": bool(self.provider.token()),
            "tracked_runs": total, "failed_runs": failed,
            "latest_run": self._row_to_dict(latest) if latest else None,
            "live_sync_verified": False,
            "note": "Run synchronization is performed through the authenticated sync operation.",
        }

_tracker = None
def get_tracker():
    global _tracker
    if _tracker is None:
        _tracker = AndroidWorkflowTracker()
    return _tracker
