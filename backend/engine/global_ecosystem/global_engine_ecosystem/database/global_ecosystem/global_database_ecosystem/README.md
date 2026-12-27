# Backend Engine — Global Database Ecosystem

This package is the Backend Engine orchestration boundary for database providers.

## Responsibilities

- Discover provider adapters registered by the canonical DATABASE ecosystem.
- Resolve a provider by its stable provider ID for an Engine workflow.
- Return safe provider descriptors and orchestration readiness.
- Keep provider selection separate from connection establishment and persistence.

## Ownership boundaries

- Canonical database implementation, schema, migrations, and persistent data remain under `backend/database/`.
- The DATABASE Global Database Ecosystem owns provider adapter definitions and provider discovery.
- Foundation owns database contracts and shared standards.
- Infrastructure owns operational connectivity, health checks, credentials integration, and operational adapters.
- Engine owns provider resolution and orchestration boundaries only.

## Safety and status

Provider discovery and resolution do not establish network connections. The manager does not read credentials, open provider connections, execute migrations, or claim that persistence is durable. Its health result is structural/orchestration health, not live database health.

The Python manager exposes `provider_catalog()`, `get_provider()`, `resolve_provider()`, `status()`, and `health()`.
