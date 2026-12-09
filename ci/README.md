# Repository CI entry point

The canonical Google ecosystem CI implementation lives in `backend/ci/`. Run it from the repository root:

```bash
python ci/google_ecosystem_ci.py all
php ci/google_ecosystem_ci.php all
```

Use `core`, `api`, `engine`, `storage`, `server`, or `cloud` instead of `all` to run one focused suite.
