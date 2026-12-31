# Google Assistant — Core Ecosystem

**Provider:** Google  
**Product ID:** `google_assistant`
**Package:** `google_assistant_core_ecosystem`  
**Official directory:** https://about.google/products/

## Responsibility
This package owns Google Assistant's canonical product identity, classification, capability metadata, lifecycle metadata and policy boundaries in the Global Core Ecosystem.

## Evidence status
- Official Google Products Directory membership: verified in the 2026-12-04 repository snapshot.
- Product-specific official-source profile: pending verification.
- API availability and supported integration surfaces: not assessed.
- Live Google account or service connection: not verified.

## Package files
- `product_manifest.json`: canonical product identity and evidence status.
- `manager.py` / `manager.php`: metadata-only product descriptors.

## Boundaries
This Core package does not perform OAuth, API transport, account access, device control, database writes, storage, queues or cloud provisioning. Directory membership does not prove an API, entitlement, authorization, universal availability or live connection. Do not infer undocumented Google internals.

## Research checklist
Verify product purpose, supported platforms and devices, supported languages and regions, accessibility, family/child-safety boundaries, privacy and security documentation, official developer surfaces (if any), lifecycle and current availability. Record only claims supported by official sources.

## Status
`OFFICIAL_DIRECTORY_LISTED_PROFILE_PENDING`
