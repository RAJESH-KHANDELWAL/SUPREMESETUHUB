# Backend Global Identity Ecosystem Tests

- `py/test_backend_global_identity_ecosystem.py`: runtime regression tests for the global identity facade and permanent canonical User ID.
- `php/test_backend_global_identity_ecosystem.php`: structural checks for required source, Python tests, and CI runners.
- User IDs remain one permanent `USR-[0-9A-F]{16}` value; global identity does not mint a second User ID.
- Username/email changes remain blocked unless the contact-verification service supplies a valid one-time receipt.

Run Python tests from the repository root with `python -m pytest -q backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_identity_ecosystem/py`.
