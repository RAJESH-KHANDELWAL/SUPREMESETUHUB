# Global Workflow Ecosystem

Canonical path:
`.github/workflows/global_ecosystem/global_workflow_ecosystem/`

Purpose:
- Centralize the repository's foundation-related workflow definitions and connection folders.
- Keep the corresponding backend and frontend workflow organization aligned.
- Preserve existing workflow definitions while their placement and dependencies are audited.

GitHub Actions execution rule:
- The nine YAML files copied here are reference/mirror copies only.
- Their active originals remain in the root `.github/workflows/` directory, where GitHub Actions discovers and executes workflows.
- The non-standard `.github/workflow/` mirror and the custom `workflow/` source location no longer retain duplicate foundation YAML files.
- The eight foundation connection folders from `workflow/` are now organized here.

Do not treat YAML files stored in this nested ecosystem directory as active GitHub Actions workflows.
