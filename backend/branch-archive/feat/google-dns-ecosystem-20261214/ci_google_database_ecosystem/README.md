# CI — Google Database Ecosystem

This directory contains the Google Database Ecosystem Continuous Integration (CI) entry points.

## Files

- `ci_google_database_ecosystem.py` — Python CI runner.
- `ci_google_database_ecosystem.php` — PHP CI runner.
- `README.md` — CI directory documentation.

## Scope

This CI directory is the DATABASE ecosystem-specific validation entry point. It is intended to be run by the repository's CI workflows and local validation processes.

A successful local/static CI check does not by itself prove a live Google service integration. Live integration requires configured credentials, permissions, and an explicit integration test.
