# Adobe Ecosystem CI — root entry point

The root entry point is a thin delegation layer. The canonical implementation and suite map live under `backend/continuous_integration/ci_adobe_ecosystem/ci_adobe_ecosystem/`.

Use the root Python runner:

```bash
python continuous_integration/ci_adobe_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.py all
```

Use the root PHP runner:

```bash
php continuous_integration/ci_adobe_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.php all
```

Keep this entry point aligned with the backend runner. Do not duplicate test-suite mappings here.
