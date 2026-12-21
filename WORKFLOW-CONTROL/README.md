# WORKFLOW-CONTROL

Central temporary control for GitHub Actions in SUPREMESETUHUB.

## Location

This folder is at the repository root so it is visible near the top of the repository.

## Pause non-priority workflows and prioritize Adobe

1. Open **Actions** in GitHub.
2. Select **WORKFLOW PAUSE CONTROL**.
3. Select **Run workflow**.
4. Choose `pause` and run it.

The controller keeps these workflows enabled:
- Both Workflow Pause Control workflow files.
- Adobe Core Ecosystem workflows.
- Adobe API Ecosystem workflows.
- Adobe Ecosystem Master workflows.

It records the IDs and paths of workflows that were active before pausing, then disables those non-priority workflows and requests cancellation of their queued and in-progress runs.

## Resume the previous workflow state

Run the same controller with `resume`. It restores only workflows recorded in the saved pause snapshot. Workflows that were already disabled before the pause remain disabled.

The snapshot is deleted only when every saved workflow has been restored successfully. If any restore fails, the snapshot is retained so that resume can be retried.

Both controller copies are supported:
- `.github/workflows/workflow-pause-control.yml`
- `backend/.github/workflows/workflow-pause-control.yml`

## Important behavior

- This is a temporary repository-wide Actions pause, not a code-level conditional in every workflow.
- The pause action requests cancellation; GitHub may take time to stop jobs, and a cancellation request can fail. Check the run results and controller warnings.
- A running GitHub-hosted runner cannot be reassigned mid-job. The controller stops eligible non-priority runs so available capacity can be allocated to priority workflows next.
- Protecting a workflow from pause does not guarantee an immediate runner; GitHub-hosted runner availability and queue limits still apply.
- The controller needs repository Actions write permission on its `GITHUB_TOKEN`.
