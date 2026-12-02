# GLOBAL ENTITY RELATIONSHIPS API — Architecture

Master design: `MASTER_ARCHITECTURE.md`. Machine-readable responsibility map: `architecture_manifest.json`.

API owns transport, authentication, authorization, provider adapters, ingestion, events, rate limits, audit, SDKs and read-only interoperability endpoints. CORE remains the sole owner of canonical entity/relationship semantics, standards references and source governance.

The `interoperability/` architecture layer defines the boundary for standards and linked-data representations. The `../standards/` package is a read-only adapter to CORE's canonical `standards/catalog.json`; it does not maintain a second standards list.

All write operations, credentials, live provider integrations and production readiness remain disabled.
