# WORKFLOW-CONTROL

Central temporary control for GitHub Actions in SUPREMESETUHUB.

## Location

This folder is at the repository root so it is visible near the top of the repository.

## Pause other workflows and prioritize Google + Adobe CI

1. Open **Actions** in GitHub.
2. Select **WORKFLOW PAUSE CONTROL**.
3. Select **Run workflow**.
4. Choose `pause` and run it.

The controller keeps every workflow whose name or file path contains `Google` or `Adobe` enabled. This protects the Google and Adobe master CI workflows and their ecosystem workflow-call dependencies. The controller itself also remains enabled.

It disables other enabled repository workflows and requests cancellation of queued and in-progress runs belonging to non-priority workflows. This frees runner capacity for Google and Adobe CI; it does not guarantee an immediate runner because GitHub controls hosted-runner availability.

## Resume other workflows

Run the same controller with `resume`. This re-enables the workflows that were active when the pause snapshot was captured. Google workflows, Adobe workflows, and this controller remain enabled.

## Important behavior

- This is a temporary repository-wide Actions pause, not a code-level conditional in every workflow.
- The pause action requests cancellation; GitHub may take time to stop jobs, and a cancellation request can fail. Check the run results and controller warnings.
- A running GitHub-hosted runner cannot be reassigned mid-job. The controller stops eligible non-Google runs so available capacity can be allocated to Google CI jobs next.
- Resume re-enables all non-Google workflows, including any that may have been intentionally disabled before the pause. Check the Actions workflow list before using resume if some workflows were intentionally disabled.
- The controller needs repository Actions write permission on its `GITHUB_TOKEN`.
- Protecting a Google workflow from pause does not guarantee an immediate runner; GitHub-hosted runner availability and queue limits still apply.
