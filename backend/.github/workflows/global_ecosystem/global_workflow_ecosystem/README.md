# Global Workflow Ecosystem

Canonical path:
`backend/.github/workflows/global_ecosystem/global_workflow_ecosystem/`

Purpose:
- Organize the backend global workflow ecosystem under the six established workflow locations.
- Keep the Repo as the reference structure and maintain the corresponding Backend structure.
- Preserve existing workflow definitions while their placement and dependencies are audited.

Important execution rule:
- GitHub Actions discovers executable workflow YAML files from the root `.github/workflows/` directory only. Keep active workflow YAML files at that root; do not move them into nested folders.
- The `.github/workflow/` and `workflow/` locations provide the corresponding repository organization/mirror structure.

This README establishes the canonical hierarchy. Workflow files are organized into ecosystem folders only after their triggers, paths, and dependencies are checked.
