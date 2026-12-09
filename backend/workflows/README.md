# Backend Workflows Reference

This directory is reserved for collections of backend workflow definitions maintained outside GitHub Actions.

- GitHub Actions execution files for this repository belong in the root `.github/workflows/` directory.
- `backend/.github/workflows/` is nested under `backend/` and is not automatically discovered as a repository-level GitHub Actions directory.
- Keep backend-specific non-GitHub workflow files here only when an explicit backend tool or runner consumes them.

No workflow has been copied here automatically. Add workflow files only after their execution method and required working directory are confirmed.
