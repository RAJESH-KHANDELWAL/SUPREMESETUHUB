# Google CLOUD Ecosystem

## Responsibility
CLOUD owns the canonical Google Cloud product/service catalogue and its documented categories, product descriptions, lifecycle, service documentation links, pricing/billing references, region/availability notes, security/compliance references and cloud-resource capability metadata.

This is a **repository-defined integration and catalogue layer**, not Google's private cloud control plane.

## Canonical catalogue
- `catalog.json` — checked-in Google Cloud documentation quick-reference snapshot: 188 entries across 14 categories in the recorded snapshot.
- `product_catalog.py` and `product_ecosystem_index.json` — normalized repository product index.
- `official_catalog/` and `official_sources/` — source provenance and catalogue evidence.
- `google_official_data/` — shared Google official source references.
- `manager.py` / `manager.php` — read-only catalogue and cross-layer status.
- `architecture/`, `categories/`, `billing/`, `compliance/`, `deployment/`, `identity/`, `lifecycle/`, `networking/`, `observability/`, `operations/`, `policies/`, `runtime/`, `schemas/`, `security/`, `services/` — domain boundaries.

## Official count semantics
Google's commercial product page advertises 150+ products; this is a rounded headline, not an exact itemized count. The documentation quick-reference snapshot's 188 entries are documentation references, not necessarily 188 separately billed products. Keep both source counts separate. Never sum the 150+ headline with 188.

## Cross-layer boundaries
ENGINE and SERVER are separate repository-defined technical views. Product mappings must be supported by the product's own official documentation. CLOUD remains the source-backed product inventory; do not copy every Cloud entry into ENGINE or SERVER.

No live Google Cloud project connection, resource provisioning, deployment, billing action or API call is claimed.
