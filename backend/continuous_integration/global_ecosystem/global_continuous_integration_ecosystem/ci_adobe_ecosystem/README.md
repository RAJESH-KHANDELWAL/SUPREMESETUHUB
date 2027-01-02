# Adobe CI

Run these commands at the repository root.

```sh
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.py all
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.php all
```

The root entry points invoke the backend runners and propagate failures in GitHub Actions and locally.
Select one suite with `core`, `api`, `engine`, `database`, `provider`, `provider_api` or `storage`.
The PHP runner also lints the API package for all, API and provider checks.
Core governance checks the workflow copies and test paths. Cloud and Server have documentation checks only.
