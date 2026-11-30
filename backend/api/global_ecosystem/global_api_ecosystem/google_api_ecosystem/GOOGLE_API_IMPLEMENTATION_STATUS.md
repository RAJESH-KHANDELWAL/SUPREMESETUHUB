# GOOGLE API ECOSYSTEM — IMPLEMENTATION STATUS

## Current catalogue

- Google offering packages represented on the API side: **332**.
- Every offering has `google/<offering>/api_ecosystem/` with `manager.py` and `manager.php`.
- Direct API family packages: 23, comprising 22 canonical families and one Contacts compatibility alias to People API.
- Contacts and People share one canonical People API transport implementation; Contacts re-exports it for compatibility.
- Per-offering API managers expose API declarations, authentication metadata, scopes, adapter status and discovery review state.
- Products without a verified API declaration are marked for discovery review when appropriate; no endpoint is invented.

## Discovery

- Official directory: `https://discovery.googleapis.com/discovery/v1/apis`.
- The Discovery client defaults to `preferred=false` to enumerate all published API versions.
- It returns API IDs, names, versions, titles, descriptions, documentation links and discovery document URLs.
- Product-to-API candidate matching is review-only; it never automatically assigns an API.
- Discovery directory coverage does not imply complete coverage of every Google SDK, private API or non-Discovery product surface.

## Validation

- The 129-offering manager contract suite passed on an earlier feature-branch commit.
- Latest 332-offering inventory tests, API discovery candidate tests and PHP syntax checks require a fresh CI run.
- No live Google credentials, OAuth flow, API call or production connection is verified.
- No merge to `main` has been performed.
