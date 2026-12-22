# Adobe Ecosystem Tests

The repository-level Adobe test paths mirror the canonical Backend test entry points.
The root Python and PHP launchers delegate to the corresponding Backend launchers, so
the test implementation remains single-source and does not drift.

## Adobe API test paths

- Python: `py/py_adobe_api_ecosystem/test_adobe_api_ecosystem.py`
- PHP: `php/php_adobe_api_ecosystem/test_adobe_api_ecosystem.php`

## Central entry points

- Python: `py/py_adobe_ecosystem.py`
- PHP: `php/php_adobe_ecosystem.php`

The Backend contains the canonical Adobe API implementation and test suites.
A passing offline test does not establish Adobe account entitlement, production
credentials, live API connectivity, or production readiness.
