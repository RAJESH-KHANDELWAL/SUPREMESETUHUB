# GOOGLE ENGINE — OFFICIAL CATALOG PIPELINE

ENGINE validates and normalizes source-attributed product/service and API records received from CORE/API. It removes duplicate identities and prepares a deterministic ingestion batch. It does not own the canonical inventory, fetch remote sources or persist snapshots.

Flow: CORE product catalog → API Discovery parser → ENGINE validation/normalization → STORAGE snapshot repository.

No product-to-API relationship is inferred from similar names. Relationships must be verified against official documentation.

Official source references: https://about.google/products/ ; https://cloud.google.com/products ; https://docs.cloud.google.com/docs/product-list ; https://www.googleapis.com/discovery/v1/apis
