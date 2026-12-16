# WORKFLOW-CONTROL

Central temporary control for GitHub Actions in SUPREMESETUHUB.

## Pause non-Google workflows and prioritise Google CI

1. Open **Actions** in GitHub.
2. Select **WORKFLOW PAUSE CONTROL**.
3. Select **Run workflow**.
4. Choose `pause` and run it.

Before making changes, the controller verifies that all 10 expected Google CI workflows are registered. It uses an explicit path allowlist rather than a broad name match, and protects:
- Google Ecosystem Master
- Google Ecosystem orchestrator
- Google Core, API, Engine, Provider, Storage, Server, Cloud, and Database workflows
- WORKFLOW PAUSE CONTROL itself

If any expected Google workflow is missing, the controller fails closed and makes no workflow changes. After validation, it disables all other registered repository workflows and requests cancellation of their queued and in-progress runs. This is intended to release GitHub-hosted runner capacity for Google CI. GitHub does not transfer an occupied runner directly; cancelled jobs must stop and the runner must become available before queued Google jobs can start.

## Resume other workflows

Run the same controller with `resume`. It re-enables all non-Google workflows while keeping Google Ecosystem CI and this controller enabled.

## Important behavior

- This is a temporary repository-wide Actions pause, not a code-level conditional in every workflow.
- Check the controller run summary and individual Actions run states. A cancellation request does not prove that every job has stopped.
- **Resume re-enables all non-Google workflows**, including any that may have been intentionally disabled manually before the pause. Review the Actions workflow list before resuming if that distinction matters.
- The controller needs the repository Actions write permission on its `GITHUB_TOKEN`.
- This control prioritises Google workflows but cannot pre-empt a GitHub-hosted runner; it releases capacity by cancelling non-Google queued/running jobs.
