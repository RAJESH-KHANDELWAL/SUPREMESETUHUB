# GOOGLE DATABASE ECOSYSTEM

**Provider:** Google  
**Root:** `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/`

## Package inventory

The root Python and PHP managers report 64 database namespaces. Each product
has a source scope and read-only managers. Shared checks in `test_manager.py`
exercise each package and compare Python and PHP output. Add new slugs to
the test inventory when adding a package.

`google_official_data` reads the shared source registry. The separate
`official_catalog` module prepares snapshots and checks their consistency
before passing them to an explicitly supplied repository. No live database
is configured by this package.

## Responsibility

DATABASE owns database-specific data access and persistence semantics: database adapters, query/transaction boundaries, schema and migration coordination, connection lifecycle, backup/restore metadata and database health. It is distinct from:
- CORE product identity, catalogues, policy and capability metadata;
- API authentication, external API contracts and HTTP transport;
- STORAGE object/file persistence, storage metadata and object-store abstractions;
- ENGINE execution/processing runtime;
- SERVER hosting, deployment, networking and operations;
- CLOUD provider product catalogue and cloud integration boundary.

These seven layer names are repository-defined responsibilities, not Google's published internal architecture.

## Product package rules

Product folders must be based on an explicitly mapped Google product or documented database service. A Google product listing does not prove that the product exposes a database, database API or database-specific implementation.

For each product package:
- retain its own `catalog_scope.json` and source/evidence status where present;
- keep `manager.py` and `manager.php` as metadata facades only when that is the established package contract;
- add database adapters, schemas, migrations, query code and tests only when the exact product/database capability is supported by official technical documentation and an approved implementation design;
- mark unsupported or unverified mappings honestly; do not create fake database functionality to fill folders.

## Current implementation boundary

The provider-level `service.py` exposes metadata/capability description and reports the connection as not configured. Product folder presence and manager files are not evidence of live database connectivity or a working database adapter.

Before expanding the root, inspect the parent DATABASE ecosystem's provider registry, models, manager and test conventions. Keep DATABASE-owned code within the DATABASE layer; do not copy CORE or STORAGE internals into this package.

## Official evidence

Use Google-owned product and technical documentation as evidence:
- https://about.google/products/
- https://cloud.google.com/products
- https://cloud.google.com/docs

Record the specific official technical document for any claimed database product or capability. Keep public product identity, technical database mapping, repository implementation and live connection as separate verification states.
