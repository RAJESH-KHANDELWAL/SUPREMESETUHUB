# Frontend Global Workflow Ecosystem

Canonical path:
`frontend/.github/workflows/global_ecosystem/global_workflow_ecosystem/`

Purpose:
- Organize frontend Foundation and Global Foundation connection folders in the frontend global workflow ecosystem.
- Keep the active frontend GitHub Actions workflow at `frontend/.github/workflows/frontend-layer-connections.yml`.
- Preserve the active workflow definition while keeping a reference copy in this ecosystem directory.

GitHub Actions execution rule:
- The YAML copy in this nested ecosystem directory is a reference/mirror only.
- GitHub Actions does not discover nested workflow YAML files; the active original remains in `frontend/.github/workflows/`.
- The duplicate YAML in `frontend/workflow/` has been removed.
- The four frontend Foundation connection folders have been moved from `frontend/workflow/` into this directory.
- The separate Android ecosystem workflow in `frontend/.github/workflow/` is unchanged.

Nested YAML files in this ecosystem directory are not active GitHub Actions workflows.
