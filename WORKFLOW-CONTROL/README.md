# WORKFLOW-CONTROL

Central temporary control for GitHub Actions in SUPREMESETUHUB.

## Location

This folder is at the repository root so it is visible near the top of the repository.

## Pause other workflows and prioritize Adobe Core CI only

1. Open **Actions** in GitHub.
2. Select **WORKFLOW PAUSE CONTROL**.
3. Select **Run workflow**.
4. Choose `pause` and run it.

The controller keeps workflows whose name or file path contains `Adobe` enabled. This protects Adobe Core CI and Adobe ecosystem workflow-call dependencies. The controller itself also remains enabled. Google workflows are not protected; if they were active when the snapshot was taken, they will be paused with the other non-priority workflows.

It disables other enabled repository workflows and requests cancellation of queued and in-progress runs belonging to non-priority workflows. This frees runner capacity for Adobe Core CI; it does not guarantee an immediate runner because GitHub controls hosted-runner availability.

## Resume other workflows

Run the same controller with `resume`. This re-enables only workflows recorded as active in the pause snapshot. Workflows that were disabled before the pause remain disabled. Adobe workflows and this controller remain enabled; Google workflows are restored only if they were active when the pause snapshot was taken.

## Important behavior

- This is a temporary repository-wide Actions pause, not a code-level conditional in every workflow.
- The pause action requests cancellation; GitHub may take time to stop jobs, and a cancellation request can fail. Check the run results and controller warnings.
- A running GitHub-hosted runner cannot be reassigned mid-job. The controller stops eligible non-priority runs so available capacity can be allocated to Adobe Core CI jobs next.
- Resume re-enables only workflows recorded as active in the pause snapshot. Workflows that were disabled before the pause remain disabled.
- The controller needs repository Actions write permission on its `GITHUB_TOKEN`.
- Protecting Adobe workflows from pause does not guarantee an immediate runner; GitHub-hosted runner availability and queue limits still apply.
