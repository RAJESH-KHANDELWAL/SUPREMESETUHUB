# Global Test Ecosystem

Language-specific test suites are grouped under this directory.

- PHP tests: `global_php_ecosystem/`
- Python tests: `global_py_ecosystem/`

The existing Python tests at `backend/test/test_*.py` remain in place for compatibility with established CI workflows. New Google Core, API, Engine and Storage regression tests are grouped in both language-specific suites.

The Python inventory manager recursively includes root-level and nested `test_*.py` files.

Run the Google Python tests from the repository root:

```bash
python -m pytest -q backend/test/global_test_ecosystem/global_py_ecosystem/test_google_*.py
```

Run the Google PHP tests from the repository root:

```bash
for file in backend/test/global_test_ecosystem/global_php_ecosystem/test_google_*.php; do php "$file" || exit 1; done
```

The Google Storage PHP test is an integration bridge to the canonical Python Storage manager because this repository does not currently contain a native PHP Storage implementation. Google Engine PHP coverage validates its PHP catalog bridge and the presence of its canonical Python manager.
