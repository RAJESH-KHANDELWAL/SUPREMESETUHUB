# Backend Global Workflow Ecosystem

Canonical path:
`backend/.github/workflows/global_ecosystem/global_workflow_ecosystem/`

Purpose:
- Centralize the backend's foundation-related workflow definitions and connection folders.
- Keep the corresponding backend and frontend workflow organization aligned with the repository-level global workflow ecosystem.
- Preserve existing backend workflow definitions while their placement and dependencies are audited.

GitHub Actions execution rule:
- The twelve YAML files stored here are catalog/reference copies, not executable workflows.
- GitHub Actions discovers workflows only from the repository-root `.github/workflows/` directory; `backend/.github/workflows/` is a nested directory and is not an execution location.
- At this audit, only four of these twelve filenames have exact-name counterparts in the repository-root `.github/workflows/` directory. The other eight require individual mapping and validation before they can be considered active.
- The non-standard `backend/.github/workflow/` mirror and the custom `backend/workflow/` source location no longer retain duplicate foundation YAML files.
- The eight non-global Foundation and Infrastructure connection folders are organized at this directory's top level, alongside their corresponding Global Foundation and Global Infrastructure connection folders.
- The Backend-to-Frontend and Frontend-to-Backend global workflow ecosystem connection folders are also organized at this level.

Do not treat YAML files stored in this nested ecosystem directory as active GitHub Actions workflows.
