# Global Python Ecosystem

Python is the current primary backend language. Existing application modules remain under their established `backend/` paths; new language-specific global Python modules belong here. Existing regression tests are inventoried by `backend/test/global_test_ecosystem/global_py_ecosystem/manager.py` while legacy test paths remain compatible with current CI workflows.

## Provider adapters

- `google_py_ecosystem/` — offline-first readiness adapter for optional official Google Python SDKs. It does not create clients, load credentials or verify live API connectivity.
