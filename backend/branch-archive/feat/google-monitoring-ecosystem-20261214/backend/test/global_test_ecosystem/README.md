# Global Test Ecosystem

Language-specific test suites are grouped under this directory.

- PHP tests: `global_php_ecosystem/`
- Global and Google Network tests: `test_global_network_ecosystem.py`, `test_google_network_ecosystem.py`
- Global Compute and Monitoring tests: `test_global_compute_ecosystem.py`, `test_global_monitoring_ecosystem.py`
- Python tests: `global_py_ecosystem/`
- Hardware and OS ecosystem regression tests remain at the established `backend/test/test_*.py` paths so existing CI discovery continues to include them.

The Python inventory manager recursively includes root-level and nested `test_*.py` files.

Run the Google Python tests from the repository root:

```bash
python -m pytest -q backend/test/global_test_ecosystem/global_py_ecosystem/test_google_*.py backend/test/test_google_*.py backend/test/test_global_hardware_ecosystem.py backend/test/global_test_ecosystem/test_global_compute_ecosystem.py backend/test/global_test_ecosystem/test_global_monitoring_ecosystem.py
```

Run the Google PHP tests from the repository root:

```bash
for file in backend/test/global_test_ecosystem/global_php_ecosystem/test_google_*.php; do php "$file" || exit 1; done
```

The Google Storage PHP test is an integration bridge to the canonical Python Storage manager because this repository does not currently contain a native PHP Storage implementation. Google Engine PHP coverage validates its PHP catalog bridge and the presence of its canonical Python manager.
