# Google SERVER Ecosystem

Documented hosting, service endpoints, deployment and network-facing components; no claims about private server topology.

This is a repository-defined architecture layer, not a claim that Google publishes an identically named internal system. Record only verifiable public products, APIs, documentation and service capabilities. Map product-specific implementations rather than duplicating them.

Applicability values: `applicable`, `not_applicable`, `unknown`. Never force a layer onto every product. Separate public facts, repository design decisions and unresolved research.

## Evidence and inventory files

- `official_sources.json` — Google-owned source register and evidence rules.
- `layer_inventory.json` — documented hosting/compute capabilities, repository package count and mapping policy.
- `manager.py` / `manager.php` — read-only layer status.
- `test.py` — requested root-level smoke test.
- `test_manager.py` — existing manager contract test.

## Canonical implementation

`backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/`

That canonical SERVER package currently contains 66 direct Google-prefixed server namespaces. This is a repository folder count, not an official Google server-product count. Only documented capabilities such as Compute Engine VMs, GKE managed Kubernetes and Cloud Run serverless containers should be mapped as hosting/server capabilities. Do not treat every Google app as a server product.

No private Google server topology, live connection or deployment is claimed.
