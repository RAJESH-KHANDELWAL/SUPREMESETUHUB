# Google Core CI

Both directories contain identical CI runners:

- `ci_google_core_ecosystem/`
- `backend/ci_google_core_ecosystem/`

Run the combined Python regression suite and PHP syntax validation from the repository root:

```bash
php ci_google_core_ecosystem/ci_google_core_ecosystem.php
```

The mirrored entry point is also available:

```bash
php backend/ci_google_core_ecosystem/ci_google_core_ecosystem.php
```

Python-only commands:

```bash
python ci_google_core_ecosystem/ci_google_core_ecosystem.py
python backend/ci_google_core_ecosystem/ci_google_core_ecosystem.py
```

The Python runner executes seven Google Core test groups, including the four-layer runtime composition tests for Core, API, Engine and Storage. The PHP runner then recursively checks PHP syntax using `php -l` under:

- `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`
- `backend/global_ecosystem/google_ecosystem/`

A non-zero exit code indicates a failure. PHP syntax validation is not a substitute for PHP unit or integration tests.

If dependencies are missing, install them with:

```bash
python -m pip install -r backend/requirements.txt
```

These are portable runners; they do not themselves configure automatic CI triggers. GitHub Actions discovers workflow files only in `.github/workflows/`. Do not remove that directory until an alternative automatic runner has been configured and verified.
