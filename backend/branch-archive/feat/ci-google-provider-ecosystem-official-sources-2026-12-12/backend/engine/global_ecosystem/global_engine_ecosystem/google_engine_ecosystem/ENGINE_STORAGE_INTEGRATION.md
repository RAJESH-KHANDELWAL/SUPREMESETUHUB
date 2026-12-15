# GOOGLE ENGINE ↔ GOOGLE STORAGE — Integration Contract

## Purpose

This document defines the repository boundary between the Google ENGINE and Google STORAGE layers. It does not describe Google's private internal architecture and does not claim that a Google-hosted storage product is connected.

## Ownership

- **GOOGLE CORE** owns canonical identities, taxonomy, shared contracts and policy.
- **GOOGLE API** owns documented external API contracts, authentication boundaries and transport.
- **GOOGLE ENGINE** owns execution planning, dispatch, processing, task lifecycle and runtime observability.
- **GOOGLE STORAGE** owns persistence boundaries, object/file metadata, snapshots, backups, retention and storage-provider adapter contracts.
- **SERVER / CLOUD** own deployment, hosting, networking and cloud infrastructure; they are outside this integration milestone.

## Data flow

`CORE identity → API contract → ENGINE operation/job → STORAGE persistence contract`

The ENGINE may describe a storage operation and pass a stable object/record reference to STORAGE. STORAGE decides whether a local or provider adapter is available. ENGINE must not write directly into provider-specific files, hold storage credentials, or infer that an object was durably persisted merely because a job was accepted.

## Current repository implementation

- Google ENGINE has a catalog-backed execution boundary and explicit product capability allow-lists. Its documented product adapters are scaffolding unless a host injects a handler.
- Google STORAGE has an 18-group / 184-category taxonomy catalog, a validated catalog service, typed metadata models, a thread-safe registry and an application-owned local JSON store.
- The Google STORAGE root reports catalog readiness separately from external provider connectivity. Its manifest keeps external connection state `NOT_CONFIGURED` and storage operations disabled.
- Google Drive and Google Cloud Storage category packages are repository namespaces. Their presence does not establish an authenticated provider adapter or a live connection.
- The global storage provider registry separately reports Google Drive as not implemented. Do not change that status without a reviewed adapter and provider-backed tests.

## Required contract for future runtime integration

1. Use stable, explicit product, job and object identifiers; never infer identity from display names.
2. Keep ENGINE execution state separate from STORAGE object state.
3. Define idempotency, retry, timeout, cancellation and partial-failure behavior before enabling writes.
4. Enforce least-privilege authorization, tenant boundaries, path/key validation, encryption, retention and audit logging.
5. Never place credentials, access tokens, private file contents or encryption keys in catalogs, tests or logs.
6. A successful local catalog test is not proof of provider connectivity. Report provider health only after an authorized live health check and end-to-end upload/read/delete verification.
7. Keep provider-specific API calls behind the API/authentication and STORAGE adapter boundaries; do not put cloud credentials or HTTP transports inside ENGINE catalog code.

## Validation

The dedicated Google STORAGE workflow compiles the Google ENGINE and Google STORAGE package trees, runs the existing offline STORAGE catalog/registry/object tests, validates the catalog JSON files, and lints the Google STORAGE PHP files. It requires no secrets and performs no network calls to Google services.
