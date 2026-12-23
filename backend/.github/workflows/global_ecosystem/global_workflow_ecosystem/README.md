# Backend Global Workflow Ecosystem

Canonical path:
`backend/.github/workflows/global_ecosystem/global_workflow_ecosystem/`

Purpose:
- Centralize backend foundation-related workflow definitions and connection folders.
- Keep backend workflow organization aligned with the repository-level global workflow ecosystem.
- Preserve existing backend-specific workflow definitions.

GitHub Actions execution rule:
- The eight YAML files copied here are reference/mirror copies only.
- Their active originals remain in `backend/.github/workflows/`, where GitHub Actions discovers workflows for this backend repository path when configured as part of the repository.
- The non-standard `backend/.github/workflow/` mirror and custom `backend/workflow/` source location no longer retain duplicate foundation YAML files.
- The four backend foundation connection folders from `backend/workflow/` are now organized here.

Nested YAML files in this ecosystem directory are not active GitHub Actions workflows.
