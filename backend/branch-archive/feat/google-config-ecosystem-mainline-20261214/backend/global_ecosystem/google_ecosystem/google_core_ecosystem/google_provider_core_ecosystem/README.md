# Google Provider CORE Ecosystem

## Purpose
A provider-level, read-only index of Google-owned public product information. This package stores only facts that can be traced to an official Google source.

## Data boundary
- Allowed evidence: Google-owned public product directories, Google developer documentation, Google Cloud documentation, and the Google Cloud Product Registry.
- Excluded: GitHub records, repository metadata, pull requests, commits, CI/workflow state, runner details, internal platform data, and unverified assumptions.
- Repository-defined layer labels are implementation metadata, not Google product facts.
- No private Google architecture or live connection is claimed.

## Official source scope
The Google Cloud Product Registry is authoritative for first-party Google Cloud product suites, logical products, variants, and lifecycle status. Google's documentation states that the registry excludes Google Maps and Google Workspace products. Those must be sourced separately from their own official Google product pages and must not be inferred from the Cloud registry.

## Files
- `official_sources.json`: Google-owned source register and explicit source boundaries.
- `provider_catalog.json`: small, source-linked starter inventory. It is not a complete Google product census.
- `manager.py` / `manager.php`: equivalent offline, read-only validation and status interfaces.
- `test_provider_core.py` / `test_provider_core.php`: offline contract tests.

## Evidence rules
Every product record must have an official Google URL and one or more source IDs. Preserve the source's own entity type and scope. Never infer availability by country, pricing, lifecycle, API access, or service connectivity unless the cited official source states it. Unknown values remain unknown.

## Validation
Run:
```bash
python -m unittest backend.global_ecosystem.google_ecosystem.google_core_ecosystem.google_provider_core_ecosystem.test_provider_core
php backend/global_ecosystem/google_ecosystem/google_core_ecosystem/google_provider_core_ecosystem/test_provider_core.php
```
