# Repository Workflows Reference

This directory is reserved for repository-level workflow collections maintained outside GitHub Actions.

- GitHub Actions execution files belong in `.github/workflows/` (plural).
- `.github/workflow/` is a separate legacy/reference directory and is not automatically discovered by GitHub Actions.
- Keep non-GitHub workflow files here only when they are intentionally used by repository tooling.

No workflow has been copied here automatically. Add workflow files only after their purpose, dependencies, and execution method are confirmed.
