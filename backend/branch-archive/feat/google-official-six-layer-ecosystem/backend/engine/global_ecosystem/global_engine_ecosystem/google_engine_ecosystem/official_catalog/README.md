# GOOGLE ENGINE — OFFICIAL CATALOG PIPELINE

ENGINE validates and normalizes CORE product/service and API Discovery records, deduplicates stable identities, checks provider identity and HTTPS source provenance, and emits deterministic ingestion batches. It accepts the existing CORE `product_name` records and the canonical `product_id` schema. Product/API relationships are accepted only when both endpoints exist and an official evidence URL is supplied; similar names are not evidence.

Flow: official source snapshots → CORE canonical products / API Discovery metadata → ENGINE validation and normalization → STORAGE snapshot → DATABASE metadata index → SERVER read-only catalog service.

ENGINE does not fetch Google, infer product/API relationships, store credentials or persist snapshots.
