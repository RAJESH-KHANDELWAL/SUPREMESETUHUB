# GOOGLE API ECOSYSTEM — IMPLEMENTATION STATUS

## Current catalogue

- Google product offerings represented by API-side manager packages: **332**.
- Each offering has a nested `google/<offering>/api_ecosystem/` package with `manager.py` and `manager.php`.
- Direct API family packages: 23 packages, comprising 22 canonical API families and one Contacts compatibility alias to People API.
- Contacts and People use one canonical People API transport implementation; the Contacts package re-exports it for compatibility.
- Per-offering API managers expose declared API names, authentication metadata, scopes, adapter status and review state.
- No endpoint is invented when the product registry does not declare one.

## Discovery

- Official directory: `https://discovery.googleapis.com/discovery/v1/apis`.
- Discovery client defaults to `preferred=false` to enumerate all published API versions.
- It returns API IDs, names, versions, titles, descriptions, documentation links and discovery document URLs.
- Product-to-API matching returns candidates only; it never auto-assigns an API.
- Discovery directory coverage does not imply complete coverage of all Google SDKs, private APIs or non-Discovery product surfaces.

## Validation

- The 129-offering package-contract tests passed on an earlier feature-branch commit.
- Latest 332-offering inventory tests, API discovery candidate tests and PHP syntax checks require a fresh CI run.
- No live Google credentials, OAuth flow, API call, or production connection is verified.
- No merge to `main` has been performed.
