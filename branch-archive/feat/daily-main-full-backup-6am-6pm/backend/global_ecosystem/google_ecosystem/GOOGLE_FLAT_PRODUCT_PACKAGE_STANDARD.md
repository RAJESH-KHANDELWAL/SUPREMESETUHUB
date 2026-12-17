# Flat product package contract

A product/service package is one direct child directory of its layer root. **Inside that package there are files only; no subdirectories.**

Required files:
- README.md — human-readable identity, purpose, official source links and usage boundaries.
- official_metadata.json — canonical identity, official name, owner, entity type, official URLs, audiences and source IDs.
- source_evidence.json — dated source records, retrieval metadata and evidence for every asserted fact.
- lifecycle_status.json — active/preview/beta/deprecated/sunset/retired/renamed/region-limited/restricted/unknown.
- capabilities.json — documented capabilities only; each capability points to source evidence.
- dependencies.json — only officially documented dependencies/integrations; unknown is not an empty assertion.
- api_references.json — official API/SDK references, versions, auth, quotas and docs; empty array only when verified none are applicable.
- availability.json — official regions, eligibility and restrictions; do not infer.
- manager.py and manager.php — safe catalogue/metadata operations only; no secrets and no pretend live connection.
- test_manager.py and test.py — schema, identity, path and manager behavior tests.

No nested folders are allowed under a product package. Shared schemas, templates and utilities belong at the layer root or provider tooling root, never inside each offering package. Do not use .gitkeep-only placeholder packages. If an offering is not yet documented, keep it in the master inventory with a missing-package status; do not mark it complete.
