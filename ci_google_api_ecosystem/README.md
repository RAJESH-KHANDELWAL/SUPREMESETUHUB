# Google API CI

Both directories contain identical standalone CI runners:

- `ci_google_api_ecosystem/`
- `backend/ci_google_api_ecosystem/`

## Combined checks

Run from the repository root:

```bash
php ci_google_api_ecosystem/ci_google_api_ecosystem.php
php backend/ci_google_api_ecosystem/ci_google_api_ecosystem.php
```

Each entry point runs the Python regression suite, recursively checks PHP syntax under `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`, and validates PHP/Python provider-manager metadata parity.

## Python-only checks

```bash
python ci_google_api_ecosystem/ci_google_api_ecosystem.py
python backend/ci_google_api_ecosystem/ci_google_api_ecosystem.py
```

The Python runner executes two explicit test groups:

1. Provider-level manager smoke tests.
2. API hierarchy, 129-product Core catalog parity, 23 registered API families, product package structure, adapter imports, and shared transport safeguards.

It also verifies that root and backend copies of the Python runner, PHP runner, and README are byte-identical.

## Dependencies

GitHub Actions installs `backend/requirements.txt` and pytest before running both entry points. If local dependencies are missing, use:

```bash
python ci_google_api_ecosystem/ci_google_api_ecosystem.py --install-deps
```

A non-zero exit code indicates a failed check. These are offline structural and regression checks: they do not authenticate with Google, make remote API requests, or prove live connectivity or project enablement.

## Scope and safety

- Google Core remains the canonical source for product identity; API product IDs must retain exact parity with Core.
- Preserve extra API directories until their Core product mapping and purpose are verified.
- Do not mark an API live or officially verified without current official documentation and a separate verification process.
