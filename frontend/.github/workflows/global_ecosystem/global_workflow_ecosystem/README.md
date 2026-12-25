# Frontend Global Workflow Ecosystem

Canonical path:
`frontend/.github/workflows/global_ecosystem/global_workflow_ecosystem/`

Purpose:
- Keep frontend foundation, identity, infrastructure, dashboard, provider, and WiFi ecosystem folders organized separately from Backend.
- Keep explicit Frontend-to-Backend, Frontend-to-Root, and Root-to-Frontend connection folders.
- Keep this nested directory as a reference/organization layer.

GitHub Actions execution rule:
- Files in this nested directory are reference manifests, not active GitHub Actions workflows.
- GitHub Actions discovers workflow files in `.github/workflows/`, not in this nested directory.
- The active frontend layer connection workflow remains at `frontend/.github/workflows/frontend-layer-connections.yml`.

Backend implementation files have not been copied into Frontend. Frontend manifests are layer-labelled reference files and must be wired to actual frontend build/test commands before being treated as executable workflows.
