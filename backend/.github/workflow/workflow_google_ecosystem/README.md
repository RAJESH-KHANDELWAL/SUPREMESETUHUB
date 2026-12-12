# Google Ecosystem Workflow Packages

This directory contains the eight Google ecosystem workflow package folders.

Each package folder contains its README only. The executable workflow YAML is maintained once in the root and backend `.github/workflows/` directories and mirrored as flat YAML files in the other workflow locations.

GitHub Actions discovers executable workflow files only from `.github/workflows/`; nested package YAML copies are intentionally not stored. The master workflow validates package presence, mirror parity, and YAML syntax.
