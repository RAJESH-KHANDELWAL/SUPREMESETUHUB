# WORKFLOW-CONTROL

Central temporary control for GitHub Actions in SUPREMESETUHUB.

## Location
This folder is at the repository root so it is visible near the top of the repository.

## Pause all workflows except Google Engine
1. Open **Actions** in GitHub.
2. Select **WORKFLOW PAUSE CONTROL**.
3. Select **Run workflow**.
4. Choose `pause` and run it.

The controller disables every currently enabled repository workflow except:
- `GOOGLE ENGINE ECOSYSTEM TESTS` (`.github/workflows/test-global-engine-ecosystem.yml`)
- `WORKFLOW PAUSE CONTROL` (this controller)

It also attempts to cancel queued and in-progress runs belonging to the other workflows.

## Resume workflows
Run the same controller with `resume`. This re-enables all workflows other than the Google Engine workflow and this controller, which remain enabled.

## Important behavior
- This is a temporary repository-wide Actions pause, not a code-level conditional in every workflow.
- GitHub may take a short time to apply disable/cancel requests.
- Resume re-enables all other workflows, including any that may have been intentionally disabled before the pause. Check the Actions workflow list before using this on a repository with intentionally disabled workflows.
- The controller needs the repository Actions write permission on its `GITHUB_TOKEN`.
- Google Engine workflows remain enabled. Their own queued runs may still wait for available GitHub-hosted runners.
