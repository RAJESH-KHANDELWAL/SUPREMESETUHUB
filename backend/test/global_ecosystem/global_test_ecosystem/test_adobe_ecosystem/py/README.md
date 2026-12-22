# Adobe Ecosystem Python Tests

The central Python suite is layer-wise and collects every implemented Adobe regression test.

Run from the repository root:

```bash
python backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_ecosystem.py
```

Layer coverage: Core, API, Database, Engine, and Storage. Database checks explicitly verify that its current folders remain scaffolds; they do not claim an operational database connection.
