# Google Ecosystem — Repository CI Entry Points

This is the canonical repository-side Google Continuous Integration (CI) location:

`continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/`

The matching backend CI location uses the same relative structure, prefixed by `backend/`:

`backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/`

## Entry points

Run the repository Python entry point:

```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
```

Run the repository PHP entry point:

```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

Both repository entry points resolve the repository root from their own file location and delegate to the matching backend entry point. A missing backend runner is a hard failure (exit code 2); it is never reported as a successful CI run.

This PR changes only the repository-side CI entry points and their documentation. Backend implementation, tests, and workflow mirrors are intentionally handled separately.
