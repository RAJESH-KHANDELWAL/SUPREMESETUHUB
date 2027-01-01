# Google Ecosystem — Central Test Suite

This is the central Google test package under Global Test Ecosystem. Python and PHP are separated, and each language has one category package for every Google CI category.

Categories (13): Core, API, Engine, Provider, Storage, Server, Cloud, Database, Config, Integration, DNS, Monitoring, Model.

```text
test_google_ecosystem/
├── py/
│   ├── py_google_ecosystem.py
│   ├── test_google_ecosystem.py
│   ├── test_google_ecosystem_subsystems.py
│   └── py_google_<category>_ecosystem/
│       └── test_google_<category>_ecosystem.py
└── php/
    ├── php_google_ecosystem.php
    ├── test_google_ecosystem.php
    └── php_google_<category>_ecosystem/
        └── test_google_<category>_ecosystem.php
```

Category test files delegate to the existing canonical language-specific Google tests; test logic is not duplicated. Run both language suites through the Google CI master runner.

## Package checks

The sibling `test_google_<scope>_ecosystem` directories test local module paths. The Core directory also checks the master and provider policy routes. Use `test_google_ecosystem.py` or `test_google_ecosystem.php` here to verify all routes. The existing `py/` and `php/` directories continue to own the behavior tests.
