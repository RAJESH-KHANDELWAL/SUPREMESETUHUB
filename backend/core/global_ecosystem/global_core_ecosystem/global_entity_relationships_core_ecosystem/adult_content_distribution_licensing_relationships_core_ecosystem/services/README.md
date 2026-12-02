# CORE adult_content_distribution_licensing_relationships_core_ecosystem — services

## Responsibility
Canonical plural package boundary for the services layer of this category.

## Compatibility
The existing singular package `service/` is retained. The Python manager exposes an explicit compatibility loader; no legacy package is deleted or renamed.

## Current capability
This package is a structural compatibility facade. It does not claim a complete domain implementation, persistent storage, authenticated API access, external-provider connectivity, or verified real-world relationships.

## Ownership
- API: transport-facing orchestration and request/response integration only where enabled by the API root.
- CORE: canonical domain semantics and policy ownership; no HTTP transport or external-provider side effects.

## Safety
Keep assertions unverified until evidence review is complete. Minimize personal data and apply jurisdiction, consent, access-control, retention, and audit requirements before enabling writes.
