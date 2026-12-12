# DIGITALOCEAN API ECOSYSTEM

Canonical API inventory under the existing provider root:
`backend/api/global_ecosystem/global_api_ecosystem/digitalocean_api_ecosystem/`

## Official API surfaces

The official API overview documents five distinct surfaces:
1. DigitalOcean API — control-plane REST API (`https://api.digitalocean.com`)
2. Spaces API — S3-compatible REST/XML object-storage API
3. OAuth API — delegated authorization
4. Metadata API — Droplet link-local metadata service
5. Documentation Search API — HTTPS/JSON documentation search, public preview

The generated DigitalOcean API reference separately lists inference endpoint groups. They are recorded as an additional API family, not incorrectly counted as a sixth item in the five-surface overview.

## Inventory snapshot

- Source: https://docs.digitalocean.com/reference/api/
- Endpoint reference: https://docs.digitalocean.com/reference/api/reference/
- Snapshot date: 2026-12-01
- Public API reference: 61 endpoint groups / 932 listed endpoints.
- Inference reference: 4 groups / 21 listed endpoints.
- Preview and legacy labels are preserved where the reference identifies them.
- Spaces, OAuth, Metadata and Documentation Search are recorded as separate official surfaces; their endpoint totals are not fabricated or added to the 932 count.

## Files

- `official_api_assessment_catalog.py`: API surface and endpoint-group catalogue.
- `manager.py`: read-only API inventory manager.
- `manager.php`: PHP metadata facade.
- `digitalocean_*_api_ecosystem/`: existing capability/API category directories.
- `README.md`: source and inventory methodology.

**Execution status:** catalog-only. No credentials are read, no API requests are sent, and no live connection is claimed. Implement actual operations only against documented endpoints with verified auth scopes and tests.
