# GOOGLE DATABASE ECOSYSTEM

**Provider:** Google  
**Layer:** DATABASE  
**Canonical root:** `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/`

## Responsibility

Own Google-related database product metadata and the DATABASE boundary: database product identity references, data models, schemas, repositories, query contracts, indexes, transactions, migrations, consistency, backup metadata and provider readiness. This package does not duplicate the canonical Google offering catalogue.

## Product namespaces

The existing child namespaces cover Google Cloud, Firestore/Firebase, BigQuery, Bigtable, AlloyDB, Cloud SQL and other Google product families where applicable. A folder name alone is not evidence that Google exposes a separate database product or that an adapter is implemented. Product-to-database mappings must be verified against official Google documentation.

## Six-layer architecture

1. CORE — canonical product identity, taxonomy, capability declarations and policy.
2. API — published API contracts, authentication boundaries and transport.
3. ENGINE — execution, compute, processing, query execution and runtime coordination.
4. STORAGE — durable object/file/block persistence, snapshots, backups and retention.
5. DATABASE — logical data models, schemas, queries, indexes, transactions and migrations.
6. SERVER — hosting, operating system/runtime, deployment, networking and server operations.

These are independent responsibility boundaries, not a mandatory linear call chain.

## Boundary and safety rules

- DATABASE is not STORAGE: database semantics and query behavior belong here; physical bytes and durable object/file/block storage belong to STORAGE.
- DATABASE is not ENGINE: a database engine may execute queries, but generic execution orchestration remains ENGINE.
- Never put credentials, OAuth tokens, private keys or customer data in the catalogue.
- Distinguish product listed, database API documented, project enabled, authorized, configured, reachable and operational.
- Do not claim a live Google database connection without authorized end-to-end verification.
- Preserve source URL, source date, product lifecycle and region/edition eligibility where documented.

## Official references

- https://cloud.google.com/products
- https://docs.cloud.google.com/docs/product-list
- https://cloud.google.com/products/databases
- https://firebase.google.com/docs
