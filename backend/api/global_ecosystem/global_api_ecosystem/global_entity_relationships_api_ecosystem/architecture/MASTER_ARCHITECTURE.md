# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM — MASTER ARCHITECTURE

## 1. Purpose and boundary
The API ecosystem is the transport and integration boundary for entity-relationship capabilities. It exposes controlled operations over CORE-owned domain semantics. API code must not redefine canonical entity identity, relationship meaning, verification policy, or lifecycle rules.

**Current repository state:** 36 category packages are inventoried. Existing category contracts and root managers are metadata foundations. The plural `models/`, `schemas/`, `services/`, and `events/` packages are compatibility boundaries. This is not a claim of production endpoints, write access, persistence, or live provider connections.

## 2. Layer map
| Layer | Responsibility | API rule |
|---|---|---|
| Routes / endpoints | HTTP or RPC entry points | Thin transport adapters |
| Authentication | Verify caller credentials | Authentication is not authorization |
| Authorization / access control | Enforce role, scope, tenant, purpose | Deny by default |
| Models | API-facing data transfer objects | Do not own canonical domain truth |
| Schemas | Parse, normalize, validate request/response shape | Version schemas |
| Services | Coordinate use cases | Call CORE contracts, not bypass them |
| Events | Publish/consume versioned integration events | Outbox/idempotency required before writes |
| Rate limiting | Quotas and abuse controls | Per principal and operation |
| Integration | External provider adapters | Explicit allowlist, timeout, retry, circuit breaker |
| Discovery | Read-only category and vocabulary lookup | No unauthorized scraping |
| Monitoring / observability | Health, metrics, traces, redacted logs | Never log secrets or raw sensitive IDs |
| Audit | Actor, action, reason, time, result | Append-only for material actions |
| Documentation | API contracts, OpenAPI, runbooks | Version and deprecation policy |

## 3. Canonical category package layout
Each of the 36 API category roots owns:
- `manager.py`, `manager.php`, `CATEGORY_CONTRACT.json`, `ecosystem_manifest.json`
- `auth/`, `endpoints/`, `models/`, `schemas/`, `services/`, `events/`, `test/`
- Existing singular compatibility paths `model/`, `schema/`, `service/`, `event/` remain until imports and consumers are migrated and verified.

The root category manager coordinates the category. Component managers own only their component boundary. Avoid duplicating canonical catalogs inside every category.

## 4. Request pipeline
1. Resolve route and API version.
2. Authenticate principal.
3. Authorize tenant, scope, purpose, and requested fields.
4. Apply rate limits and request-size limits.
5. Validate schema and normalize identifiers.
6. Invoke API service orchestration.
7. Call CORE validation and policy interfaces.
8. Return minimal response with provenance and verification state.
9. Emit audit/integration event where policy permits.
10. Record redacted metrics and trace context.

## 5. API operation contract
Every operation must declare: operation ID, HTTP/RPC method, path, API version, auth requirement, scopes, input schema, output schema, idempotency behavior, rate limit, error model, audit event, data classification, jurisdiction rule, and deprecation status.

Read-only operations are the default. A write operation remains disabled until persistence, transactionality, authorization, consent, audit, correction, deletion, and abuse controls are implemented and tested.

## 6. Error model
Use stable machine-readable codes; distinguish malformed input, unauthenticated, forbidden, not found, conflict, rate limited, policy denied, evidence insufficient, dependency unavailable, and internal error. Never disclose whether a private person/entity exists to an unauthorized caller.

## 7. Security and privacy controls
- TLS in transit; managed secrets; key rotation; no secrets in repository.
- Least privilege, tenant isolation, scoped tokens, CSRF protection where applicable.
- Input size limits, strict parsing, output encoding, injection defenses, SSRF protection for evidence URLs, safe redirects, and egress allowlists.
- Data minimization, purpose limitation, retention schedule, correction, deletion, and access logging.
- Do not infer sensitive personal attributes or private relationships.
- For adult-industry categories: lawful 18+ context only, age assurance through compliant providers where needed, consent and performer-rights evidence, takedown workflows, and jurisdiction restrictions. Do not store raw identity documents or biometric templates in the relationship graph.

## 8. Reliability and change management
Version API contracts; make retries safe; require idempotency keys for mutations; use bounded timeouts and circuit breakers; define SLOs only after operational telemetry exists. Schema changes require compatibility tests and migration notes.

## 9. Standards and interoperability
Use HTTP semantics (RFC 9110), URI syntax (RFC 3986), JSON/JSON-LD where suitable, and published vocabularies such as Schema.org, PROV-O, RDF, and SHACL only within their actual scope. Record version, source URL, mapping direction, and conformance status. A mapping is not certification.

## 10. Acceptance gates
A category is structurally complete only when inventory, manifests, required folders, Python/PHP managers, README, and tests agree. It is runtime-valid only after Python tests, PHP lint/tests, import tests, and CI pass. It is production-ready only after threat modeling, deployment configuration, authZ, persistence, audit, privacy/legal review, monitoring, backup/restore, and incident runbooks are complete.
