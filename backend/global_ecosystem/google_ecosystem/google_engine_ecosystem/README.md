# Google ENGINE Ecosystem

Documented execution and processing capabilities; never infer Google's private internal engines.

This is a repository-defined architecture layer, not a claim that Google publishes an identically named internal system. Record only verifiable public products, APIs, documentation and service capabilities. Map product-specific implementations rather than duplicating them.

Applicability values: `applicable`, `not_applicable`, `unknown`. Never force a layer onto every product. Separate public facts, repository design decisions and unresolved research.

## Evidence and inventory files

- `official_sources.json` — Google-owned source register and evidence rules.
- `layer_inventory.json` — repository package count, canonical implementation path and source-supported capability families.
- `manager.py` / `manager.php` — read-only layer status.
- `test.py` — requested root-level smoke test.
- `test_manager.py` — existing manager contract test.

## Canonical implementation

`backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`

That canonical ENGINE package currently contains 64 direct Google-prefixed product-engine namespaces. This is a repository folder count, not an official Google Engine product count. Google documents capabilities such as VM execution, managed Kubernetes and serverless containers; the repository's ENGINE label remains its own technical classification.

No private Google engine internals, live connection or remote workload execution are claimed.
