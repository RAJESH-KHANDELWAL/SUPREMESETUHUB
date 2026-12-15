# Google Ecosystem — Execution and Audit Plan

This plan turns the master blueprint into a repeatable, evidence-based implementation process.

## Workstream A — official source inventory
- [ ] Refresh all 12 registered Google-owned sources independently.
- [ ] Preserve one dated snapshot per source; never overwrite on failed refresh.
- [ ] Record parser version, retrieval timestamp, response type and source-specific count semantics.
- [ ] Separate product, service, API, API version, SDK, library, tool, platform, program, device, subscription, feature and documentation records.
- [ ] Compare current records with previous snapshots and report additions, removals, renames and changed URLs.

## Workstream B — canonical identity and lifecycle
- [ ] Assign stable internal entity IDs.
- [ ] Resolve aliases and duplicate names using official URLs and publisher evidence.
- [ ] Track current, preview, beta, deprecated, sunset, retired and unknown lifecycle states.
- [ ] Record region, country, plan, account and device restrictions only when documented.
- [ ] Keep retired products in history; do not silently delete them.

## Workstream C — seven technical layers
- [ ] Map product-level CORE contracts.
- [ ] Map public API surfaces and API/version records.
- [ ] Map ENGINE execution and processing capabilities.
- [ ] Map documented SERVER hosting and service-delivery capabilities.
- [ ] Map STORAGE persistence and data movement.
- [ ] Map DATABASE semantics and data-platform capabilities.
- [ ] Map CLOUD provider/resource-management capabilities.
- [ ] Mark every product-layer relation APPLICABLE, NOT_APPLICABLE or PENDING_VERIFICATION.
- [ ] Do not force a product into all seven layers.

## Workstream D — package quality
For every applicable product-layer package:
- [ ] README.md explains purpose, evidence, scope and non-goals.
- [ ] catalog_scope.json contains source references, entity identity and mapping status.
- [ ] manager.py exposes deterministic metadata operations without secret handling.
- [ ] manager.php exposes matching metadata/status behavior.
- [ ] test_manager.py validates schema, paths, source provenance and status semantics.
- [ ] Python and PHP class/function names avoid collisions.
- [ ] Tests run in CI and results are inspected before claiming completion.

## Workstream E — cross-layer integrity
- [ ] No product namespace is treated as proof of an official product.
- [ ] No API version is counted as a product.
- [ ] No Google Cloud product is automatically copied into unrelated storage/database/server folders.
- [ ] Relationships between Firebase and Google Cloud are represented as relationships, not false aliases.
- [ ] Google Maps Platform, Ads, Workspace, Android, Play, YouTube and consumer apps remain distinct product families.
- [ ] Source-specific counts are never added into a Google-wide total.

## Workstream F — security and operational readiness
- [ ] No credentials, tokens, service-account keys or personal data committed.
- [ ] Sync is explicit, bounded by timeouts and restricted to Google-owned hosts.
- [ ] Per-source errors are visible and do not destroy last-known-good snapshots.
- [ ] Live integration status is false until authenticated end-to-end verification succeeds.
- [ ] Deployment status is false until a real deployment is inspected.

## Completion reporting format
Report separately:
1. Official sources registered / refreshed / failed.
2. Official records by entity type and source.
3. Product namespace folders present / missing / duplicate / stale.
4. Product-layer mappings applicable / not applicable / pending.
5. Required files present / missing per package.
6. Python tests and PHP lint/test results.
7. CI run identifiers and result.
8. Live integration and deployment status.

Do not publish a single grand total unless the source owner publishes a defined, exact scope.
