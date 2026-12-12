# Google Ecosystem Workflow Packages

This directory contains the eight Google ecosystem workflow package folders.

Each package folder contains its README only. The executable workflow YAML is maintained in the root and backend `.github/workflows/` directories and mirrored as flat YAML files in `.github/workflow/`, `workflow/`, `backend/.github/workflow/`, and `backend/workflow/`.

GitHub Actions discovers executable workflow files from `.github/workflows/`; nested package folders provide organization and documentation only. The master workflow validates all six package locations, mirror parity, and YAML syntax.
