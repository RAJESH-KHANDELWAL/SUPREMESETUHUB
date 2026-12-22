# Android Workflow Monitoring Ecosystem

Persistent tracker for the GitHub Actions workflow .github/workflows/backend-android-ecosystem.yml.

## REST API
All REST routes require an active SUPREMESETUHUB administrator/owner session:
- GET /api/v1/monitoring/android/status
- POST /api/v1/monitoring/android/sync?limit=25
- GET /api/v1/monitoring/android/runs?limit=25
- GET /api/v1/monitoring/android/runs/{run_id}

The tracker uses the existing GitHubProvider and requires server-side GITHUB_TOKEN
(or GH_TOKEN) with Actions read permission. Tokens are never returned or stored
in the tracker database. SQLite defaults to backend/data/android_workflow_tracker.sqlite3;
override with SUPREME_ANDROID_TRACKER_DB.

## ChatGPT via MCP
POST /mcp exposes stateless Streamable HTTP JSON-RPC tools:
get_android_workflow_status, sync_android_workflow_runs,
list_android_workflow_runs, and get_android_workflow_run.

Set SUPREME_MCP_API_KEY in the backend deployment secret store. Configure the
ChatGPT MCP connector with the deployed HTTPS /mcp endpoint and Bearer auth.
Never commit or share the key.

## Failure classification
FAILED_BEFORE_JOB_CREATION means GitHub reports a failed run but no jobs.
JOB_OR_STEP_FAILURE means at least one failed job is reported.
FAILED_WITHOUT_REPORTED_FAILED_JOB means jobs exist but none is marked failed.
These classifications do not prove a fix; inspect full Actions logs.

Code in GitHub does not deploy this API. The backend needs public HTTPS hosting,
GITHUB_TOKEN, and SUPREME_MCP_API_KEY before ChatGPT can connect.
