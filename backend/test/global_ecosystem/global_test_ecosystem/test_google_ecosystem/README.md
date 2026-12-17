# Google Ecosystem Test Suite

Canonical test entry point for the 13 Google ecosystem categories.

- Python runner: `python test_google_ecosystem.py`
- PHP runner: `php test_google_ecosystem.php`
- Each category has its own `py/` and `php/` test locations.
- Existing test files are retained and moved under their matching category.
- Categories without test cases are marked pending; no placeholder test code is added.
- Consolidated runners execute tests currently present. Full 13-category coverage follows as each ecosystem setup is completed.
