# Backend Global Workflow Ecosystem

Canonical path:
`backend/.github/workflows/global_ecosystem/global_workflow_ecosystem/`

Purpose:
- Organize backend-side workflow definitions and connection folders.
- Keep the backend directory structure aligned with the repository-level global workflow ecosystem.
- Preserve backend-specific workflow implementations and configuration.

Connection-folder placement:
- Keep all eight Global Foundation/Infrastructure connection folders at this directory's top level.
- Keep their eight corresponding non-global Foundation/Infrastructure connection folders separately at this same top level.
- Do not nest a non-global Foundation or Infrastructure connection folder inside a Global Foundation or Global Infrastructure connection folder.
- Keep the Backend-to-Frontend and Frontend-to-Backend global workflow ecosystem connection folders at this same level.
- Each connection folder contains its matching PHP and Python implementation files.

GitHub Actions execution rule:
- The eight YAML files stored here are reference/mirror copies only.
- Their active workflow originals remain in `backend/.github/workflows/`, where GitHub Actions discovers workflow files.
- YAML files stored in this nested ecosystem directory are not active GitHub Actions workflows.
- The non-standard `backend/.github/workflow/` mirror and custom `backend/workflow/` source location are not the active execution locations for these mirrored YAML files.

This directory is an organizational mirror for backend workflow ecosystem assets; it does not replace the active workflow directory.
