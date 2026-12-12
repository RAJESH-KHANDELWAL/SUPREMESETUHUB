# Google Storage Ecosystem Workflow

This directory is the organized workflow package mirror for Google Storage.

- The active GitHub Actions entrypoint remains the flat file in the repository-root `.github/workflows/` directory.
- GitHub Actions does not discover workflow YAML files inside subdirectories of `.github/workflows/`.
- This package YAML is a synchronized structural mirror, not a second independently triggered workflow.
- The active entrypoint validates the six package YAML mirrors and runs the root and backend canonical Google Storage CI entrypoints.

Keep the package YAML copies synchronized with the active root entrypoint.
