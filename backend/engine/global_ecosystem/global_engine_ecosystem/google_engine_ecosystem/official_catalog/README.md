# GOOGLE ENGINE — VALIDATION AND INGESTION PIPELINE

ENGINE validates CORE product records and API Discovery records, deduplicates identities, checks provider and HTTPS source provenance, validates explicit product/API relationships, and emits deterministic ingestion batches. Similar names are not proof of a relationship; every relationship requires an official evidence URL. CORE owns canonical identity, API owns API surface metadata, ENGINE owns transformation/validation. ENGINE does not fetch Google or persist snapshots.

Flow: official source payloads → CORE/API normalization → ENGINE validation → STORAGE snapshot → DATABASE indexed metadata → SERVER read-only service.
