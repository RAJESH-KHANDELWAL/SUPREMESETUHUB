# GLOBAL

The top-level GLOBAL entry point for the repository's separate API and CORE ecosystems.

## Structure

```text
global/
├── global_api_ecosystem/
│   └── global_entity_relationships_api_ecosystem/  (canonical implementation: backend/api/...)
└── global_core_ecosystem/
    └── global_entity_relationships_core_ecosystem/ (canonical implementation: backend/core/...)
```

## Separation rule

- API and CORE remain independent ecosystems.
- API owns its public interfaces, request/response handling, and API contracts.
- CORE owns its internal domain logic, policies, orchestration, and core services.
- The canonical implementation trees remain in their existing backend locations to preserve current imports and integrations.
- The directories under this GLOBAL root are stable navigation and ownership entry points; they do not duplicate or claim to relocate the canonical implementation.

## Canonical implementation paths

- API: [backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem](../backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem/)
- CORE: [backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem](../backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem/)
