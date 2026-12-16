# WORKFLOW-CONTROL

Central temporary control for GitHub Actions in SUPREMESETUHUB.

## Pause non-Google workflows and prioritise Google CI

1. Open **Actions** in GitHub.
2. Select **WORKFLOW PAUSE CONTROL**.
3. Select **Run workflow**.
4. Choose `pause` and run it.

The controller protects the complete Google Ecosystem CI workflow family:
- Google Ecosystem Master Workflow
- Google Ecosystem workflow-structure validator
- Google Core, API, Engine, Provider, Storage, Server, Cloud, and Database workflows
- WORKFLOW PAUSE CONTROL itself

It disables all other repository workflows and requests cancellation of their queued and in-progress runs. This is intended to release GitHub-hosted runner capacity for Google CI. GitHub does not transfer an occupied runner directly; cancelled jobs must stop and the runner must become available before queued Google jobs can start.

## Resume other workflows

Run the same controller with `resume`. It re-enables all non-Google workflows while keeping Google Ecosystem CI and this controller enabled.

## Important behavior

- This is a temporary repository-wide Actions pause, not a code-level conditional in every workflow.
- Check the controller run summary and individual Actions run states. A cancellation request does not prove that every job has stopped.
- Resume re-enables all non-Google workflows, including any that may have been intentionally disabled before the pause. Review the Actions workflow list before resuming if the repository has intentionally disabled workflows.
- The controller needs the repository Actions write permission on its `GITHUB_TOKEN`.
- This control prioritises Google workflows but cannot pre-empt a GitHub-hosted runner; it releases capacity by cancelling non-Google queued/running jobs.
