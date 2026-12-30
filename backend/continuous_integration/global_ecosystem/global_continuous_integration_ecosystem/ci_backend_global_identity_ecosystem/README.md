# Backend Global Identity Ecosystem CI

## Canonical location
`backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_identity_ecosystem/`

## Purpose
Validate the global identity layer: permanent person identity, USR ID ownership through `backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/`, verified identifier-change boundaries, and global identity integration contracts.

## Ownership rules
- A person has exactly one permanent `USR-...` identifier.
- Profile, page, company, team, and project identifiers belong to their own entity records; they do not create alternate User IDs.
- The root CI tree mirrors the backend CI tree.
- This directory is a CI structure scaffold. Executable checks and test bindings must be added only after their target test suites and interfaces are verified; no passing test status is implied by this scaffold.

## Current scope
- Identity-specific CI organization and documentation.
- No production identity data, database schema, or runtime service is changed by this CI scaffold.
