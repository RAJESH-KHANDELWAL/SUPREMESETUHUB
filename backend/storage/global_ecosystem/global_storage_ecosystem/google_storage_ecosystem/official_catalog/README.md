# GOOGLE STORAGE — VERSIONED OFFICIAL CATALOG SNAPSHOTS

STORAGE persists versioned catalog snapshot envelopes through an injected adapter. It stores catalogue metadata and provenance, not Google user files or Google Cloud object data. The existing LocalJSONStore is application-owned local storage, not Google Drive or Google Cloud Storage.

Each envelope includes snapshot ID, schema version, capture timestamp, source references, counts, canonical payload SHA-256 and payload. Production deployments must configure encryption, access controls, backups, retention, durability and disaster recovery separately.
