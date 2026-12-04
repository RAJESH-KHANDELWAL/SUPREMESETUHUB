# GOOGLE DATABASE — CATALOG METADATA DATABASE CONTRACT

DATABASE provides a database-engine-agnostic relational metadata schema and injected repository adapter. Logical entities: catalog_snapshots, catalog_sources, google_products, google_apis and product_api_relationships. STORAGE retains versioned snapshot envelopes; DATABASE makes provenance and product/API metadata queryable.

The package does not claim a database driver, credentials, connection, migration or production schema is configured. Enforce unique provider/product and API/version keys, foreign keys, transactions, tenant isolation and least privilege. Never persist OAuth tokens, API keys, passwords or raw personal data in this catalogue; reference a dedicated secret manager instead.
