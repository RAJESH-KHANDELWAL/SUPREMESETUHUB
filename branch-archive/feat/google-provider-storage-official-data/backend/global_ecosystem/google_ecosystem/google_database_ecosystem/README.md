# Google DATABASE Ecosystem

## Responsibility
DATABASE records Google products whose official documentation explicitly identifies database, query, data-warehouse, document, relational, wide-column, key-value or managed database capabilities.

DATABASE is a **repository-defined technical view**. It must not imply that every Google product owns a database or that Google has published a complete internal database inventory.

## Owns
- Officially documented database product identity references
- Data model and database family (relational, document, wide-column, key-value, analytical)
- Supported engines/compatibility, query interfaces and consistency features where documented
- Backup/restore, replication, migration and availability metadata where documented
- Product-specific limits, lifecycle and regional availability references
- Database capability applicability and evidence state

## Does not own
Generic product identity (CORE), API transport (API), generic compute execution (ENGINE), file/object storage lifecycle (STORAGE), server deployment (SERVER), or master Cloud product inventory (CLOUD).

## Folder and file contract
Use `google_<product_slug>_database_ecosystem/` only for a product with documented database semantics. Keep non-database products marked `not_applicable` or `unknown`; do not create artificial database functionality merely to achieve folder parity.

Root files include `service.py`, `google_official_data/`, `manager.py`, `manager.php`, `README.md` and tests. The provider-level DATABASE package contains its own manager pair, source register and layer inventory.

## Evidence examples
Cloud SQL, AlloyDB for PostgreSQL, Spanner, Firestore, Bigtable, Memorystore and BigQuery have documented data/database/analytics roles. Their precise classifications must follow their official product documentation; analytics warehouses are not automatically treated as OLTP databases.

No live database connection, data access or database operation is claimed.
