# Google STORAGE Ecosystem

## Responsibility
STORAGE records documented Google storage capabilities: object, block and file storage; user file storage; mail and collaboration data storage where relevant; backup, archive, retention, transfer, replication and lifecycle management.

STORAGE is a **repository-defined technical view**, not a Google-published universal storage taxonomy.

## Owns
- Official product-to-storage capability mappings
- Storage type and data access model
- Object/bucket, block/disk, file-system and user-file semantics
- Durability, availability, retention, lifecycle and encryption references
- Backup, restore, transfer, replication and migration metadata
- Storage API references and limits, linked to API rather than duplicated

## Does not own
Canonical product metadata (CORE), API endpoint execution (API), compute execution (ENGINE), database query semantics (DATABASE), hosting/deployment operations (SERVER), or Cloud's master product catalogue (CLOUD).

## Folder and file contract
Use `google_<product_slug>_storage_ecosystem/` only where storage behavior is supported by official documentation. Do not use broad generic or invented namespaces as evidence of Google products. Keep product-level storage adapters separate from the common storage service.

Root components include `object_store/`, `database/`, `models/`, `schemas/`, `taxonomy/`, `official_catalog/`, `google_official_data/`, `manager.py`, `manager.php` and tests.

## Evidence examples
Cloud Storage (object), Persistent Disk/Hyperdisk (block), Filestore (file), and Google Drive (user-file collaboration) are distinct storage models and should not be conflated.

No live upload, download, deletion, synchronization, backup or restore is claimed.
